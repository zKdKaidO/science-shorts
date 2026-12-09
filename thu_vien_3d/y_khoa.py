"""Các "thế giới" 3D của video xạ trị: phòng xạ trị (máy gia tốc quay quanh bàn), người bệnh, mặt nạ,
máy CT, lát cắt CT, nguyên tử bị ion hoá, chuỗi xoắn DNA, tế bào, tấm chắn α/β/γ, khối mô bị chiếu, đầu
người với gần 200 tia hội tụ.

Mọi thứ là hàm thuần của thời gian; hình học tính sẵn một lần (numpy). GPU vẽ mặt khối/cầu/vệt sáng.
Trục: x dọc thân người bệnh (đầu ở phía x âm), y hướng lên, z về phía người xem.
"""

import math
from functools import lru_cache

import numpy as np

from core.engine import clamp, ease_io, seg
from core.khong_gian import annulus, box, cylinder, ring_pts

# ---------------------------------------------------------------- màu 3D (0..1, >1 = phát sáng qua bloom)
C_FLOOR = (0.075, 0.085, 0.11)
C_MACHINE = (0.80, 0.82, 0.85)
C_MACHINE_D = (0.42, 0.46, 0.52)
C_ACCENT = (0.18, 0.62, 0.70)
C_COUCH = (0.20, 0.22, 0.27)
C_GOWN = (0.34, 0.52, 0.66)
C_SKIN = (0.86, 0.64, 0.52)
C_MASK = (0.75, 1.05, 1.25)
C_BEAM = np.array([1.10, 0.95, 0.55])
C_HEALTHY = (0.30, 0.66, 0.86)
C_CANCER = (0.88, 0.24, 0.34)
C_HIT = (1.35, 0.55, 0.12)
C_DNA_A = (0.36, 0.70, 1.00)
C_DNA_B = (0.95, 0.55, 0.85)
C_RUNG = (0.65, 0.70, 0.80)

ISO = np.array([-0.85, 1.28, 0.0])      # tâm quay của máy = vị trí khối u (ngực)
HEAD_C = np.array([-1.72, 1.27, 0.0])


# =====================================================================  hình học phụ
def obox(c, R, size):
    """Khối hộp xoay: R = ma trận 3×3 (cột = trục riêng)."""
    Q = box((0.0, 0.0, 0.0), size)
    return Q @ np.asarray(R).T + np.asarray(c, float)


def rot_x(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], float)


def rot_y(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], float)


def floor(s3, a=1.0, span=10, step=1.0, y=0.0, col=C_FLOOR):
    Q = []
    cols = []
    for i in range(-span, span):
        for j in range(-span, span):
            x0, z0 = i * step, j * step
            Q.append([[x0, y, z0], [x0, y, z0 + step], [x0 + step, y, z0 + step], [x0 + step, y, z0]])
            k = 1.0 if (i + j) % 2 else 0.86
            cols.append(k)
    Q = np.array(Q)
    for k in (1.0, 0.86):
        idx = [n for n, c in enumerate(cols) if c == k]
        s3.quads(Q[idx], tuple(np.array(col) * k), a)


# =====================================================================  phòng xạ trị
def gantry_dir(theta):
    """Hướng từ tâm quay tới đầu phát tia (theta = 0: ngay phía trên)."""
    return np.array([0.0, math.cos(theta), math.sin(theta)])


