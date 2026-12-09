"""Không gian 3D dùng chung: máy quay phối cảnh, chiếu sáng, sắp xếp xa→gần, hình học cơ bản.

CPU chỉ chiếu vài trăm đỉnh (numpy, vector hoá) rồi gửi danh sách hình cho GPU vẽ:
mặt khối = tứ giác khử răng cưa (shaders/quad.*), khối cầu/hạt nhân/vệt sáng = shapes.frag.
Trục: x sang phải, y hướng lên, z về phía người xem.
"""

import math

import numpy as np

from .engine import W, H, BEAM, DISK, LINE, SPHERE, NUCLEUS, TILES, WHITE, clamp, ease_io, seg

CY3 = 960.0
UP = np.array([0.0, 1.0, 0.0])
LIGHT = np.array([-0.35, 0.85, 0.45]) / np.linalg.norm([-0.35, 0.85, 0.45])
FOG = np.array([0.03, 0.04, 0.09])


def _norm(v):
    return v / np.linalg.norm(v)


# =====================================================================  máy quay
class Cam3:
    """Máy quay quỹ đạo: nhìn vào target từ góc yaw (quanh trục y), pitch (ngẩng), khoảng cách dist."""

    def __init__(self, target=(0.0, 0.0, 0.0), yaw=0.0, pitch=0.25, dist=10.0, fov=38.0, roll=0.0, sx=0.0, sy=0.0):
        self.target = np.asarray(target, float)
        self.yaw, self.pitch, self.dist, self.fov, self.roll = yaw, pitch, dist, fov, roll
        self.sx, self.sy = sx, sy
        cp = math.cos(pitch)
        self.eye = self.target + dist * np.array([math.sin(yaw) * cp, math.sin(pitch), math.cos(yaw) * cp])
        f = _norm(self.target - self.eye)
        r = np.cross(f, UP)
        r = _norm(r) if np.linalg.norm(r) > 1e-6 else np.array([1.0, 0.0, 0.0])
        u = np.cross(r, f)
        if roll:
            c, s = math.cos(roll), math.sin(roll)
            r, u = r * c + u * s, u * c - r * s
        self.f, self.r, self.u = f, r, u
        self.focal = (H / 2) / math.tan(math.radians(fov) / 2)

    def project(self, P):
        """P (..., 3) -> X, Y (pixel), Z (độ sâu theo hướng nhìn)."""
        d = np.asarray(P, float) - self.eye
        xc, yc, zc = d @ self.r, d @ self.u, d @ self.f
        zs = np.maximum(zc, 1e-4)
        return W / 2 + self.sx + self.focal * xc / zs, CY3 + self.sy - self.focal * yc / zs, zc

    def p(self, point):
        X, Y, Z = self.project(np.asarray(point, float))
        return float(X), float(Y), float(Z)

    def px(self, size, z):
        return self.focal * size / max(z, 1e-4)


def look_at(eye, target, fov=40.0, roll=0.0, sx=0.0, sy=0.0):
    """Máy quay đặt tại `eye`, nhìn vào `target`."""
    eye, target = np.asarray(eye, float), np.asarray(target, float)
    d = eye - target
    dist = float(np.linalg.norm(d))
    pitch = math.asin(clamp(d[1] / dist, -0.999, 0.999))
    yaw = math.atan2(d[0], d[2])
    return Cam3(target, yaw, pitch, dist, fov, roll, sx, sy)


def cam_mix(a, b, u):
    dyaw = (b.yaw - a.yaw + math.pi) % (2 * math.pi) - math.pi
    L = lambda x, y: x + (y - x) * u
    return Cam3(
        a.target + (b.target - a.target) * u, a.yaw + dyaw * u, L(a.pitch, b.pitch),
        math.exp(L(math.log(a.dist), math.log(b.dist))), L(a.fov, b.fov), L(a.roll, b.roll),
        L(a.sx, b.sx), L(a.sy, b.sy),
    )


