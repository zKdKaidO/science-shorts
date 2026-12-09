"""Đạo cụ riêng của video "Lực từ vs lực Lorentz".

- Màu cố định: B xanh dương, I vàng, F/f đỏ, v trắng; hạt dương đỏ, electron xanh lơ;
  tay phải viền xanh, tay trái viền cam.
- hand(): bàn tay 3D lưới mượt (lòng bàn tay vát, 5 ngón × 3 đốt con nhộng, ngón cái xoay 90°).
- magnet_u(), wire, solenoid, hạt mang điện, lưới ×/• (từ trường vuông góc màn hình) bằng 2D.
- kiem_tra_chieu(): kiểm chiều mọi cảnh bằng tích có hướng numpy, chạy khi import.
Quy ước trục thế giới: x sang phải, y lên, z hướng về phía máy quay (yaw = 0).
  -> "vào màn hình" = −z (lưới ×), "ra màn hình" = +z (lưới •).
"""

import math
from functools import lru_cache

import numpy as np

from core.engine import W, circle, line as draw_line, planet, size_of
from core.khong_gian import Scene3
from core.luoi_3d import Mesh3D
from core.the_chu import chip, pop_in
from thu_vien_3d.hinh_hoc import Mesh, _from_faces, _merge, box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along

# ---------------------------------------------------------------- màu (0..1, >1 phát sáng)
C_B = np.array([0.35, 0.62, 1.30])        # đường sức từ
C_I = np.array([1.30, 1.05, 0.30])        # dòng điện
C_F = np.array([1.35, 0.28, 0.25])        # lực từ / lực Lorentz
C_V = np.array([1.05, 1.05, 1.10])        # vận tốc
C_POS = np.array([1.30, 0.30, 0.28])      # hạt dương
C_ELE = np.array([0.25, 1.05, 1.30])      # electron
C_CU = (0.95, 0.55, 0.30)                 # đồng
SKIN = (0.86, 0.69, 0.58)
RIM = {"R": np.array([0.30, 0.70, 1.40]), "L": np.array([1.40, 0.62, 0.18])}
# màu chữ (0..255) cho chip
T_B, T_I, T_F, T_V = (40, 90, 200), (170, 120, 0), (200, 30, 35), (60, 60, 70)
T_POS, T_ELE = (200, 40, 40), (0, 130, 170)

X3, Y3, Z3 = np.eye(3)


# ---------------------------------------------------------------- ma trận 4×4 (điểm theo cột)
def T(v):
    m = np.eye(4, dtype=np.float32)
    m[:3, 3] = v
    return m


def S(k):
    k = np.broadcast_to(np.asarray(k, np.float32), (3,))
    return np.diag([k[0], k[1], k[2], 1.0]).astype(np.float32)


def _rot(axis, t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    i, j = [(1, 2), (2, 0), (0, 1)][axis]
    m[i, i], m[i, j], m[j, i], m[j, j] = c, -s, s, c
    return m


def Rx(t): return _rot(0, t)
def Ry(t): return _rot(1, t)
def Rz(t): return _rot(2, t)


def basis(x_to, y_to, z_to):
    """Ma trận quay: trục cục bộ x, y, z -> các hướng thế giới đã cho (phải là phép quay thật)."""
    m = np.eye(4, dtype=np.float32)
    m[:3, 0], m[:3, 1], m[:3, 2] = x_to, y_to, z_to
    assert abs(np.linalg.det(m[:3, :3]) - 1.0) < 1e-5, "basis không phải phép quay"
    return m


def apply(M, p):
    return (np.asarray(M, float) @ np.r_[np.asarray(p, float), 1.0])[:3]


def apply_dir(M, d):
    v = np.asarray(M, float)[:3, :3] @ np.asarray(d, float)
    return v / max(1e-9, np.linalg.norm(v))


# ---------------------------------------------------------------- cảnh / nhãn
def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)          # lưới trước
    s3.flush(img)         # nét Scene3 sau


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=(176, 22, 30), size=40, angle=0.0, font=None,
            ymin=380, ymax=1560):
    """Chip bám điểm 3D, kẹp trong khung theo size_of (mép thẻ cách viền >= 40 px)."""
    q = on_screen(cam, p, m=-200)
    if q:
        im = chip(text, size, fg=fg, angle=angle, font=font)
        w, h = size_of(im)
        hw, hh = w / 2 - 25, h / 2 - 25
        x = min(max(q[0] + dx, hw + 40), W - hw - 40)
        y = min(max(q[1] + dy, ymin), ymax)
        pop_in(img, im, x, y, u, t0, t1)