def linac(s3, add, theta, beam=0.0, a=1.0):
    """Máy xạ trị (gia tốc) — chân đế cố định, cánh tay quay quanh trục x qua ISO."""
    R = rot_x(theta)
    d = gantry_dir(theta)
    stand_x = ISO[0] - 2.25
    s3.quads(box((stand_x - 0.15, 1.45, 0.0), (0.9, 2.9, 1.9)), C_MACHINE, a, metal=0.4)
    s3.quads(box((stand_x + 0.32, 1.45, 0.0), (0.06, 2.2, 1.5)), C_MACHINE_D, a)
    s3.quads(cylinder((stand_x + 0.36, ISO[1], 0.0), (1, 0, 0), 0.62, 0.0, 0.06, 32), C_ACCENT, a, glow=0.25)
    arm_c = np.array([ISO[0] - 1.05, 0, 0]) + np.array([0, ISO[1], 0]) + d * 1.55
    s3.quads(obox(arm_c, R, (2.3, 0.5, 1.0)), C_MACHINE, a, metal=0.5)
    head_c = ISO + d * 1.45
    s3.quads(obox(head_c, R, (0.95, 0.62, 1.0)), C_MACHINE, a, metal=0.5)
    s3.quads(cylinder(ISO + d * 1.05, d, 0.26, 0.0, 0.12, 20), C_MACHINE_D, a)          # ống chuẩn trực
    s3.quads(obox(ISO - d * 1.35, R, (0.9, 0.08, 0.95)), C_MACHINE_D, a, metal=0.3)      # tấm thu ảnh đối diện
    s3.quads(obox(np.array([ISO[0] - 1.05, ISO[1], 0]) - d * 1.35, R, (2.3, 0.2, 0.5)), C_MACHINE_D, a)
    lasers(s3, a)
    if beam > 0:
        src = ISO + d * 1.0
        s3.beam(add, src, ISO - d * 1.3, 0.34, C_BEAM * 0.35 * beam * a)
        s3.beam(add, src, ISO - d * 0.2, 0.10, C_BEAM * 0.55 * beam * a)
        s3.glow(add, src, 0.5, C_BEAM * 0.6 * beam * a)
        s3.glow(add, ISO, 0.9, np.array([1.2, 0.6, 0.3]) * 0.45 * beam * a)


def lasers(s3, a=1.0):
    """Tia laser định vị màu xanh lá chiếu từ tường, cắt nhau đúng tâm quay (như phòng xạ trị thật)."""
    g = (0.35, 1.35, 0.45)
    s3.line(ISO + [0, 0, 4.5], ISO + [0, 0, -4.5], g, px=1.6, a=0.35 * a)
    s3.line(ISO + [-0.3, 3.5, 0], ISO + [-0.3, -1.2, 0], g, px=1.6, a=0.30 * a)
    s3.line(ISO + [-3.5, 0.0, 0.0] + [0, 0.002, 0.5], ISO + [3.5, 0.0, 0.5], g, px=1.4, a=0.25 * a)


def couch(s3, a=1.0, slide=0.0):
    s3.quads(box((0.15 + slide, 0.98, 0.0), (4.4, 0.14, 0.95)), C_COUCH, a, metal=0.2)
    s3.quads(box((0.9, 0.48, 0.0), (0.9, 0.96, 0.6)), C_MACHINE_D, a)
    s3.quads(box((0.9, 0.04, 0.0), (1.6, 0.08, 1.1)), C_MACHINE_D, a)


def _flatten(Q, cy, k):
    Q = np.array(Q, float)
    Q[..., 1] = cy + (Q[..., 1] - cy) * k
    return Q


# ---------------------------------------------------------------- NGƯỜI BỆNH 3D (dựng bằng "loft")
# Mỗi bộ phận = chuỗi mặt cắt elip dọc theo trục x (vai, ngực, eo, hông...), nối bằng các mặt tứ giác
# rồi làm mịn -> ra hình người có đường cong thật thay vì "người que": đầu hình quả trứng có mũi + tai,
# cổ, vai xuôi, ngực, eo, hai cánh tay dọc thân, bàn tay, chăn phủ chân có gồ bàn chân.
C_SKIN_D = (0.74, 0.52, 0.42)        # da vùng tối (tai, bàn tay)
C_HAIR = (0.16, 0.12, 0.10)
C_BLANKET = (0.80, 0.83, 0.88)
C_PILLOW = (0.90, 0.91, 0.93)
TOP = 1.05                           # mặt trên của bàn