def cam_path(u, keys):
    """keys: [(t, Cam3)] — nội suy mượt (ease in/out) giữa các mốc."""
    if u <= keys[0][0]:
        return keys[0][1]
    for (t0, c0), (t1, c1) in zip(keys, keys[1:]):
        if u <= t1:
            return cam_mix(c0, c1, ease_io(seg(u, t0, t1)))
    return keys[-1][1]


def drift(cam, u, yaw_speed=0.02, bob=0.0):
    """Chuyển động 'máy cầm tay' rất nhẹ để khung hình luôn sống."""
    return Cam3(cam.target, cam.yaw + yaw_speed * u, cam.pitch + bob * math.sin(u * 0.7), cam.dist,
                cam.fov, cam.roll, cam.sx, cam.sy)


# =====================================================================  bộ gom hình, sắp xếp xa -> gần
class Scene3:
    def __init__(self, cam, fog0=12.0, fog1=60.0, fog_amount=0.6, near=0.15):
        self.cam = cam
        self.fog0, self.fog1, self.fog_amount, self.near = fog0, fog1, fog_amount, near
        self.items = []

    def _fog(self, col, z):
        f = clamp((z - self.fog0) / (self.fog1 - self.fog0)) * self.fog_amount
        return col * (1 - f) + FOG * f

    # ---- mặt khối
    def quads(self, Q, color, a=1.0, two_sided=False, metal=0.0, glow=0.0, bias=0.0):
        Q = np.asarray(Q, float)
        if not len(Q):
            return
        cam = self.cam
        C = Q.mean(1)
        n = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0])
        ln = np.linalg.norm(n, axis=1, keepdims=True)
        n = n / np.maximum(ln, 1e-9)
        v = cam.eye - C
        v = v / np.linalg.norm(v, axis=1, keepdims=True)
        facing = np.einsum("ij,ij->i", n, v)
        if two_sided:
            n = np.where(facing[:, None] < 0, -n, n)
            facing = np.abs(facing)
        keep = facing > 1e-3
        diff = np.clip(n @ LIGHT, 0, None)
        fill = np.clip(facing, 0, None)
        h = LIGHT + v
        h = h / np.linalg.norm(h, axis=1, keepdims=True)
        spec = np.clip(np.einsum("ij,ij->i", n, h), 0, None) ** 30
        base = np.broadcast_to(np.asarray(color, float), (len(Q), 3))
        col = base * (0.27 + 0.62 * diff + 0.26 * fill)[:, None] + (metal * 0.8 * spec)[:, None] + base * glow
        X, Y, Z = cam.project(Q)
        zc = (C - cam.eye) @ cam.f
        ok = keep & (Z.min(1) > self.near)
        for i in np.nonzero(ok)[0]:
            c = self._fog(col[i], zc[i])
            pts = tuple((X[i, k], Y[i, k]) for k in range(4))
            self.items.append((zc[i] + bias, 0, (pts, tuple(c), a)))

    # ---- khối cầu, hạt nhân, đường
    def sphere(self, p, r, color, a=1.0, glassy=False, bias=0.0, min_px=0.6):
        X, Y, Z = self.cam.p(p)
        if Z <= self.near:
            return
        rp = self.cam.px(r, Z)
        if rp < min_px or rp > 4000:
            return
        c = self._fog(np.asarray(color, float), Z)
        self.items.append((Z + bias, 1, (X, Y, rp, tuple(c), a, glassy)))

    def nucleus(self, p, r, kind, a=1.0, bias=0.0):
        X, Y, Z = self.cam.p(p)
        if Z <= self.near:
            return
        rp = self.cam.px(r, Z)
        if rp > 3000:
            return
        self.items.append((Z + bias, 2, (X, Y, rp, kind, a)))

    def line(self, p0, p1, color, width=0.04, a=1.0, px=None, bias=0.0):
        X, Y, Z = self.cam.project(np.array([p0, p1], float))
        if min(Z) <= self.near:
            return
        z = (Z[0] + Z[1]) / 2
        w = px if px is not None else max(1.0, self.cam.px(width, z))
        c = self._fog(np.asarray(color, float), z) if max(color) <= 1.0 else np.asarray(color, float)
        self.items.append((z + bias, 3, ((X[0], Y[0]), (X[1], Y[1]), tuple(c), w, a)))

    def strip(self, P, color, px=3.0, a=1.0, ramp=None, bias=0.0):
        """Đường gấp khúc: chiếu MỘT lần cho cả mảng điểm (nhanh). ramp=(k0, k1) làm sáng dần về cuối."""
        P = np.asarray(P, float)
        if len(P) < 2:
            return
        X, Y, Z = self.cam.project(P)
        base = np.asarray(color, float)
        n = len(P) - 1
        for i in range(n):
            if Z[i] <= self.near or Z[i + 1] <= self.near:
                continue
            k = 1.0 if ramp is None else ramp[0] + (ramp[1] - ramp[0]) * (i + 1) / n
            self.items.append(((Z[i] + Z[i + 1]) / 2 + bias, 3,
                               ((X[i], Y[i]), (X[i + 1], Y[i + 1]), tuple(base * k), px, a)))

    def polyline(self, pts, color, width=0.04, a=1.0, px=None, fade_tail=False):
        n = len(pts)
        for i in range(n - 1):
            k = (i + 1) / (n - 1) if fade_tail else 1.0
            self.line(pts[i], pts[i + 1], color, width, a * k, px)

    def glow(self, add, p, size, color, min_px=4.0):
        """Quầng sáng cộng (không cần sắp xếp)."""
        X, Y, Z = self.cam.p(p)
        if Z <= self.near:
            return
        s = max(min_px, self.cam.px(size, Z))
        if s < 6000:
            add.put(3, X, Y, s / 2, s / 2, tuple(color), 1.0)

    def beam(self, add, p0, p1, width, color):
        """Chùm sáng mềm cộng sáng (đèn chiếu, tia X) giữa hai điểm 3D."""
        X, Y, Z = self.cam.project(np.array([p0, p1], float))
        if min(Z) <= self.near:
            return
        w = self.cam.px(width, (Z[0] + Z[1]) / 2)
        dx, dy = X[1] - X[0], Y[1] - Y[0]
        half = math.hypot(dx, dy) / 2
        add.put(BEAM, (X[0] + X[1]) / 2, (Y[0] + Y[1]) / 2, half, max(2.0, w / 2), tuple(color), 1.0,
                math.atan2(dy, dx))

    def flush(self, img):
        self.items.sort(key=lambda it: -it[0])
        for _, kind, d in self.items:
            if kind == 0:
                pts, c, a = d
                img.quad(pts[0], pts[1], pts[2], pts[3], c, a)
            elif kind == 1:
                X, Y, rp, c, a, glassy = d
                img.put(SPHERE, X, Y, rp, rp, c, a, z=1.0 if glassy else 0.0)
            elif kind == 2:
                X, Y, rp, k, a = d
                img.put(NUCLEUS, X, Y, rp * 1.10, rp * 1.10, WHITE, a, z=TILES[k])
            else:
                p, q, c, w, a = d
                dx, dy = q[0] - p[0], q[1] - p[1]
                half = math.hypot(dx, dy) / 2
                img.put(LINE, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, half + w / 2 + 1, w / 2 + 1, c, a,
                        math.atan2(dy, dx), half, w / 2)
        self.items = []