def arrow(m, p0, p1, color, r=0.06, head=0.3, glow=0.4, a=1.0):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    if np.linalg.norm(p1 - p0) < 0.02 or a <= 0:
        return
    from thu_vien_3d.hinh_hoc import arrow3d
    m.draw(arrow3d(p0, p1, r, head, r * 2.6), color=tuple(color), glow=glow, alpha=min(1.0, a))


def right_angle(s3, p, a_dir, b_dir, s=0.35, a=1.0, color=(1.0, 1.0, 1.0)):
    p, a_dir, b_dir = (np.asarray(v, float) for v in (p, a_dir, b_dir))
    P = [p + a_dir * s, p + a_dir * s + b_dir * s, p + b_dir * s]
    s3.strip(np.array(P), np.array(color), px=3.0, a=a)


def current_marks(s3, p0, p1, u, color=C_I, n=7, speed=0.6, up=(0, 1, 0), size=0.13, a=1.0):
    """Các dấu mũi tên (chevron) chạy dọc dây theo chiều dòng điện p0 -> p1."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    if L < 1e-6 or a <= 0:
        return
    t = d / L
    up = np.asarray(up, float)
    up = up - t * (up @ t)
    up = up / max(1e-9, np.linalg.norm(up))
    for i in range(n):
        s = ((i + 0.5) / n + u * speed / L) % 1.0
        c = p0 + d * s
        fade = min(1.0, s * 6, (1 - s) * 6)
        for sg in (-1, 1):
            s3.line(c + t * size * 0.5, c - t * size * 0.5 + up * size * 0.6 * sg, color, px=4.0, a=a * fade)


def ring_arrows(s3, center, axis, r, color, n=4, a=1.0, px=3.5, phase=0.0, sense=1.0):
    """Đường sức tròn quanh trục `axis` (qua center), mũi tên theo chiều axis × r̂ (sense=1)."""
    center, axis = np.asarray(center, float), np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    e1 = np.cross(axis, [0.0, 0.0, 1.0]) if abs(axis[2]) < 0.9 else np.cross(axis, [1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(axis, e1)
    th = np.linspace(0, 2 * math.pi, 64)
    P = center + r * (np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2)
    s3.strip(P, np.asarray(color), px=px, a=a)
    for k in range(n):
        ang = 2 * math.pi * k / n + phase
        rh = math.cos(ang) * e1 + math.sin(ang) * e2
        tg = sense * np.cross(axis, rh)
        q = center + r * rh
        side = rh * 0.09
        s3.line(q + tg * 0.08, q - tg * 0.10 + side, np.asarray(color), px=px, a=a)
        s3.line(q + tg * 0.08, q - tg * 0.10 - side, np.asarray(color), px=px, a=a)


def field_grid(img, u, t0, into=True, box=(70, 600, 1010, 1440), step=118, a=1.0, size=20, t1=None):
    """Lưới ký hiệu từ trường vuông góc màn hình: × (vào) hoặc • (ra). Hiện lần lượt từ trên xuống."""
    x0, y0, x1, y1 = box
    col = tuple(C_B * 0.75)
    nx = int((x1 - x0) // step) + 1
    ny = int((y1 - y0) // step) + 1
    ox = x0 + (x1 - x0 - (nx - 1) * step) / 2
    oy = y0 + (y1 - y0 - (ny - 1) * step) / 2
    out = 1.0 if t1 is None else 1 - min(1.0, max(0.0, (u - t1) / 0.4))
    for j in range(ny):
        for i in range(nx):
            k = min(1.0, max(0.0, (u - t0 - 0.03 * (i + j)) / 0.3)) * a * out
            if k <= 0:
                continue
            x, y = ox + i * step, oy + j * step
            if into:
                draw_line(img, (x - size, y - size), (x + size, y + size), col, 4, 0.55 * k)
                draw_line(img, (x - size, y + size), (x + size, y - size), col, 4, 0.55 * k)
            else:
                circle(img, (x, y), size * 0.45, col, a=0.6 * k)
                circle(img, (x, y), size * 0.95, col, width=3, a=0.35 * k)


# ---------------------------------------------------------------- hạt mang điện
def particle(m, s3, add, p, kind="+", a=1.0, r=0.16):
    col = C_POS if kind == "+" else C_ELE
    m.draw(sphere_mesh(r, 24), xform=T(p), color=tuple(col * 0.85), glow=0.5, alpha=a, metal=0.3)
    s3.glow(add, p, r * 5, col * 0.45 * a)


def trail(s3, P, color, a=1.0, px=4.0):
    P = np.asarray(P, float)
    if len(P) >= 2:
        s3.strip(P, np.asarray(color), px=px, a=a)


# ---------------------------------------------------------------- nam châm chữ U + dây treo
GAP = 0.40     # nửa khe giữa hai cực (mặt cực ở y = ±GAP)


@lru_cache(maxsize=1)
def _magnet_parts():
    arm = box_mesh((1.7, 0.75, 2.6), 0.08)
    yoke = box_mesh((1.7, 1.0, 0.8), 0.08)
    return arm, yoke


def magnet_u(m, a=1.0, pos=(0.0, 0.0, 0.0)):
    """Cực N ở DƯỚI (đỏ), cực S ở TRÊN (xanh) -> B trong khe hướng LÊN (+y). Miệng chữ U mở về +z."""
    arm, yoke = _magnet_parts()
    p = np.asarray(pos, float)
    red, blue = (0.85, 0.16, 0.16), (0.16, 0.32, 0.85)
    yc = GAP + 0.375
    m.draw(arm, xform=T(p + (0, -yc, -0.9)), color=red, metal=0.5, alpha=a)
    m.draw(arm, xform=T(p + (0, yc, -0.9)), color=blue, metal=0.5, alpha=a)
    m.draw(yoke, xform=T(p + (0, -0.6, -2.55)), color=red, metal=0.5, alpha=a)
    m.draw(yoke, xform=T(p + (0, 0.6, -2.55)), color=blue, metal=0.5, alpha=a)


def gap_field(m, s3, a=1.0, xs=(-0.5, 0.0, 0.5), zs=(-1.2, -0.4), pos=(0, 0, 0)):
    p = np.asarray(pos, float)
    for x in xs:
        for z in zs:
            arrow(m, p + (x, -GAP + 0.03, z), p + (x, GAP - 0.03, z), C_B, r=0.025, head=0.14, glow=0.6, a=a)


def hung_wire(m, s3, swing, a=1.0, x0=-2.3, x1=2.3, top=2.6):
    """Đoạn dây đồng dọc x treo bởi 2 sợi chỉ; swing = góc lệch (rad) về phía +z. Trả về trung điểm dây."""
    L = top
    c = np.array([0.0, L * (1 - math.cos(swing)), L * math.sin(swing)])
    w = np.array([x1 - x0, 0.0, 0.0])
    m.draw(cylinder_mesh(0.06, 1.0, 16), xform=T(c) @ Rz(math.pi / 2) @ S((1, x1 - x0, 1)), color=C_CU, metal=0.6,
           alpha=a)
    for x in (x0 + 0.1, x1 - 0.1):
        s3.line((x, top, 0.0), (x, c[1], c[2]), (0.8, 0.82, 0.88), px=2.0, a=0.8 * a)
    return c


# ---------------------------------------------------------------- bàn tay 3D
@lru_cache(maxsize=64)
def _capsule(L, r0, r1, n=18):
    """Đốt ngón hình con nhộng dọc +y: khớp gốc ở y = 0, khớp ngọn ở y = L (bán cầu ở hai đầu)."""
    prof = [(r0 * math.cos(t), r0 * math.sin(t)) for t in np.linspace(-math.pi / 2, 0, 6)]
    prof += [(r1 * math.cos(t), L + r1 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 6)]
    prof[0] = (1e-4, prof[0][1])
    prof[-1] = (1e-4, prof[-1][1])
    return lathe(tuple(prof), n)


@lru_cache(maxsize=1)
def _palm():
    """Lòng bàn tay: hộp vát cạnh, hẹp dần về cổ tay, mặt lòng hơi lõm."""
    b = box_mesh((0.86, 0.94, 0.27), 0.13)
    v = b.vertices.astype(float).copy()
    k = (v[:, 1] + 0.47) / 0.94                       # 0 ở cổ tay -> 1 ở khớp ngón
    v[:, 0] *= 0.86 + 0.14 * k
    v[:, 2] -= 0.025 * np.exp(-(v[:, 0] / 0.3) ** 2 - ((v[:, 1] - 0.05) / 0.3) ** 2) * (v[:, 2] > 0)
    v[:, 1] += 0.51
    return Mesh(v, b.normals, b.indices)


@lru_cache(maxsize=1)
def _wrist():
    prof = ((0.001, -0.62), (0.22, -0.62), (0.25, -0.5), (0.25, -0.1), (0.29, 0.06), (0.30, 0.12), (0.001, 0.14))
    w = lathe(prof, 28)
    v = w.vertices.astype(float).copy()
    v[:, 0] *= 1.30
    v[:, 2] *= 0.62
    return Mesh(v, w.normals, w.indices)


@lru_cache(maxsize=1)
def _cuff():
    th = np.linspace(0, 2 * math.pi, 40, endpoint=False)
    P = np.stack([0.335 * np.cos(th), np.full_like(th, -0.42), 0.21 * np.sin(th)], 1)
    return tube_along(P, 0.035, 10, closed=True)


@lru_cache(maxsize=1)
def _thenar():
    s = sphere_mesh(0.2, 20)
    return Mesh(s.vertices * np.array([1.15, 1.5, 0.5], np.float32), s.normals, s.indices)


# (tên, x khớp gốc, y khớp gốc, độ dài 3 đốt, bán kính) — tỉ lệ theo bàn tay người trưởng thành
FINGERS = [("index", 0.300, 0.935, (0.37, 0.22, 0.19), 0.092),
           ("middle", 0.100, 0.975, (0.41, 0.255, 0.20), 0.096),
           ("ring", -0.100, 0.945, (0.385, 0.24, 0.19), 0.090),
           ("little", -0.290, 0.875, (0.30, 0.185, 0.17), 0.078)]
THUMB = ((0.33, 0.40, 0.03), (0.34, 0.28, 0.23), 0.105)

POSES = {
    # c: góc gập 3 khớp mỗi ngón (rad, gập về phía lòng bàn tay); s: góc xoè;
    # t: (choãi gốc, nâng gốc về phía lòng, gập khớp 1, gập khớp 2, bẻ ngang khớp 1)
    "open": dict(c=((0.10, 0.08, 0.05),) * 4, s=(0.16, 0.04, -0.08, -0.22), t=(0.80, 0.25, 0.10, 0.10, 0.10)),
    "grip": dict(c=((1.25, 1.50, 0.95), (1.30, 1.55, 0.95), (1.30, 1.55, 0.95), (1.30, 1.55, 0.90)),
                 s=(0.03, 0.0, -0.03, -0.07), t=(0.10, 0.45, 0.05, 0.10, 1.40)),
    "left_rule": dict(c=((0.06, 0.04, 0.03),) * 4, s=(0.03, 0.0, -0.03, -0.07),
                      t=(1.5708, 0.0, 0.02, 0.02, 0.0)),
    "wrap": dict(c=((0.85, 1.05, 0.65), (0.88, 1.08, 0.65), (0.88, 1.08, 0.65), (0.9, 1.1, 0.6)),
                 s=(0.03, 0.0, -0.03, -0.07), t=(0.10, 0.45, 0.05, 0.10, 1.40)),
    "flat": dict(c=((0.05, 0.04, 0.03),) * 4, s=(0.03, 0.0, -0.03, -0.07), t=(0.30, 0.15, 0.05, 0.05, 0.0)),
    "relax": dict(c=((0.35, 0.45, 0.30),) * 4, s=(0.10, 0.02, -0.06, -0.15), t=(0.70, 0.35, 0.20, 0.20, 0.15)),
}


def blend_pose(a, b, k):
    """Nội suy hai tư thế (tên hoặc dict); k đã qua hàm easing."""
    a = POSES[a] if isinstance(a, str) else a
    b = POSES[b] if isinstance(b, str) else b
    k = float(min(1.0, max(0.0, k)))
    return {key: np.asarray(a[key], float) * (1 - k) + np.asarray(b[key], float) * k for key in ("c", "s", "t")}


def _hand_parts(pose):
    """Danh sách (lưới, ma trận cục bộ) của bàn tay PHẢI. Khung cục bộ: ngón chỉ +y, lòng bàn tay
    hướng +z, ngón cái ở phía +x, cổ tay ở gốc toạ độ. Trả thêm các điểm mốc."""
    pose = POSES[pose] if isinstance(pose, str) else pose
    C, Sp, Tt = np.asarray(pose["c"], float), np.asarray(pose["s"], float), np.asarray(pose["t"], float)
    parts = [(_palm(), np.eye(4)), (_wrist(), np.eye(4)), (_thenar(), T((0.22, 0.34, 0.05)))]
    marks = {}
    for i, (name, x, y, Ls, r) in enumerate(FINGERS):
        M = T((x, y, 0.0)) @ Rz(-Sp[i])
        rads = (r, r * 0.92, r * 0.86, r * 0.80)
        joints = []
        for j in range(3):
            M = M @ Rx(C[i][j])
            joints.append(apply(M, (0, 0, 0)))
            parts.append((_capsule(round(Ls[j], 4), round(rads[j], 4), round(rads[j + 1], 4)), M @ S((1, 1, 0.88))))
            M = M @ T((0, Ls[j], 0))
        joints.append(apply(M, (0, 0, 0)))
        marks[name] = joints
    (bx, by, bz), Ls, r = THUMB
    phi, lift, f1, f2, b1 = Tt
    M = T((bx, by, bz)) @ Rz(-phi) @ Rx(lift)
    rads = (r, r * 0.92, r * 0.86, r * 0.80)
    joints = []
    for j in range(3):
        if j == 1:
            M = M @ Rz(-b1) @ Rx(f1)
        elif j == 2:
            M = M @ Rx(f2)
        joints.append(apply(M, (0, 0, 0)))
        parts.append((_capsule(round(Ls[j], 4), round(rads[j], 4), round(rads[j + 1], 4)), M @ S((1, 1, 0.9))))
        M = M @ T((0, Ls[j], 0))
    joints.append(apply(M, (0, 0, 0)))
    marks["thumb"] = joints
    return parts, marks


def _bake(parts, pre, offset=0.0):
    out = []
    for mesh, M in parts:
        A = np.asarray(pre, float) @ np.asarray(M, float)
        v = mesh.vertices.astype(float)
        n = mesh.normals.astype(float)
        if offset:
            v = v + n * offset
        v = v @ A[:3, :3].T + A[:3, 3]
        nn = n @ np.linalg.inv(A[:3, :3])
        nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
        out.append(Mesh(v, nn, mesh.indices))
    return _merge(out)


def hand_frame(side, pose, xform):
    """Các mốc của bàn tay trong toạ độ thế giới (không vẽ)."""
    parts, marks = _hand_parts(pose)
    mir = S((-1, 1, 1)) if side == "L" else np.eye(4)
    A = np.asarray(xform, float) @ mir
    w = {k: [apply(A, p) for p in v] for k, v in marks.items()}
    mid = w["middle"]
    info = dict(wrist=apply(A, (0, 0, 0)), palm=apply(A, (0.0, 0.5, 0.14)),
                normal=apply_dir(A, (0, 0, 1)), fingers=apply_dir(A, (0, 1, 0)),
                thumb_tip=w["thumb"][-1], thumb_dir=(w["thumb"][-1] - w["thumb"][1]) /
                np.linalg.norm(w["thumb"][-1] - w["thumb"][1]),
                mid_tip=mid[-1], grip=np.mean([mid[0], mid[1], mid[2], mid[3]], axis=0), joints=w)
    return info


def grip_local(pose="grip"):
    """Tâm vòng nắm (nơi dây đi qua) trong khung cục bộ tay phải."""
    _, marks = _hand_parts(pose)
    pts = [p for name in ("index", "middle", "ring", "little") for p in marks[name][:4]]
    c = np.mean(pts, axis=0)
    return np.array([0.0, c[1], c[2]])


def hand(m, s3, add, side, pose, xform, a=1.0, rim=1.0):
    """Vẽ bàn tay. side 'R'/'L' (tay trái = ảnh gương của tay phải qua mặt phẳng x = 0 cục bộ);
    pose: tên trong POSES hoặc dict (blend_pose); xform: 4×4 đặt tay vào thế giới. Trả hand_frame()."""
    if a <= 0.01:
        return hand_frame(side, pose, xform)
    parts, _ = _hand_parts(pose)
    mir = S((-1, 1, 1)) if side == "L" else np.eye(4)
    m.draw(_bake(parts, mir), xform=xform, color=SKIN, metal=0.12, alpha=a)
    m.draw(_bake([(_cuff(), np.eye(4))], mir), xform=xform, color=tuple(RIM[side]), glow=0.9, alpha=a)
    if rim > 0 and a >= 0.999:   # viền sáng (chỉ khi tay hiện rõ; lúc mờ dần bỏ viền để không nhuộm màu): vỏ phồng 0,03 lùi ra sau theo hướng nhìn -> chỉ lộ ở đường viền bóng
        k = float(np.linalg.norm(np.asarray(xform, float)[:3, 0]))          # tỉ lệ phóng của bàn tay
        back = T(np.asarray(m.cam.f, float) * 0.14 * k)
        m.draw(_bake(parts, mir, offset=0.03), xform=back @ np.asarray(xform, float), color=tuple(RIM[side] * rim),
               glow=0.9)
    return hand_frame(side, pose, xform)


def grip_radius(pose="grip"):
    """Bán kính lòng nắm (khoảng cách trung bình từ tâm nắm tới mặt trong các đốt ngón), khung cục bộ."""
    _, marks = _hand_parts(pose)
    g = grip_local(pose)
    d = [np.hypot(p[1] - g[1], p[2] - g[2]) for n in ("index", "middle", "ring") for p in marks[n][1:3]]
    return float(np.mean(d)) - 0.09


def place_grip(side, R, center, scale=1.0, pose="grip"):
    """xform đặt tay (tư thế nắm `pose`) sao cho tâm vòng nắm trùng `center`; R là ma trận quay 4×4."""
    g = grip_local(pose)
    if side == "L":
        g = g * np.array([-1, 1, 1])
    return T(center) @ R @ S(scale) @ T(-g)


# ---------------------------------------------------------------- ống dây
@lru_cache(maxsize=4)
def solenoid_mesh(R=0.42, length=3.0, turns=11):
    n = turns * 28
    th = np.linspace(0, 2 * math.pi * turns, n)
    x = np.linspace(-length / 2, length / 2, n)
    # quấn để dòng điện (theo chiều tăng th) quay dương quanh +x -> đầu N ở +x
    P = np.stack([x, R * np.cos(th), R * np.sin(th)], 1)
    return tube_along(P, 0.045, 8)


def solenoid_current_dir(p):
    """Chiều dòng điện trong vòng dây tại điểm p (trên mặt ống): x̂ × r̂ (quay dương quanh +x)."""
    r = np.array([0.0, p[1], p[2]])
    return np.cross(X3, r / np.linalg.norm(r))


# ---------------------------------------------------------------- Trái Đất + cực quang
def earth(img, s3, add, cam, c=(0, 0, 0), R=1.6, spin=0.0, a=1.0, aurora=1.0, t=0.0):
    c = np.asarray(c, float)
    x, y, z = cam.p(c)
    if z > 0:
        planet(img, x, y, cam.px(R, z), spin=spin, a=a)
    if aurora > 0:
        for pole in (1, -1):
            for i in range(36):
                ph = 2 * math.pi * i / 36
                lat = math.radians(68 + 4 * math.sin(3 * ph + t * 2))
                base = c + R * np.array([math.cos(lat) * math.cos(ph), pole * math.sin(lat), math.cos(lat) * math.sin(ph)])
                up = (base - c) / R
                h = 0.18 + 0.12 * (0.5 + 0.5 * math.sin(5 * ph + t * 3))
                s3.line(base + up * 0.04, base + up * (0.04 + h), (0.3, 1.4, 0.55), px=3.0,
                        a=0.55 * aurora * a * (0.6 + 0.4 * math.sin(ph * 7 + t * 4)))


def dipole_line(c, R, lat0, n=60, side=1.0, plane_ang=0.0):
    """Đường sức lưỡng cực Trái Đất: r = L cos²λ, trong mặt phẳng kinh tuyến."""
    Lr = R / math.cos(lat0) ** 2
    lam = np.linspace(-lat0, lat0, n)
    r = Lr * np.cos(lam) ** 2
    ca, sa = math.cos(plane_ang), math.sin(plane_ang)
    xs = side * r * np.cos(lam)
    return np.stack([c[0] + xs * ca, c[1] + r * np.sin(lam), c[2] + xs * sa], 1)


# ---------------------------------------------------------------- thẻ công thức có ký hiệu Inter thiếu
_INTER_MISSING = set("⊥∥∠∇∝⋅")


@lru_cache(maxsize=16)
def sym_card(text, size=60, label=None):
    """Như core.the_chu.formula_card, nhưng ký tự Inter không có (⊥ ∥ ∠ ...) vẽ bằng DejaVu Sans Mono."""
    from PIL import Image, ImageDraw
    from core import the_chu as TC
    from core.engine import RS, _font
    face = _font(TC.INTER, int(size * RS))
    alt = _font(str(TC.FONT / "DejaVuSansMono.ttf"), int(size * 1.05 * RS))
    small = _font(TC.INTER_MED, int(max(24, size * 0.5) * RS))
    runs = [(ch, alt if ch in _INTER_MISSING else face) for ch in text]
    widths = [f.getlength(ch) for ch, f in runs]
    l, t, r, b = face.getbbox("EBvF")
    tw, th = sum(widths), b - t
    lab_h = 0
    if label:
        lb = small.getbbox(label.upper())
        tw = max(tw, lb[2] - lb[0])
        lab_h = small.getbbox("Ag")[3] + 10 * RS
    pad, bar = 30 * RS, 12 * RS
    ww, hh = int(tw + 2 * pad + bar), int(th + 2 * pad + lab_h)
    im = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, ww - 1, hh - 1), radius=16 * RS, fill=(250, 250, 250, 255))
    d.rounded_rectangle((0, 0, bar + 16 * RS, hh - 1), radius=16 * RS, fill=TC.RED)
    d.rectangle((bar, 0, bar + 16 * RS, hh - 1), fill=(250, 250, 250, 255))
    if label:
        d.text((bar + pad, pad * 0.7), label.upper(), font=small, fill=(150, 30, 40))
    x = bar + pad
    for (ch, f), w in zip(runs, widths):
        d.text((x, pad + lab_h + th), ch, font=f, fill=TC.INK_DARK, anchor="ls")
        x += w
    return TC._finish(TC._shadow(im, 16, (0, 10), .5))


def field_mark(img, x, y, into=True, a=1.0, size=26):
    """Ký hiệu B vuông góc màn hình tại một điểm: ⊗ (vào) hoặc ⊙ (ra), vẽ 2D."""
    col = tuple(C_B)
    circle(img, (x, y), size, col, width=4, a=a)
    if into:
        k = size * 0.62
        draw_line(img, (x - k, y - k), (x + k, y + k), col, 5, a)
        draw_line(img, (x - k, y + k), (x + k, y - k), col, 5, a)
    else:
        circle(img, (x, y), size * 0.28, col, a=a)


@lru_cache(maxsize=16)
def sym_chip(text, size=46, fg=(176, 22, 30)):
    """Chip trắng chữ màu; ký tự Inter thiếu (⊥ ...) vẽ bằng DejaVu Sans Mono."""
    from PIL import Image, ImageDraw
    from core import the_chu as TC
    from core.engine import RS, _font
    face = _font(TC.INTER, int(size * RS))
    alt = _font(str(TC.FONT / "DejaVuSansMono.ttf"), int(size * 1.05 * RS))
    runs = [(ch, alt if ch in _INTER_MISSING else face) for ch in text]
    widths = [f.getlength(ch) for ch, f in runs]
    l, t, r, b = face.getbbox("fvF")
    tw, th = sum(widths), b - t
    px, py = 34 * RS, 24 * RS
    ww, hh = int(tw + 2 * px), int(th + 2 * py)
    im = Image.new("RGBA", (ww, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, ww - 1, hh - 1), radius=hh // 2, fill=(250, 250, 250, 255))
    x = px
    for (ch, f), w in zip(runs, widths):
        d.text((x, py + th), ch, font=f, fill=tuple(fg), anchor="ls")
        x += w
    return TC._finish(TC._shadow(im, 14, (0, 8), .45))


# ---------------------------------------------------------------- hướng đặt tay cho từng cảnh (dùng chung + kiểm)
# K3/K7: N dưới, S trên -> B = +y; dòng điện dọc +x -> F = +z (dây văng ra miệng nam châm, về phía máy quay)
B_K3, I_K3 = Y3.copy(), X3.copy()
# tay trái K7: ngón -> I (+x), lòng bàn tay úp xuống (pháp tuyến −y, B đâm vào lòng), ngón cái (−x cục bộ) -> +z
R_K7 = basis(-Z3, X3, -Y3)
# K5: dây thẳng đứng, I = +y; tay phải nắm, ngón cái (x cục bộ) -> +y, ngón duỗi về +x, lòng tay hướng −z
R_K5 = basis(Y3, X3, -Z3)
# K6: ống dây trục x, đầu N ở +x; tay phải nắm từ phía sau, 4 ngón vắt qua mặt trước ống, ngón cái -> +x
R_K6 = basis(X3, Y3, Z3)
# K8: hai dây đứng, I = +y. Tay trái ở dây phải: lòng tay hướng +z (B = −z đâm vào), ngón -> +y, ngón cái -> −x
R_K8L = basis(X3, Y3, Z3)
# K10/K13: tay trái, v (I) = +x, B = −z: ngón -> +x, lòng tay hướng +z, ngón cái -> +y
R_K10 = basis(-Y3, X3, Z3)
# K13: tay phải kiểu sách nước ngoài (quy tắc lòng bàn tay phải): ngón cái = I (+x), 4 ngón = B (−z), lòng tay = F
R_K13R = basis(X3, -Z3, Y3)


def kiem_tra_chieu():
    """Kiểm chiều vật lí của mọi cảnh bằng tích có hướng. Gọi khi import; sai là dừng ngay."""
    def same(a, b):
        return np.allclose(np.asarray(a, float), np.asarray(b, float), atol=1e-6)

    # Lực lên dây F ∝ I × B ; lên điện tích dương F ∝ v × B ; electron đảo chiều.
    F3 = np.cross(I_K3, B_K3)
    assert same(F3, Z3), "K3: dây phải văng về +z (ra miệng nam châm)"
    # K7: ba bước tay trái khớp với F của K3
    hf = hand_frame("L", "left_rule", R_K7)
    assert same(hf["fingers"], I_K3), "K7: 4 ngón phải theo I"
    assert same(-hf["normal"], B_K3), "K7: B phải đâm vào lòng bàn tay"
    assert np.dot(hf["thumb_dir"], F3) > 0.97, "K7: ngón cái phải trùng F (hướng dây văng ở K3)"
    # K5: dây đứng I = +y; nhìn từ trên xuống (từ +y) đường sức ngược chiều kim đồng hồ.
    r = X3
    Bdir = np.cross(Y3, r)                         # chiều đường sức tại điểm r (định luật Biot–Savart)
    assert np.cross(r, Bdir)[1] > 0, "K5: đường sức phải quay dương quanh +y (CCW nhìn từ trên)"
    hf = hand_frame("R", "grip", R_K5)
    assert np.dot(hf["thumb_dir"], Y3) > 0.9, "K5: ngón cái phải chỉ chiều I"
    # chiều cuộn 4 ngón của tay phải: quay từ hướng duỗi về phía lòng bàn tay, trục quay = ngón cái
    curl_axis = np.cross(hf["fingers"], hf["normal"])
    assert np.dot(curl_axis, Y3) > 0.9, "K5: 4 ngón phải cuộn cùng chiều đường sức"
    # K6: ống dây, dòng điện quay dương quanh +x => B trong lòng ống = +x => đầu N ở +x.
    p = np.array([0.0, 0.0, 1.0])
    assert np.cross(p, solenoid_current_dir(p))[0] > 0, "K6: dòng điện phải quay dương quanh +x"
    hf = hand_frame("R", "grip", R_K6)
    assert np.dot(hf["thumb_dir"], X3) > 0.9, "K6: ngón cái phải chỉ đầu N (+x)"
    assert np.dot(np.cross(hf["fingers"], hf["normal"]), X3) > 0.9, "K6: 4 ngón phải cuộn theo dòng điện"
    # K8: hai dây song song cùng chiều -> hút nhau
    B_at_right = np.cross(Y3, X3)                  # trường của dây trái tại dây phải (r̂ = +x)
    assert same(B_at_right, -Z3), "K8: trường dây trái tại dây phải là −z (vào màn hình)"
    F_right = np.cross(Y3, B_at_right)
    assert same(F_right, -X3), "K8: lực lên dây phải phải hướng về dây trái (hút)"
    hf = hand_frame("L", "left_rule", R_K8L)
    assert same(-hf["normal"], B_at_right) and same(hf["fingers"], Y3) and np.dot(hf["thumb_dir"], F_right) > 0.97
    # K9: dòng điện +x, B = −z: electron trôi −x; lực lên từng electron cùng chiều lực lên dây.
    I9, B9 = X3, -Z3
    v_e = -I9
    f_e = -1.0 * np.cross(v_e, B9)
    assert same(f_e, np.cross(I9, B9)) and same(f_e, Y3), "K9: Σf phải bằng F (cùng chiều +y)"
    # K10: v = +x, B = −z: hạt dương lên, electron xuống
    f_pos = np.cross(X3, -Z3)
    assert same(f_pos, Y3) and same(-f_pos, -Y3), "K10: dương lên, electron xuống"
    hf = hand_frame("L", "left_rule", R_K10)
    assert same(hf["fingers"], X3) and same(-hf["normal"], -Z3) and np.dot(hf["thumb_dir"], Y3) > 0.97
    # K11: B = −z, hạt dương quay ngược chiều kim đồng hồ (CCW) trên màn hình
    rr = -Y3                                       # hạt ở đáy quỹ đạo, tâm phía trên
    v = np.cross(Z3, rr)                           # CCW
    assert same(v, X3) and same(np.cross(v, -Z3), -rr), "K11: lực hướng tâm khi quay CCW"
    # K13: quy tắc lòng bàn tay phải (sách nước ngoài) cho cùng F với tay trái SGK
    hf_r = hand_frame("R", "left_rule", R_K13R)
    assert np.dot(hf_r["thumb_dir"], X3) > 0.97 and same(hf_r["fingers"], -Z3) and same(hf_r["normal"], Y3)
    assert same(np.cross(X3, -Z3), Y3), "K13: hai quy tắc cùng cho F = +y"
    # K14: electron sang phải, B vào màn hình -> lệch XUỐNG
    assert same(-1.0 * np.cross(X3, -Z3), -Y3), "K14: electron phải lệch xuống"
    return True


kiem_tra_chieu()
