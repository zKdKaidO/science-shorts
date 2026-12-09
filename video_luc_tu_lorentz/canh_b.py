"""Khung 8–14: hai dây song song, lực Lorentz, không sinh công, ứng dụng, so sánh, câu hỏi cuối."""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, circle, line as draw_line, seg
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Cam3, cam_path, look_at
from core.the_chu import chip, extrude, formula_card, frame_box, pop_in, ribbon, slam, slide, wipe
from core.typography import line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import Mesh, _from_faces, cylinder_mesh, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz
from canh_a import motor, speaker

TOP = ZONE_TOP + 30
FORM_Y = ZONE_TOP + 230
LOW = ZONE_LOW - 30


# =====================================================================  KHUNG 8 — hai dây song song
WX = 1.3


def _bent_wire(m, x, bow, a=1.0):
    ys = np.linspace(-3.6, 3.6, 40)
    xs = x - np.sign(x) * bow * np.cos(ys / 3.6 * math.pi / 2)
    m.draw(tube_along(np.stack([xs, ys, np.zeros(40)], 1), 0.08, 12), color=G.C_CU, metal=0.6, alpha=a)


def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((1.8, 1.6, 12.0), (0, 0.2, 0), 38, sy=20)),
                       (6.8, look_at((-1.2, 1.2, 12.0), (0, 0.2, 0), 38, sy=20)),
                       (D, look_at((0.3, 1.0, 13.0), (0, 0.0, 0), 38, sy=20))])
    m, s3 = G.scene(cam, 6, 40)
    bow = 0.38 * out_cubic(seg(u, 8.6, 9.6))
    for x in (-WX, WX):
        _bent_wire(m, x, bow)
        G.current_marks(s3, (x, -3.6, 0.12), (x, 3.6, 0.12), u, n=8, up=(1, 0, 0), size=0.15)
    # tay phải nắm dây trái -> đường sức của dây trái quét qua dây phải
    kr = seg(u, 3.9, 4.4) * (1 - seg(u, 6.4, 7.0))
    if kr > 0:
        kg = in_out_cubic(seg(u, 4.0, 4.9))
        X = G.place_grip("R", G.R_K5, (-WX, 0.9, 0), scale=0.9)
        G.hand(m, s3, add, "R", G.blend_pose("open", "grip", kg), T((0, 0, 0.9 * (1 - kg))) @ X, a=kr)
    kring = seg(u, 5.0, 6.4) * (1 - 0.6 * seg(u, 8.4, 9.0))
    if kring > 0:
        for y in (-1.6, 1.6):
            G.ring_arrows(s3, (-WX, y, 0), G.Y3, 0.6 + 2.0 * WX * out_cubic(seg(u, 5.0, 6.4)) / 1.0 * 0.95, G.C_B,
                          n=4, a=0.8 * kring, phase=u * 0.8)
    # tay trái ở dây phải: B (−z) đâm vào lòng bàn tay, ngón theo I (+y), ngón cái -> −x (về dây trái)
    kl = seg(u, 7.0, 7.4) * (1 - seg(u, 9.6, 10.2))
    B_at = np.cross(G.Y3, G.X3)                       # trường dây trái tại dây phải = −z
    F_right = np.cross(G.Y3, B_at)                    # = −x: hút
    if kl > 0:
        X = T((WX, -0.95, -0.36)) @ G.R_K8L @ S(0.9)
        G.hand(m, s3, add, "L", "left_rule", T((1.0 * (1 - seg(u, 7.0, 7.6)), 0, 0)) @ X, a=kl)
    if u > 7.8:
        for x, sg in ((WX, 1), (-WX, -1)):
            if sg < 0 and u < 8.3:
                continue
            p = np.array([x - np.sign(x) * bow, 0.0, 0.15])
            t0 = 7.8 if sg > 0 else 8.3
            G.arrow(m, p, p + F_right * sg * 1.0 * out_back(seg(u, t0, t0 + 0.4)), G.C_F, r=0.07, head=0.28)
    G.flush(img, m, s3)
    if 5.8 < u < 9.0:
        q = cam.p((WX, 1.6, 0))
        G.field_mark(img, q[0] + 70, q[1], into=True, a=seg(u, 5.8, 6.2) * (1 - seg(u, 8.6, 9.0)))
        line(img, "B", q[0] + 130, q[1], u, 5.8, 8.6, style="h2", color=G.T_B)
    G.chip_at(img, cam, (-WX, 2.4, 0), "I", u, 0.6, dx=-70, dy=0, fg=G.T_I, size=42)
    G.chip_at(img, cam, (WX, 2.4, 0), "I", u, 0.9, dx=70, dy=0, fg=G.T_I, size=42)
    pop_in(img, chip("same direction → attract", 42, fg=G.T_F), CX, FORM_Y, u, 8.8)
    slide(img, frame_box("RIGHT hand: field", "LEFT hand: force", 48, 48), CX, LOW, u, 10.4)
    wipe(img, ribbon("TWO PARALLEL WIRES", 54), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 9 — phóng to vào trong dây
T9_IN, T9_F, T9_SUM = 0.4, 6.3, 11.7


def _lattice():
    xs = np.arange(-7.5, 7.6, 0.75)
    pts = [(x, y, z) for x in xs for y in (-0.55, 0.0, 0.55) for z in (-0.5, 0.25)]
    return np.array(pts)


LATTICE = _lattice()
RNG9 = np.random.default_rng(9)
ELECTRONS = np.c_[RNG9.uniform(-7.5, 7.5, 70), RNG9.uniform(-0.75, 0.75, 70), RNG9.uniform(-0.6, 0.45, 70)]


def khung9(img, add, u, D):
    dive = in_out_cubic(seg(u, T9_IN, 2.8)) * (1 - in_out_cubic(seg(u, T9_SUM, 13.6)))
    cam = Cam3((0.0, 0.0, 0.0), yaw=0.0, pitch=0.0, dist=17.0 - 12.6 * dive, fov=38, sy=60)
    m, s3 = G.scene(cam, 1, 40)
    G.field_grid(img, u, 0.2, into=True, box=(60, 600, 1020, 1460), step=120, a=0.5 + 0.3 * (1 - dive))
    m.draw(cylinder_mesh(1.0, 1.0, 40, caps=False), xform=Rz(math.pi / 2) @ S((1, 16.0, 1)), color=G.C_CU, metal=0.5,
           alpha=0.18 + 0.55 * (1 - dive))
    kin = seg(u, 1.2, 2.2)
    if kin > 0:
        for p in LATTICE:                                # ion dương đứng yên
            s3.sphere(p + 0.02 * np.sin(u * 7 + p[0] * 3), 0.12, (1.25, 0.95, 0.35), kin)
        drift = -0.45 * u                                 # electron trôi NGƯỢC chiều dòng điện (I = +x)
        for i, p in enumerate(ELECTRONS):
            x = (p[0] + drift + 7.5) % 15.0 - 7.5
            q = np.array([x, p[1] + 0.05 * math.sin(u * 5 + i), p[2]])
            s3.sphere(q, 0.08, tuple(G.C_ELE), kin)
            s3.glow(add, q, 0.3, G.C_ELE * 0.35 * kin)
            if u > T9_F:                                  # lực Lorentz nhỏ lên từng electron: −e (v × B) = +y
                fe = -1.0 * np.cross(-G.X3, -G.Z3)
                kf = seg(u, T9_F + 0.02 * (i % 20), T9_F + 0.4 + 0.02 * (i % 20)) * (1 - seg(u, T9_SUM, T9_SUM + 1.2))
                if kf > 0:
                    s3.line(q, q + fe * 0.32, tuple(G.C_F), px=3.0, a=kf)
                    s3.line(q + fe * 0.32, q + fe * 0.22 + (0.06, 0, 0), tuple(G.C_F), px=3.0, a=kf)
                    s3.line(q + fe * 0.32, q + fe * 0.22 - (0.06, 0, 0), tuple(G.C_F), px=3.0, a=kf)
    G.current_marks(s3, (-7.0, 1.25, 0.3), (7.0, 1.25, 0.3), u, n=10, a=(1 - dive) ** 2)
    if u > T9_SUM + 0.6:                                  # tổng: lực từ lên cả sợi dây
        k = out_back(seg(u, T9_SUM + 0.6, T9_SUM + 1.4))
        G.arrow(m, (0, 1.1, 0.3), (0, 1.1 + 2.4 * k, 0.3), G.C_F, r=0.16, head=0.6, glow=0.6)
    G.flush(img, m, s3)
    pop_in(img, chip("electron", 42, fg=G.T_ELE), CX, LOW, u, 3.4, T9_F - 0.1)
    pop_in(img, chip("tiny force on each charge", 42, fg=G.T_F), CX, LOW, u, T9_F + 0.4, T9_SUM - 0.2)
    pop_in(img, chip("Σ f = F", 52, fg=G.T_F), CX, LOW, u, T9_SUM + 1.2)
    wipe(img, ribbon("INSIDE THE WIRE", 56), CX, TOP, u, 0.3, 7.4)
    slam(img, extrude("LORENTZ", 100), CX, TOP + 10, u, 7.6, T9_SUM)
    wipe(img, ribbon("ADD THEM ALL UP", 56), CX, TOP, u, T9_SUM + 0.3)
    return 0.0, 0.0


# =====================================================================  KHUNG 10 — lực Lorentz: độ lớn và chiều
T10_HAND, T10_NEG, T10_CURVE = 4.6, 9.4, 11.4
Y_POS, Y_NEG = 0.9, -1.0
R10 = 0.75


def _x10(u):
    return -1.9 + 0.11 * min(u, T10_CURVE)


def _path10(u, y0, sgn):
    """Trước T10_CURVE: bay thẳng sang phải. Sau đó quay tròn: dương CCW (cong lên), electron CW (cong xuống)."""
    x0 = _x10(T10_CURVE)
    if u < T10_CURVE:
        return np.array([_x10(u), y0, 0.0]), G.X3.copy()
    ang = (u - T10_CURVE) * 1.8
    R = R10
    c = np.array([x0, y0 + sgn * R, 0.0])
    p = c + R * np.array([math.sin(ang), -sgn * math.cos(ang), 0.0])
    v = np.array([math.cos(ang), sgn * math.sin(ang), 0.0])
    return p, v


def khung10(img, add, u, D):
    cam = Cam3((0.2, 0.0, 0), yaw=0.0, pitch=0.0, dist=18.0, fov=38)
    m, s3 = G.scene(cam, 6, 40)
    G.field_grid(img, u, 0.1, into=True, box=(60, 640, 1020, 1400), step=120, a=0.7)
    pp, vp = _path10(u, Y_POS, 1)
    pe, ve = _path10(u, Y_NEG, -1)
    fpos = np.cross(vp, -G.Z3)                                 # q > 0: f ∝ v × B
    fneg = -np.cross(ve, -G.Z3)                                # q < 0: đảo chiều
    if u > T10_CURVE:
        for y0, sgn in ((Y_POS, 1), (Y_NEG, -1)):
            us = np.linspace(T10_CURVE, u, 30)
            P = np.array([_path10(t, y0, sgn)[0] for t in us])
            G.trail(s3, P, G.C_POS if sgn > 0 else G.C_ELE, a=0.8)
    G.particle(m, s3, add, pp, "+", a=seg(u, 0.2, 0.6))
    G.particle(m, s3, add, pe, "-", a=seg(u, 0.4, 0.8))
    G.arrow(m, pp + vp * 0.2, pp + vp * 1.1, G.C_V, r=0.04, head=0.22, a=seg(u, 0.6, 1.0))
    G.arrow(m, pe + ve * 0.2, pe + ve * 1.1, G.C_V, r=0.04, head=0.22, a=seg(u, 0.8, 1.2))
    # bàn tay trái cho hạt dương: ngón theo v, B vào lòng bàn tay, ngón cái lên
    kh = seg(u, T10_HAND, T10_HAND + 0.5) * (1 - seg(u, T10_CURVE - 0.6, T10_CURVE))
    if kh > 0:
        k = in_out_cubic(seg(u, T10_HAND, T10_HAND + 1.2))
        X = T(pp + (-0.75, -0.42, -0.5)) @ G.R_K10 @ S(0.8)
        G.hand(m, s3, add, "L", G.blend_pose("open", "left_rule", k), T((0, -1.2 * (1 - k), 0)) @ X, a=kh)
    if u > 8.0:
        G.arrow(m, pp + fpos * 0.2, pp + fpos * 1.2 * out_back(seg(u, 8.0, 8.4)), G.C_F, r=0.06, head=0.26)
    if u > 9.8:
        flip = seg(u, 10.3, 10.6)
        d = fpos * (1 - 2 * flip) if flip < 1 else fneg
        L = 1.2 * out_back(seg(u, 9.8, 10.2)) * abs(1 - 2 * flip)
        if L > 0.05:
            G.arrow(m, pe + d * 0.2, pe + d * (0.2 + L), G.C_F, r=0.06, head=0.26)
    G.flush(img, m, s3)
    G.chip_at(img, cam, pp + (0, 0.5, 0), "q > 0", u, 1.0, T10_CURVE - 0.2, dx=0, dy=-50, fg=G.T_POS, size=38)
    G.chip_at(img, cam, pe + (0, -0.5, 0), "electron", u, 1.2, 9.6, dx=0, dy=50, fg=G.T_ELE, size=38)
    G.chip_at(img, cam, pp + (1.2, 0.0, 0), "I", u, 5.4, 6.3, dy=-60, fg=G.T_I, size=44)
    G.chip_at(img, cam, pp + (1.2, 0.0, 0), "v", u, 6.5, T10_CURVE - 0.2, dy=-60, fg=G.T_V, size=44)
    pop_in(img, chip("q < 0: reverse!", 42, fg=G.T_F, angle=-3), 790, 1190, u, 10.6)
    pop_in(img, formula_card("f = |q|·v·B·sinα", 56, label="Lorentz force"), CX, LOW, u, 1.0)
    wipe(img, ribbon("LORENTZ FORCE", 58), CX, TOP, u, 0.2)
    return impact_shake(u, 10.4, 3.0)


# =====================================================================  KHUNG 11 — không sinh công, chỉ bẻ hướng
C11, R11, W11 = np.array([0.0, -0.3, 0.0]), 1.75, 1.55


def khung11(img, add, u, D):
    cam = cam_path(u, [(0.0, Cam3((0, 0.3, 0), yaw=0.0, pitch=0.0, dist=16.5, fov=38)),
                       (D, Cam3((0, 0.3, 0), yaw=0.18, pitch=0.12, dist=16.0, fov=38))])
    m, s3 = G.scene(cam, 6, 40)
    G.field_grid(img, u, 0.1, into=True, box=(60, 640, 1020, 1380), step=120, a=0.6)
    t = max(0.0, u - 0.6)
    ang = t * W11
    r_hat = np.array([math.sin(ang), -math.cos(ang), 0.0])
    p = C11 + R11 * r_hat
    v = np.cross(G.Z3, r_hat)                                  # CCW
    f = np.cross(v, -G.Z3)                                     # q > 0, B = −z -> hướng tâm
    angs = np.linspace(max(0.0, ang - 2 * math.pi), ang, 90)
    G.trail(s3, C11 + R11 * np.stack([np.sin(angs), -np.cos(angs), np.zeros_like(angs)], 1), G.C_POS * 1.1, px=5)
    G.particle(m, s3, add, p, "+")
    G.arrow(m, p + v * 0.2, p + v * 1.3, G.C_V, r=0.05, head=0.26)
    G.arrow(m, p + f * 0.2, p + f * 1.1, G.C_F, r=0.05, head=0.26)
    G.right_angle(s3, p, v, f, s=0.3, a=seg(u, 1.0, 1.4))
    G.flush(img, m, s3)
    # đồng hồ tốc độ: kim đứng yên
    kg = seg(u, 4.0, 4.5)
    if kg > 0:
        cx, cy, R = 870, 1440, 70
        th = np.linspace(math.pi, 2 * math.pi, 30)
        for a0, a1 in zip(th, th[1:]):
            draw_line(img, (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1)),
                      (0.75, 0.8, 0.95), 5, kg)
        na = math.pi + 0.62 * math.pi
        draw_line(img, (cx, cy), (cx + 0.85 * R * math.cos(na), cy + 0.85 * R * math.sin(na)), tuple(G.C_V), 6, kg)
        circle(img, (cx, cy), 9, (1.0, 1.0, 1.0), a=kg)
        line(img, "speed: constant", cx, cy + 50, u, 4.0, None, style="label", color=(230, 232, 240))
    pop_in(img, G.sym_chip("f ⊥ v", 50), 230, 1440, u, 1.4)
    pop_in(img, chip("just turns", 44, fg=G.T_V, angle=-3), CX, 1440, u, 6.0, 8.1)
    pop_in(img, formula_card("r = m·v / (|q|·B)", 56, label="circle radius"), CX, FORM_Y, u, 8.2)
    wipe(img, ribbon("NO WORK, JUST TURNING", 52), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 12 — ứng dụng
T12_ACC, T12_MOT = 6.6, 10.6
EC, ER = np.array([0.9, 0.0, 0.0]), 1.4


@lru_cache(maxsize=2)
def _d_mesh(R=1.6, h=0.35, n=28):
    """Hộp chữ D (nửa trụ dẹt) của máy gia tốc vòng."""
    ang = np.linspace(-math.pi / 2, math.pi / 2, n)
    ring = np.stack([R * np.cos(ang), R * np.sin(ang)], 1)
    verts = []
    for y in (-h / 2, h / 2):
        verts += [(x, y, z) for x, z in ring]
    verts += [(0.0, -h / 2, 0.0), (0.0, h / 2, 0.0)]
    cb, ct = 2 * n, 2 * n + 1
    tris = []
    for i in range(n - 1):
        a, b, c, d = i, i + 1, n + i, n + i + 1
        tris += [(a, b, c), (b, d, c), (cb, b, a), (ct, n + i, n + i + 1)]
    tris += [(0, n - 1, n), (n - 1, 2 * n - 1, n)]          # mặt phẳng ở khe
    return _from_faces(verts, tris)


def _wind_path(i, t):
    """Hạt gió Mặt Trời: bay thẳng từ trái tới vùng từ trường rồi bị lái theo đường sức về cực."""
    lat0 = 1.08 + 0.05 * (i % 3)
    pole = 1 if i % 2 == 0 else -1
    P = G.dipole_line(EC, ER, lat0, n=80, side=-1.0, plane_ang=0.25 * ((i % 5) - 2) * 0.3)
    mid = len(P) // 2
    seg_line = P[mid:] if pole > 0 else P[:mid + 1][::-1]
    start = seg_line[0] + np.array([-6.0, 0.25 * ((i % 4) - 1.5), 0.0])
    pts = np.vstack([np.linspace(start, seg_line[0], 25), seg_line])
    s = min(1.0, max(0.0, t))
    k = s * (len(pts) - 1)
    j = int(k)
    if j >= len(pts) - 1:
        return pts[-1], pts
    return pts[j] + (pts[j + 1] - pts[j]) * (k - j), pts[:j + 1]


def khung12(img, add, u, D):
    if u < T12_ACC:
        cam = cam_path(u, [(0.0, look_at((-0.4, 1.4, 15.0), (0.0, 0.0, 0), 38, sy=40)),
                           (T12_ACC, look_at((1.4, 1.2, 13.6), (0.5, 0.0, 0), 38, sy=40))])
        m, s3 = G.scene(cam, 6, 40)
        G.earth(img, s3, add, cam, c=EC, R=ER, spin=u * 0.05, aurora=seg(u, 3.6, 4.6), t=u)
        for lat in (0.9, 1.0, 1.12):
            for side in (1, -1):
                s3.strip(G.dipole_line(EC, ER, lat, side=side), G.C_B, px=2.0, a=0.35 * seg(u, 0.3, 0.9))
        for i in range(14):
            t = (u - 0.3 - 0.22 * i) / 3.6
            if t <= 0:
                continue
            p, done = _wind_path(i, t)
            G.trail(s3, done[-14:], np.array([1.3, 0.9, 0.4]), a=0.6, px=2.5)
            s3.sphere(p, 0.06, (1.4, 1.0, 0.45), 1.0)
            s3.glow(add, p, 0.3, np.array([1.3, 0.9, 0.4]) * 0.4)
        G.flush(img, m, s3)
        G.chip_at(img, cam, EC + (0, -ER - 0.8, 0), "aurora", u, 4.6, T12_ACC - 0.1, dy=0, fg=(20, 140, 70), size=44)
        line(img, "solar wind", 230, 760, u, 0.6, T12_ACC - 0.3, style="label", color=(255, 214, 140))
        wipe(img, ribbon("LORENTZ", 58), CX, TOP, u, 0.3, T12_ACC - 0.1)
    elif u < T12_MOT:
        cam = cam_path(u, [(T12_ACC, look_at((0.0, 7.0, 9.0), (0.0, 0.0, 0), 38, sy=40)),
                           (T12_MOT, look_at((2.0, 6.4, 9.2), (0.0, 0.0, 0), 38, sy=40))])
        m, s3 = G.scene(cam, 6, 40)
        dm = _d_mesh()
        m.draw(dm, xform=T((0.18, 0, 0)), color=(0.75, 0.78, 0.85), metal=0.7, alpha=0.55)
        m.draw(dm, xform=T((-0.18, 0, 0)) @ Ry(math.pi), color=(0.75, 0.78, 0.85), metal=0.7, alpha=0.55)
        t = max(0.0, u - T12_ACC - 0.3)
        ang = t * 4.0
        rr = 0.25 + 0.12 * ang / math.pi                          # bán kính tăng sau mỗi lần qua khe
        angs = np.linspace(0, ang, 160)
        P = np.stack([(0.25 + 0.12 * angs / math.pi) * np.sin(angs), np.zeros_like(angs),
                      (0.25 + 0.12 * angs / math.pi) * np.cos(angs)], 1)
        G.trail(s3, P, G.C_POS, a=0.85, px=3.5)
        p = np.array([rr * math.sin(ang), 0.0, rr * math.cos(ang)])
        G.particle(m, s3, add, p, "+", r=0.09)
        G.flush(img, m, s3)
        pop_in(img, chip("particle accelerator", 44, fg=G.T_POS), CX, LOW, u, T12_ACC + 0.4)
        wipe(img, ribbon("LORENTZ", 58), CX, TOP, u, T12_ACC + 0.2, T12_MOT - 0.1)
    else:
        cam = cam_path(u, [(T12_MOT, look_at((0.6, 1.4, 18.0), (0.0, -0.2, 0), 38, sy=0)),
                           (D, look_at((-0.6, 1.6, 17.4), (0.0, -0.2, 0), 38, sy=0))])
        m, s3 = G.scene(cam, 4, 40)
        speaker(m, s3, add, np.array([-0.6, 2.2, 0.0]), u * 0.5, 1.0)
        motor(m, s3, add, np.array([0.4, -2.5, 0.0]), u, 1.0)
        G.flush(img, m, s3)
        pop_in(img, chip("speaker · motor", 44, fg=G.T_I), CX, LOW, u, T12_MOT + 0.4)
        wipe(img, ribbon("MAGNETIC FORCE", 56), CX, TOP, u, T12_MOT + 0.2)
        line(img, "force on wire", CX, LOW + 80, u, T12_MOT + 0.8, None, style="h2", color=(255, 214, 120))
    return 0.0, 0.0


# =====================================================================  KHUNG 13 — dùng cái nào? + ghi chú tay phải
T13_HANDS = 8.4
ROWS = [("acts on", "wire", "charge", 1.8), ("given", "I, L", "q, v", 3.4),
        ("rule", "left hand", "left hand, reverse if q<0", 5.6)]


def khung13(img, add, u, D):
    out = T13_HANDS - 0.2
    if u < T13_HANDS + 0.4:
        k = seg(u, 0.5, 0.9) * (1 - seg(u, out, out + 0.4))
        slide(img, frame_box("MAGNETIC", "FORCE", 50, 50), 285, 660, u, 0.6, out, frm=-1)
        slide(img, frame_box("LORENTZ", "FORCE", 50, 50), 795, 660, u, 0.9, out, frm=1)
        for i, (lab, a, b, t0) in enumerate(ROWS):
            y = 920 + 230 * i
            line(img, lab.upper(), CX, y - 92, u, t0, out, style="label", color=MUTED)
            slide(img, chip(a, 44, fg=G.T_I if i == 1 else (60, 60, 70)), 285, y, u, t0, out, frm=-1)
            slide(img, chip(b, 36 if len(b) > 12 else 44, fg=G.T_POS if i == 1 else (60, 60, 70)), 760, y, u,
                  t0 + 0.3, out, frm=1)
        wipe(img, ribbon("WHEN TO USE WHICH", 54), CX, TOP, u, 0.2, out)
        if u < T13_HANDS:
            return 0.0, 0.0
    cam = cam_path(u, [(T13_HANDS, look_at((0.0, 4.2, 15.5), (0, 0.2, 0), 38, sy=0)),
                       (D, look_at((0.8, 4.6, 15.0), (0, 0.2, 0), 38, sy=0))])
    m, s3 = G.scene(cam, 6, 40)
    kh = seg(u, T13_HANDS + 0.2, T13_HANDS + 0.8)
    # trái màn hình: tay phải kiểu sách nước ngoài (ngón cái = I, 4 ngón = B, lòng tay đẩy = F)
    hr = G.hand(m, s3, add, "R", "left_rule", T((-2.2, -0.5, 1.6)) @ G.R_K13R @ S(1.0), a=kh)
    # phải màn hình: tay trái SGK (B vào lòng bàn tay, 4 ngón = I, ngón cái = F)
    hl = G.hand(m, s3, add, "L", "left_rule", T((0.7, -0.6, 0.0)) @ G.R_K10 @ S(1.0), a=kh)
    F = np.cross(G.X3, -G.Z3)                                  # cùng cấu hình I = +x, B = −z -> F = +y
    kf = out_back(seg(u, 10.8, 11.3))
    for base in (hr["palm"] + F * 0.25, hl["thumb_tip"] + F * 0.1):
        G.arrow(m, base, base + F * 1.4 * kf, G.C_F, r=0.08, head=0.32, a=min(1.0, kf * 2))
    for p0 in (np.array([-2.6, -1.5, 1.6]), np.array([0.6, -1.5, 0.0])):
        G.arrow(m, p0, p0 + G.X3 * 1.3, G.C_I, r=0.05, head=0.24, a=seg(u, 9.4, 9.8))
    G.flush(img, m, s3)
    G.field_mark(img, CX - 150, 1440, into=True, a=seg(u, 9.4, 9.8))
    line(img, "B into screen", CX + 40, 1440, u, 9.4, None, style="label", color=G.T_B)
    line(img, "other books: right hand", 270, 1320, u, T13_HANDS + 0.4, None, style="label", color=(140, 200, 255))
    line(img, "our textbook: left hand", 810, 1320, u, T13_HANDS + 0.7, None, style="label", color=(255, 180, 110))
    slam(img, extrude("=", 120), CX, 980, u, 11.6)
    pop_in(img, chip("same result", 46, fg=G.T_F), CX, FORM_Y, u, 12.2)
    wipe(img, ribbon("RIGHT HAND ABROAD?", 54), CX, TOP, u, T13_HANDS + 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 14 — câu hỏi cuối
T14_FREEZE = 5.6


def khung14(img, add, u, D):
    cam = Cam3((0, 0.0, 0), yaw=0.0, pitch=0.0, dist=15.0, fov=38)
    m, s3 = G.scene(cam, 6, 40)
    G.field_grid(img, u, 0.3, into=True, box=(60, 640, 1020, 1400), step=120, a=0.75)
    x = -4.0 + 4.0 * out_cubic(seg(u, 1.6, T14_FREEZE))
    p = np.array([x, 0.0, 0.0])
    G.trail(s3, np.stack([np.linspace(-4.6, x, 20), np.zeros(20), np.zeros(20)], 1), G.C_ELE, a=0.6 * seg(u, 1.6, 2.0))
    G.particle(m, s3, add, p, "-", a=seg(u, 0.6, 1.0))
    G.arrow(m, p + G.X3 * 0.25, p + G.X3 * 1.3, G.C_V, r=0.05, head=0.26, a=seg(u, 1.8, 2.2))
    if u > 6.0:                                             # hai khả năng, nhấp nháy, KHÔNG có đáp án
        blink = 0.35 + 0.3 * (0.5 + 0.5 * math.sin((u - 6.0) * 7))
        for d in (G.Y3, -G.Y3):
            G.arrow(m, p + d * 0.3, p + d * 1.5, (0.85, 0.85, 0.9), r=0.05, head=0.28, a=blink * seg(u, 6.0, 6.3))
    G.flush(img, m, s3)
    G.chip_at(img, cam, p + (-1.3, -0.5, 0), "electron", u, 1.0, dy=40, fg=G.T_ELE, size=40)
    if u > 6.0:
        q = cam.p(p)
        line(img, "?", q[0] + 120, q[1] - 170, u, 6.0, None, style="display", color=(255, 230, 140))
        line(img, "?", q[0] + 120, q[1] + 170, u, 6.1, None, style="display", color=(255, 230, 140))
    line(img, "B into screen", CX, 1470, u, 2.4, None, style="label", color=(140, 180, 255))
    slam(img, extrude("UP or DOWN?", 92), CX, FORM_Y - 30, u, 6.2)
    pop_in(img, chip("comment your answer", 44, fg=G.T_F), CX, LOW - 90, u, 8.0)
    wipe(img, ribbon("YOUR TURN", 58), CX, TOP, u, 0.2)
    return 0.0, 0.0