# =====================================================================  hình học
def box(c, size):
    c = np.asarray(c, float)
    hx, hy, hz = np.asarray(size, float) / 2
    X, Y, Z = np.eye(3)
    faces = [(X * hx, Y * hy, Z * hz), (-X * hx, Z * hz, Y * hy), (Y * hy, Z * hz, X * hx),
             (-Y * hy, X * hx, Z * hz), (Z * hz, X * hx, Y * hy), (-Z * hz, Y * hy, X * hx)]
    out = []
    for n, u, v in faces:
        o = c + n
        out.append([o - u - v, o + u - v, o + u + v, o - u + v])
    return np.array(out)


def _frame(axis):
    axis = _norm(np.asarray(axis, float))
    e1 = np.cross(axis, [0.0, 0.0, 1.0]) if abs(axis[2]) < 0.9 else np.cross(axis, [1.0, 0.0, 0.0])
    e1 = _norm(e1)
    e2 = np.cross(e1, axis)
    return e1, axis, e2


def ring_pts(c, axis, r, h, angles):
    e1, ax, e2 = _frame(axis)
    a = np.asarray(angles)[:, None]
    return np.asarray(c, float) + r * np.cos(a) * e1 + h * ax + r * np.sin(a) * e2


def cylinder(c, axis, r, h0, h1, seg_n=24, caps=True, a0=0.0, a1=2 * math.pi, inward=False):
    ang = np.linspace(a0, a1, seg_n + 1)
    lo, hi = ring_pts(c, axis, r, h0, ang), ring_pts(c, axis, r, h1, ang)
    Q = []
    for i in range(seg_n):
        if inward:
            Q.append([lo[i], lo[i + 1], hi[i + 1], hi[i]])
        else:
            Q.append([lo[i], hi[i], hi[i + 1], lo[i + 1]])
    if caps:
        e1, ax, e2 = _frame(axis)
        ct, cb = np.asarray(c, float) + h1 * ax, np.asarray(c, float) + h0 * ax
        for i in range(seg_n):
            Q.append([ct, hi[i + 1], hi[i], hi[i]])
            Q.append([cb, lo[i], lo[i + 1], lo[i + 1]])
    return np.array(Q)