def loft(stations, n=22, fine=4, p=1.0):
    """stations: [(x, cy, rz, ry), ...] mặt cắt elip; trả về mảng tứ giác (mặt ngoài).
    fine: số mặt cắt nội suy giữa 2 trạm (mịn hơn). p < 1: mặt cắt vuông vức hơn (siêu elip)."""
    S = np.asarray(stations, float)
    t = np.arange(len(S))
    tf = np.linspace(0, len(S) - 1, (len(S) - 1) * fine + 1)
    S = np.stack([np.interp(tf, t, S[:, i]) for i in range(4)], 1)
    a = np.linspace(0, 2 * math.pi, n + 1)
    ca, sa = np.cos(a), np.sin(a)
    cs = np.sign(ca) * np.abs(ca) ** p
    ss = np.sign(sa) * np.abs(sa) ** p
    R = []
    for x, cy, rz, ry in S:
        R.append(np.stack([np.full_like(a, x), cy - ry * cs, rz * ss], 1))
    R = np.array(R)
    Q = []
    for j in range(len(R) - 1):
        lo, hi = R[j], R[j + 1]
        for i in range(n):
            Q.append([lo[i], hi[i], hi[i + 1], lo[i + 1]])
    return np.array(Q)


@lru_cache(maxsize=1)
def _body():
    """Hình học người bệnh tính MỘT lần (cache) -> mỗi khung hình chỉ chiếu + vẽ, CPU nhẹ."""
    hx, hy = HEAD_C[0], HEAD_C[1]
    parts = []                                      # (tứ giác, màu, là_áo/chăn?)
    parts.append((box((hx + 0.02, TOP + 0.03, 0.0), (0.42, 0.06, 0.48)), C_PILLOW, False))      # gối
    # đầu: quả trứng (dài theo x), hơi dẹt hai bên
    head = loft([(hx - 0.20, hy, 0.02, 0.02), (hx - 0.17, hy, 0.105, 0.12), (hx - 0.09, hy, 0.145, 0.165),
                 (hx + 0.02, hy, 0.150, 0.170), (hx + 0.12, hy - 0.01, 0.135, 0.150),
                 (hx + 0.19, hy - 0.03, 0.095, 0.105), (hx + 0.215, hy - 0.04, 0.03, 0.03)], n=28, fine=4)
    parts.append((head, C_SKIN, False))
    hair = loft([(hx - 0.212, hy, 0.03, 0.03), (hx - 0.18, hy, 0.115, 0.13), (hx - 0.09, hy, 0.155, 0.175),
                 (hx + 0.02, hy, 0.160, 0.178), (hx + 0.08, hy - 0.01, 0.15, 0.165)], n=28, fine=3)
    cen = hair.mean(1)
    keep = (cen[:, 1] < hy + 0.02) | (cen[:, 0] < hx - 0.13)       # tóc: sau gáy + đỉnh đầu, chừa mặt
    parts.append((hair[keep], C_HAIR, False))
    # cổ
    parts.append((loft([(hx + 0.13, TOP + 0.09, 0.07, 0.07), (hx + 0.27, TOP + 0.10, 0.075, 0.075)], n=14, fine=1),
                  C_SKIN, False))
    # thân (áo bệnh nhân): vai -> ngực -> eo -> hông, lưng phẳng tựa xuống bàn
    sx = hx + 0.25
    torso = [(sx, 0.20, 0.07), (sx + 0.05, 0.27, 0.11), (sx + 0.14, 0.285, 0.135), (sx + 0.35, 0.265, 0.145),
             (sx + 0.60, 0.225, 0.125), (sx + 0.82, 0.235, 0.120), (sx + 1.02, 0.250, 0.125),
             (sx + 1.18, 0.235, 0.115)]
    parts.append((loft([(x, TOP + ry, rz, ry) for x, rz, ry in torso], n=22, fine=3, p=0.8), C_GOWN, True))
    # tay: vai -> khuỷu -> cổ tay -> bàn tay, đặt dọc hai bên thân
    for zs in (-1, 1):
        arm = [(sx + 0.10, 0.060, 0.062), (sx + 0.38, 0.050, 0.050), (sx + 0.45, 0.044, 0.044),
               (sx + 0.72, 0.034, 0.036), (sx + 0.78, 0.040, 0.026), (sx + 0.92, 0.036, 0.022),
               (sx + 0.96, 0.010, 0.010)]
        Q = loft([(x, TOP + ry, rz, ry) for x, rz, ry in arm], n=12, fine=2)
        Q[..., 2] += zs * 0.335
        parts.append((Q[: len(Q) * 3 // 5], C_GOWN, True))                 # tay áo
        parts.append((Q[len(Q) * 3 // 5:], C_SKIN, True))                  # cẳng tay + bàn tay
    # chăn phủ hai chân, gồ lên ở đầu gối và bàn chân
    bx = sx + 1.05
    blanket = [(bx, 0.33, 0.10), (bx + 0.11, 0.34, 0.13), (bx + 0.50, 0.31, 0.12), (bx + 0.84, 0.29, 0.135),
               (bx + 1.18, 0.27, 0.11), (bx + 1.51, 0.25, 0.10), (bx + 1.68, 0.24, 0.17), (bx + 1.79, 0.22, 0.17),
               (bx + 1.86, 0.12, 0.08)]
    parts.append((loft([(x, TOP + ry * 0.92, rz, ry) for x, rz, ry in blanket], n=20, fine=3, p=0.75),
                  C_BLANKET, True))
    return parts


def patient(s3, a=1.0, slide=0.0, mask=0.0, glass=0.0):
    """Người bệnh nằm ngửa trên bàn, đầu về phía x âm, mặt hướng lên trần.
    glass > 0: áo + chăn mờ đi (nhìn xuyên vào trong, dùng khi chụp CT)."""
    o = np.array([slide, 0.0, 0.0])
    ab = a * (1 - 0.8 * glass)
    for Q, col, cloth in _body():
        s3.quads(Q + o if slide else Q, col, ab if cloth else a)
    hx, hy = HEAD_C[0], HEAD_C[1]
    s3.sphere(np.array([hx + 0.03, hy + 0.165, 0.0]) + o, 0.026, C_SKIN, a, bias=-0.03)          # mũi
    for z in (-0.150, 0.150):
        s3.sphere(np.array([hx + 0.01, hy - 0.01, z]) + o, 0.035, C_SKIN_D, a, bias=0.01)       # tai
    if mask > 0:
        mask_mesh(s3, HEAD_C + o, mask * a)


def mask_mesh(s3, c, a):
    """Mặt nạ nhiệt dẻo ôm nửa trên của đầu (mặt hướng lên trần): lưới đường sáng + tấm đế."""
    r = np.array([0.235, 0.20, 0.185])
    k = clamp(a)
    for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):        # kinh tuyến
        phi = np.linspace(0.0, 1.35, 14)
        P = np.stack([np.sin(phi) * np.cos(th), np.cos(phi), np.sin(phi) * np.sin(th)], 1)
        s3.strip(c + r * P, C_MASK, px=2.0, a=0.8 * k)
    for phi in np.linspace(0.3, 1.35, 5):                               # vĩ tuyến
        th = np.linspace(0, 2 * math.pi, 40)
        P = np.stack([math.sin(phi) * np.cos(th), np.full_like(th, math.cos(phi)), math.sin(phi) * np.sin(th)], 1)
        s3.strip(c + r * P, C_MASK, px=2.0, a=0.8 * k)
    s3.quads(box(c + np.array([0.0, -0.06, 0.0]), (0.75, 0.04, 0.85)), (0.30, 0.55, 0.62), 0.6 * k)


# =====================================================================  máy CT + lát cắt
def ct_scanner(s3, add, x, a=1.0, glow=0.0):
    c = np.array([x, 1.3, 0.0])
    ax = (1, 0, 0)
    s3.quads(cylinder(c, ax, 1.25, -0.28, 0.28, 40, caps=False), C_MACHINE, a, metal=0.4)
    s3.quads(cylinder(c, ax, 0.72, -0.28, 0.28, 40, caps=False, inward=True), C_MACHINE_D, a)
    s3.quads(annulus(c, ax, 0.72, 1.25, 0.28, 40, 0, 2 * math.pi, up=True), C_MACHINE, a, metal=0.3)
    s3.quads(annulus(c, ax, 0.72, 1.25, -0.28, 40, 0, 2 * math.pi, up=False), C_MACHINE, a, metal=0.3)
    s3.quads(annulus(c, ax, 0.74, 0.80, 0.285, 40, 0, 2 * math.pi, up=True), C_ACCENT, a, glow=0.6 + glow)
    s3.quads(box((x, 0.32, 0.0), (0.5, 0.64, 1.6)), C_MACHINE_D, a)
    if glow > 0:
        for k in range(16):
            ang = k / 16 * 2 * math.pi
            p = c + np.array([0, math.cos(ang), math.sin(ang)]) * 0.72
            s3.glow(add, p, 0.18, np.array([0.4, 1.0, 1.2]) * 0.25 * glow * a)


def ct_slice(s3, add, x, a=1.0, detail=0.0, contour=0.0, tumor=None, size=1.0):
    """Một lát cắt ngang thân (mặt phẳng x = const): khung, đường viền cơ thể, phổi, cột sống, khối u."""
    c = np.array([x, 1.30, 0.0])
    h = 0.62 * size
    Q = np.array([[c + [0, -h, -h], c + [0, -h, h], c + [0, h, h], c + [0, h, -h]]])
    s3.quads(Q, (0.10, 0.20, 0.26), a * 0.55, two_sided=True)
    edge = np.array([c + [0, -h, -h], c + [0, -h, h], c + [0, h, h], c + [0, h, -h], c + [0, -h, -h]])
    s3.strip(edge, (0.35, 0.85, 1.0), px=2.0, a=a * 0.8)
    if detail <= 0:
        return
    t = np.linspace(0, 2 * math.pi, 64)

    def ell(cy, cz, ry, rz, col, px=2.5, k=1.0, frac=1.0):
        tt = t[: max(2, int(len(t) * frac))]
        P = np.stack([np.full_like(tt, x + 0.004), c[1] + cy + ry * np.sin(tt), cz + rz * np.cos(tt)], 1)
        s3.strip(P, col, px=px, a=a * detail * k)

    S = size
    ell(0.0, 0.0, 0.34 * S, 0.50 * S, (0.80, 0.86, 0.95), 3.0)                 # thân
    ell(0.03 * S, -0.22 * S, 0.20 * S, 0.17 * S, (0.45, 0.65, 0.85), 2.2)      # phổi trái
    ell(0.03 * S, 0.22 * S, 0.20 * S, 0.17 * S, (0.45, 0.65, 0.85), 2.2)       # phổi phải
    ell(-0.25 * S, 0.0, 0.06 * S, 0.06 * S, (0.95, 0.95, 0.85), 2.4)           # cột sống
    if tumor is not None:
        ty, tz, tr = tumor
        s3.sphere((x + 0.01, c[1] + ty * S, tz * S), tr * S, C_CANCER, a * detail)
        s3.glow(add, (x, c[1] + ty * S, tz * S), tr * S * 4, np.array([1.0, 0.3, 0.3]) * 0.25 * a * detail)
        if contour > 0:
            n = 72
            tt = np.linspace(0, 2 * math.pi * contour, max(2, int(n * contour)))
            rr = tr * S * 1.45 * (1 + 0.08 * np.sin(3 * tt) + 0.05 * np.cos(5 * tt))
            P = np.stack([np.full_like(tt, x + 0.02), c[1] + ty * S + rr * np.sin(tt), tz * S + rr * np.cos(tt)], 1)
            s3.strip(P, (1.35, 0.45, 0.40), px=3.5, a=a)
            s3.glow(add, P[-1], 0.08, np.array([1.4, 0.6, 0.5]) * a, min_px=10)


# =====================================================================  nguyên tử bị ion hoá
ORBITS = [(0.0, 0.0), (1.05, 0.5), (-1.0, 1.1)]


def orbit_frame(i):
    tilt, spin = ORBITS[i]
    return rot_y(spin) @ rot_x(tilt)


def electron_pos(i, t, r=3.0):
    ang = t * (1.4 + 0.25 * i) + i * 2.1
    return orbit_frame(i) @ np.array([r * math.cos(ang), 0.0, r * math.sin(ang)])


def atom(s3, add, c, t, a=1.0, lost=None, ion=0.0):
    """Nguyên tử: hạt nhân + 3 quỹ đạo electron. lost = (chỉ số electron bị bật ra, vị trí hiện tại)."""
    from .hat_nhan import nucleus
    c = np.asarray(c, float)
    nucleus(s3, add, "C-12", c, 0.42, a, yaw=0.5 + t * 0.3, pitch=0.3, glow=0.2 + 0.6 * ion)
    if ion > 0:
        s3.glow(add, c, 3.0, np.array([1.2, 0.35, 0.3]) * 0.35 * ion * a)
    ang = np.linspace(0, 2 * math.pi, 80)
    for i in range(3):
        P = np.stack([3.0 * np.cos(ang), np.zeros_like(ang), 3.0 * np.sin(ang)], 1) @ orbit_frame(i).T + c
        s3.strip(P, (0.35, 0.45, 0.70), px=1.6, a=a * (0.35 if lost is None or lost[0] != i else 0.15))
        if lost is not None and lost[0] == i:
            continue
        e = c + electron_pos(i, t)
        s3.sphere(e, 0.16, (0.45, 0.75, 1.3), a)
        s3.glow(add, e, 0.8, np.array([0.4, 0.7, 1.3]) * 0.45 * a)
    if lost is not None:
        e = np.asarray(lost[1], float)
        s3.sphere(e, 0.16, (0.45, 0.75, 1.3), a)
        s3.glow(add, e, 1.0, np.array([0.4, 0.7, 1.3]) * 0.6 * a)


# =====================================================================  chuỗi xoắn kép DNA
def helix(n=36, turns=2.2, r=1.0, length=9.0):
    t = np.linspace(0, 1, n)
    ang = 2 * math.pi * turns * t
    y = (t - 0.5) * length
    A = np.stack([r * np.cos(ang), y, r * np.sin(ang)], 1)
    B = np.stack([r * np.cos(ang + 2.4), y, r * np.sin(ang + 2.4)], 1)
    return A, B


def dna(s3, add, c, spin, a=1.0, cut_a=None, cut_b=None, gap=0.0, split=0.0, heal=0.0, n=40, length=9.0,
        flash=0.0, scale=1.0):
    """DNA thẳng đứng tại c, quay quanh trục y. cut_a/cut_b: chỉ số đoạn bị đứt trên mạch A/B.
    gap: độ hở ở chỗ đứt; split: hai nửa tách xa nhau (đứt cả hai mạch); heal: vá lại (phát sáng xanh)."""
    A, B = helix(n, length / 4.1, 1.0, length)
    R = rot_y(spin)
    c = np.asarray(c, float)
    A, B = (A @ R.T) * scale, (B @ R.T) * scale
    cut = cut_a if cut_a is not None else cut_b
    off = np.zeros((n, 3))
    if split > 0 and cut is not None:
        up = np.arange(n) > cut
        off[up] += np.array([0.2, 1.0, 0.0]) * split * 1.3 * scale
        off[~up] += np.array([-0.12, -1.0, 0.0]) * split * 0.9 * scale
    A, B = A + off + c, B + off + c
    for P, col, cutk in ((A, C_DNA_A, cut_a), (B, C_DNA_B, cut_b)):
        segs = [(0, n)] if cutk is None else [(0, cutk + 1), (cutk + 1, n)]
        for s0, s1 in segs:
            Q = P[s0:s1].copy()
            if cutk is not None and gap > 0:
                mid = (P[cutk] + P[cutk + 1]) / 2
                if s1 == cutk + 1:                       # nửa dưới: kéo dài tới giữa chỗ đứt rồi hở ra
                    Q = np.vstack([Q, P[cutk] + (mid - P[cutk]) * (1 - gap)])
                else:
                    Q = np.vstack([P[cutk + 1] + (mid - P[cutk + 1]) * (1 - gap), Q])
            s3.strip(Q, col, px=7.0, a=a)
        for i in range(0, n, 2):
            s3.sphere(P[i], 0.13 * scale, col, a)
    for i in range(1, n, 2):
        if split > 0 and cut is not None and abs(i - cut) <= 1:
            continue
        m = (A[i] + B[i]) / 2
        s3.line(A[i], m, (0.55, 0.80, 0.55) if i % 4 == 1 else (0.85, 0.75, 0.40), px=4.0, a=a * 0.9)
        s3.line(m, B[i], (0.80, 0.55, 0.50) if i % 4 == 1 else (0.50, 0.62, 0.90), px=4.0, a=a * 0.9)
    if cut is not None:
        if cut_a is not None:
            p = (A[cut_a] + A[cut_a + 1]) / 2
            if gap > 0:
                s3.glow(add, p, 1.6 * scale, np.array([1.3, 0.35, 0.25]) * 0.6 * gap * a)
            if heal > 0:
                s3.glow(add, p, 1.8 * scale, np.array([0.3, 1.2, 0.5]) * 0.7 * heal * a)
        if cut_b is not None and gap > 0:
            p = (B[cut_b] + B[cut_b + 1]) / 2
            s3.glow(add, p, 1.6 * scale, np.array([1.3, 0.35, 0.25]) * 0.6 * gap * a)
    if flash > 0:
        s3.glow(add, c, 6.0 * scale, np.array([1.2, 0.5, 0.3]) * 0.35 * flash * a)
    return A, B


# =====================================================================  tế bào
def cell(s3, add, p, r, cancer=False, a=1.0, hit=0.0, dead=0.0, pulse=0.0):
    """Tế bào: màng trong mờ + nhân. hit: vừa trúng tia (cam); dead: co lại, tối, mờ dần."""
    if a <= 0:
        return
    base = np.array(C_CANCER if cancer else C_HEALTHY)
    col = base * (1 - hit) + np.array(C_HIT) * hit
    col = col * (1 - 0.65 * dead) + np.array([0.18, 0.16, 0.18]) * 0.65 * dead
    rr = r * (1 - 0.45 * dead) * (1 + 0.06 * pulse)
    al = a * (1 - 0.75 * dead)
    s3.sphere(p, rr, tuple(col * 0.85), al * 0.9, glassy=True)
    s3.sphere(np.asarray(p) + np.array([0.0, 0.0, 0.02]), rr * 0.42, tuple(col * 1.15), al, bias=-0.01)
    if hit > 0:
        s3.glow(add, p, r * 2.4, np.array(C_HIT) * 0.25 * hit * a)


# =====================================================================  tấm chắn α / β / γ
def barriers(s3, a=1.0, xs=(-0.2, 1.6, 3.4)):
    s3.quads(box((xs[0], 0.0, 0.0), (0.04, 3.6, 2.2)), (0.92, 0.90, 0.84), a)                 # giấy
    s3.quads(box((xs[1], 0.0, 0.0), (0.16, 3.6, 2.2)), (0.62, 0.66, 0.72), a, metal=0.9)      # nhôm
    s3.quads(box((xs[2], 0.0, 0.0), (0.75, 3.6, 2.2)), (0.26, 0.28, 0.32), a, metal=0.35)     # chì


def zigzag_pts(p0, p1, amp, waves, t0=0.0):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    n = max(8, int(waves * 10))
    s = np.linspace(0, 1, n)
    P = p0 + (p1 - p0) * s[:, None]
    P[:, 1] += amp * np.sin(2 * math.pi * waves * s + t0)
    return P


# =====================================================================  khối mô bị chiếu (khung 8)
@lru_cache(maxsize=1)
def tissue_cells():
    rng = np.random.default_rng(8)
    P = []
    for ix in range(-6, 7):
        for iy in range(-6, 7):
            x, y = ix * 0.55 + rng.uniform(-0.08, 0.08), iy * 0.55 + rng.uniform(-0.08, 0.08)
            if x * x + y * y < 3.45 ** 2:
                P.append((x, y, rng.uniform(-0.25, 0.25)))
    P = np.array(P)
    tumor = np.hypot(P[:, 0], P[:, 1] + 0.3) < 0.95
    return P, tumor


# =====================================================================  đầu người + nhiều tia (khung 9)
TUMOR9 = np.array([0.55, 0.35, 0.25])


@lru_cache(maxsize=1)
def beam_sources(n=192, R=7.5):
    """n nguồn rải đều trên nửa cầu (xoắn Fibonacci) quanh khối u — giống mũ nguồn của Gamma Knife."""
    k = np.arange(n) + 0.5
    phi = np.arccos(1 - k / n * 1.15)               # chỉ nửa trên (và hơi quá xích đạo)
    th = math.pi * (1 + 5 ** 0.5) * k
    D = np.stack([np.cos(th) * np.sin(phi), np.cos(phi), np.sin(th) * np.sin(phi)], 1)
    order = np.argsort((np.arange(n) * 0.6180339887) % 1.0)   # thứ tự bật rải đều mọi hướng
    return TUMOR9 + D[order] * R, D[order]


def head(s3, add, a=1.0, tumor_glow=0.0):
    s3.sphere((0, 0, 0), 2.55, (0.55, 0.62, 0.78), a * 0.55, glassy=True)
    s3.sphere((0, 0.25, 0), 2.05, (0.85, 0.55, 0.62), a * 0.30, glassy=True)                # não
    s3.sphere((0, -2.75, -0.5), 0.85, (0.55, 0.62, 0.78), a * 0.22, glassy=True)           # cổ
    s3.sphere(TUMOR9, 0.32, C_CANCER, a)
    s3.glow(add, TUMOR9, 1.2 + 2.5 * tumor_glow, np.array([1.3, 0.45, 0.3]) * (0.25 + 0.9 * tumor_glow) * a)


def beams_into(s3, add, n_on, a=1.0, each=0.05, fade_last=1.0):
    """Vẽ n_on tia đầu tiên (mỗi tia yếu); tia cuối cùng mờ dần theo fade_last để số tia tăng mượt."""
    S, D = beam_sources()
    n_full = int(n_on)
    for i in range(min(len(S), n_full + 1)):
        k = 1.0 if i < n_full else (n_on - n_full) * fade_last
        if k <= 0:
            continue
        p0 = S[i]
        p1 = TUMOR9 - D[i] * 3.2                        # tia đi xuyên qua khối u rồi ra phía sau (yếu dần)
        s3.beam(add, p0, TUMOR9, 0.09, C_BEAM * each * k * a)
        s3.beam(add, TUMOR9, p1, 0.09, C_BEAM * each * 0.45 * k * a)


def dna_point(spin, i=20, n=40, length=9.0, scale=1.0):
    """Vị trí (chưa cộng tâm) của nút thứ i trên mạch A — để đặt một nguyên tử đúng lên DNA."""
    A, _ = helix(n, length / 4.1, 1.0, length)
    return (A[i] @ rot_y(spin).T) * scale


@lru_cache(maxsize=1)
def cancer_tree(seed=4):
    """Cây phân chia: 2 -> 4 -> 8 -> 16 tế bào ung thư (vị trí từng thế hệ, con = cặp liền kề)."""
    rng = np.random.default_rng(seed)
    P = []
    while len(P) < 16:
        q = rng.normal(0, 1, 3) * np.array([1.0, 0.9, 0.7])
        q = q / np.linalg.norm(q) * rng.uniform(0.4, 1.0) ** 0.5 * 1.75
        if all(np.linalg.norm(q - r) > 0.78 for r in P):
            P.append(q)
    P = np.array(P)
    # ghép cặp gần nhau để phân chia trông tự nhiên
    order = [int(np.argmin(P[:, 0]))]
    left = set(range(16)) - set(order)
    while left:
        last = P[order[-1]]
        j = min(left, key=lambda k: np.linalg.norm(P[k] - last))
        order.append(j)
        left.remove(j)
    P16 = P[order]
    P8 = (P16[0::2] + P16[1::2]) / 2
    P4 = (P8[0::2] + P8[1::2]) / 2
    P2 = (P4[0::2] + P4[1::2]) / 2
    return P2, P4, P8, P16


def cancer_cells(u, times, center):
    """Vị trí 16 tế bào ở giây u (tế bào chưa tách thì trùng vị trí với tế bào mẹ)."""
    levels = cancer_tree()
    pos = np.repeat(levels[0], 8, axis=0)
    for g, ts in enumerate(times):
        e = ease_io(seg(u, ts, ts + 0.7))
        tgt = np.repeat(levels[g + 1], 16 // len(levels[g + 1]), axis=0)
        pos = pos + (tgt - pos) * e
    return pos + np.asarray(center, float)