def annulus(c, axis, r0, r1, h, seg_n, a0, a1, up=True):
    ang = np.linspace(a0, a1, seg_n + 1)
    inn, out = ring_pts(c, axis, r0, h, ang), ring_pts(c, axis, r1, h, ang)
    Q = []
    for i in range(seg_n):
        if up:
            Q.append([inn[i], inn[i + 1], out[i + 1], out[i]])
        else:
            Q.append([inn[i], out[i], out[i + 1], inn[i + 1]])
    return np.array(Q)



# Camera utility bổ sung cho các video tương lai (giữ Cam3 gốc).
def cam_orbit(target,yaw0,yaw1,pitch,dist,u,t0,t1,ease=None):
    """Quay máy quanh mục tiêu, nội suy góc theo easing."""
    from .hoat_hinh import in_out_cubic
    e=ease or in_out_cubic
    return Cam3(target, yaw0+(yaw1-yaw0)*e(seg(u,t0,t1)), pitch, dist)


def cam_dolly(cam_a,cam_b,u,t0,t1,ease=None,arc=0.0):
    """Nội suy camera và đi cung theo trục đứng nếu arc != 0."""
    from .hoat_hinh import in_out_cubic
    e=ease or in_out_cubic
    p=e(seg(u,t0,t1))
    c=cam_mix(cam_a,cam_b,p)
    if arc:
        c=Cam3(c.target + np.array([0,math.sin(math.pi*p)*arc,0]),c.yaw,c.pitch,c.dist,c.fov,c.roll,c.sx,c.sy)
    return c


def cam_shake(cam,u,t0,amp,dur):
    """Rung camera tất định, suy giảm về 0."""
    x=seg(u,t0,t0+dur)
    if not 0<x<1:return cam
    factor=amp*(1-x)**2
    return Cam3(cam.target,cam.yaw+factor*math.sin(71*u),cam.pitch+factor*math.sin(91*u),
                cam.dist,cam.fov,cam.roll,cam.sx,cam.sy)
