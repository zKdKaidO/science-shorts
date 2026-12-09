"""Khung 7–11: lắc xe · đếm phân tử khí · năng lượng mỗi lít · octan / làm mát / cháy kiệt · cảm giác thật.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import RECT, add_glow, line as draw_line
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, extrude, formula_card, pop_in, ribbon, slam, wipe, zigzag
from core.typography import count
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


# =====================================================================  KHUNG 7 — lắc xe
WATER_A = 0.54


def khung7(img, add, u, D):
    th = 0.40 * in_out_cubic(seg(u, 0.6, 2.6)) * (1 - in_out_cubic(seg(u, 7.8, 9.2)))
    wa = WATER_A * (1 - G.smooth(seg(u, 10.2, 12.2)))
    cam = cam_path(u, [(0.0, look_at((0.6, 1.0, 9.6), (-0.1, -0.2, 0), 38)),
                       (D, look_at((-0.6, 0.8, 9.4), (-0.2, -0.4, 0), 38))])
    m, s3 = G.scene(cam, 4, 40)
    X = Rz(th)
    G.draw_tank(m, s3, X, u, water_A=wa, fuel_A=2.6, theta=th)
    # van xả đáy + khay
    drain = G.apply(X, (-G.TANK_HW + 0.25, -G.TANK_HH - 0.12, 0))
    if u > 9.6:
        ka = seg(u, 9.6, 10.0)
        m.draw(cylinder_mesh(0.08, 0.22, 16), xform=T(drain), color=(0.7, 0.72, 0.78), metal=0.8, alpha=ka)
        m.draw(box_mesh((1.2, 0.12, 0.8), 0.04), xform=T((-1.25, -1.75, 0)), color=(0.25, 0.26, 0.3),
               metal=0.5, alpha=ka)
        for i in range(14):
            t0 = 10.2 + 0.14 * i
            k = seg(u, t0, t0 + 0.5)
            if 0 < k < 1:
                p = drain + np.array([0.02 * math.sin(i), -0.1 - 0.55 * k * k * 1.6, 0])
                brown = i % 4 == 3
                s3.sphere(p, 0.06, (0.5, 0.3, 0.15) if brown else (0.3, 0.6, 1.2), a=1.0)
        lvl_tray = 0.06 * G.smooth(seg(u, 10.4, 12.4))
        if lvl_tray > 0.005:
            m.draw(box_mesh((1.05, lvl_tray, 0.65), 0.0), xform=T((-1.25, -1.69 + lvl_tray / 2, 0)),
                   color=tuple(G.C_WATER * 0.8), glow=0.25, alpha=0.9)
    # đèn báo ở miệng ống: xanh lá khi nằm trong xăng, xanh dương khi ngập nước
    mouth = G.apply(X, (G.PICK_X, G.PICK_Y, 0))
    wet = G.mouth_in_water(th, wa)
    col = np.array([0.3, 0.6, 1.3]) if wet else np.array([0.4, 1.3, 0.5])
    s3.glow(add, mouth, 0.8 + 0.15 * math.sin(u * 8), col * 0.55)
    G.flush(img, m, s3)
    if 2.8 < u < 7.9:
        pop_in(img, chip("tilt → water slides away", 42, fg=G.T_WATER), CX, TOP + 110, u, 2.8, 7.7)
        G.chip_at(img, cam, mouth, "temporary", u, 3.6, 7.7, dx=200, dy=-80, fg=(200, 90, 10))
    if 5.0 < u < 7.9:                                  # mũi tên trọng lực
        k = out_cubic(seg(u, 5.1, 5.7))
        x, y0 = 930, 700
        draw_line(img, (x, y0), (x, y0 + 260 * k), (1.0, 0.85, 0.4), 7)
        draw_line(img, (x, y0 + 260 * k), (x - 20, y0 + 260 * k - 26), (1.0, 0.85, 0.4), 7, k)
        draw_line(img, (x, y0 + 260 * k), (x + 20, y0 + 260 * k - 26), (1.0, 0.85, 0.4), 7, k)
        pop_in(img, chip("g", 44, fg=(170, 110, 0)), x, y0 - 50, u, 5.3, 7.7)
        pop_in(img, chip("heavier → lowest point", 38, fg=G.T_WATER), 560, 1420, u, 5.6, 7.7)
    if 8.6 < u < 10.1:
        pop_in(img, chip("upright → water returns", 42, fg=G.T_WATER), CX, TOP + 110, u, 8.7, 9.9)
    wipe(img, ribbon("DRAIN & CLEAN THE TANK", 52), CX, TOP, u, 10.1)
    return None


# =====================================================================  KHUNG 8 — đếm phân tử khí
CYL_R, CYL_H, CYL_Y0 = 0.78, 3.2, -1.7
H0 = 1.25


def _tokens(n, h, seed, r):
    """n vị trí giả ngẫu nhiên trong hình trụ cao h (đáy CYL_Y0)."""
    P = []
    for i in range(n):
        rr = (CYL_R - r - 0.05) * math.sqrt(G.hsh(i, seed))
        th = 6.283 * G.hsh(i, seed + 1)
        y = CYL_Y0 + r + 0.05 + (h - 2 * r - 0.1) * G.hsh(i, seed + 2)
        P.append(np.array([rr * math.cos(th), y, rr * math.sin(th)]))
    return P


def _gas(m, s3, add, u, cx, before, after, t_r, ratio, r, a=1.0):
    """before/after: [(số lượng, màu)]; trả về độ cao pít-tông."""
    k = G.smooth(seg(u, t_r, t_r + 0.9))
    h = H0 * (1 + (ratio - 1) * k)
    C = np.array([cx, 0, 0])
    m.draw(cylinder_mesh(CYL_R, CYL_H, 48, caps=False), xform=T(C + (0, CYL_Y0 + CYL_H / 2, 0)),
           color=(0.75, 0.88, 1.0), metal=0.7, alpha=0.16 * a)
    m.draw(cylinder_mesh(CYL_R + 0.03, 0.08, 48), xform=T(C + (0, CYL_Y0 - 0.04, 0)), color=(0.4, 0.42, 0.48),
           metal=0.7, alpha=a)
    m.draw(cylinder_mesh(CYL_R - 0.02, 0.16, 48), xform=T(C + (0, CYL_Y0 + h + 0.08, 0)),
           color=(0.72, 0.74, 0.8), metal=0.85, alpha=a)
    m.draw(cylinder_mesh(0.07, 0.9, 16), xform=T(C + (0, CYL_Y0 + h + 0.6, 0)), color=(0.6, 0.62, 0.68),
           metal=0.85, alpha=a)
    flash = math.sin(math.pi * seg(u, t_r - 0.1, t_r + 0.4))
    if flash > 0:
        s3.glow(add, C + (0, CYL_Y0 + h / 2, 0), 3.0, np.array([1.0, 0.6, 0.25]) * flash * 0.7 * a)
    for grp, kk, seed in ((before, 1 - k, 11), (after, k, 31)):
        if kk <= 0.02:
            continue
        n = sum(c for c, _ in grp)
        P = _tokens(n, h, seed + int(cx * 10), r)
        cols = [col for c, col in grp for _ in range(c)]
        for i, (p, col) in enumerate(zip(P, cols)):
            j = 0.04 * np.array([math.sin(u * 3 + i), math.cos(u * 2.6 + 2 * i), math.sin(u * 2.2 + i * 0.7)])
            s3.sphere(C + p + j, r * (0.4 + 0.6 * kk), tuple(np.minimum(col, 1.0)), a=a * kk)
    return h


C_ETOK, C_OTOK, C_CTOK, C_WTOK, C_FTOK = ((0.45, 1.0, 0.55), (1.0, 0.3, 0.25), (0.55, 0.56, 0.62),
                                          (0.35, 0.6, 1.1), (1.0, 0.7, 0.2))


def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((-0.6, 0.6, 8.4), (-0.9, -0.5, 0), 38)),
                       (9.3, look_at((-0.3, 0.7, 8.6), (-0.6, -0.5, 0), 38)),
                       (10.4, look_at((0.2, 0.8, 10.0), (0.0, -0.5, 0), 38))])
    m, s3 = G.scene(cam, 5, 40)
    xl, xr = -1.15, 1.15
    _gas(m, s3, add, u, xl, [(1, C_ETOK), (3, C_OTOK)], [(2, C_CTOK), (3, C_WTOK)], 8.0, 1.25, 0.2)
    ra = seg(u, 9.6, 10.4)
    if ra > 0:
        _gas(m, s3, add, u, xr, [(2, C_FTOK), (25, C_OTOK)], [(16, C_CTOK), (18, C_WTOK)], 10.8, 1.26, 0.11,
             a=ra)
    G.flush(img, m, s3)
    wipe(img, ribbon("MORE GAS = MORE PUSH?", 54), CX, TOP, u, 0.3, 11.9)
    G.chip_at(img, cam, (xl, CYL_Y0 - 0.35, 0), "ethanol", u, 1.0, fg=G.T_ETH, dy=40, size=40)
    G.chip_at(img, cam, (xl, CYL_Y0 + H0 + 1.0, 0), "4 → 5  (×1.25)" if u > 8.2 else "4 gas molecules", u, 6.6,
              fg=G.T_INK, dy=-20, size=38)
    if ra > 0:
        G.chip_at(img, cam, (xr, CYL_Y0 - 0.35, 0), "gasoline", u, 9.8, fg=G.T_FUEL, dy=40, size=40)
        G.chip_at(img, cam, (xr, CYL_Y0 + H0 + 1.0, 0), "27 → 34  (×1.26)" if u > 11.0 else "27", u, 10.0,
                  fg=G.T_INK, dy=-20, size=38)
    pop_in(img, formula_card("C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O", 48), CX, LOW + 20, u, 6.6)
    if u > 12.1:
        slam(img, extrude("≈ TIE", 130), CX, TOP + 40, u, 12.1)
    return impact_shake(u, 12.15, 8.0)


# =====================================================================  KHUNG 9 — năng lượng mỗi lít
KCOL = 0.075                       # đơn vị cao / MJ


def _can(m, s3, add, cam, x, col, mj, t_up, u, a=1.0):
    m.draw(box_mesh((0.74, 1.05, 0.5), 0.07), xform=T((x, -1.25, 0)), color=tuple(col), metal=0.45, alpha=a)
    m.draw(cylinder_mesh(0.12, 0.16, 20), xform=T((x + 0.2, -0.65, 0)), color=(0.2, 0.2, 0.22), metal=0.5,
           alpha=a)
    h = KCOL * mj * out_cubic(seg(u, t_up, t_up + 1.4))
    if h > 0.01:
        m.draw(cylinder_mesh(0.26, h, 36), xform=T((x, -0.62 + h / 2, 0)), color=(1.4, 1.2, 0.6), glow=0.9,
               alpha=0.85 * a)
        s3.glow(add, (x, -0.62 + h, 0), 1.0, np.array([1.0, 0.8, 0.4]) * 0.5 * a)
    return cam.p((x, -0.62 + KCOL * mj, 0))


def khung9(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.3, 1.2, 9.0), (0, 0.3, 0), 38)),
                       (D, look_at((-0.4, 0.9, 9.4), (0, 0.4, 0), 38))])
    m, s3 = G.scene(cam, 5, 40)
    xg, xe, x10 = -1.15, 1.15, 0.0
    ka = seg(u, 0.3, 0.9)
    pg = _can(m, s3, add, cam, xg, G.C_FUEL * 0.85, 32.0, 6.6, u, ka)
    pe = _can(m, s3, add, cam, xe, G.C_ETH * 0.75, 21.2, 8.2, u, ka)
    k10 = seg(u, 10.3, 10.9)
    p10 = None
    if k10 > 0:
        p10 = _can(m, s3, add, cam, x10, G.C_FUEL * 0.8 + G.C_ETH * 0.08, 30.9, 11.3, u, k10)
    ma = seg(u, 2.3, 2.9) * (1 - seg(u, 6.2, 6.8))
    if ma > 0.01:
        XM = T((xe, 0.3, 0.3)) @ Ry(0.6 * u) @ S(0.34)
        G.draw_mol(m, "ethanol", XM, a=ma, glow_elem="O", glow_k=0.6 + 0.6 * math.sin(u * 6))
    G.flush(img, m, s3)
    wipe(img, ribbon("THE REAL DIFFERENCE: ENERGY", 50), CX, TOP, u, 0.3)
    G.chip_at(img, cam, (xg, -1.9, 0), "gasoline", u, 0.9, fg=G.T_FUEL, dy=0, size=38)
    G.chip_at(img, cam, (xe, -1.9, 0), "ethanol", u, 1.1, fg=G.T_ETH, dy=0, size=38)
    if 2.3 < u < 6.4:
        pop_in(img, chip("already partly oxidized", 42, fg=G.T_O), CX, 470, u, 3.3, 6.2)
        pop_in(img, chip("O ≈ 35 % of mass", 42, fg=G.T_O), CX, 1450, u, 4.8, 6.2)
    if u > 6.6:
        count(img, 0, 32, pg[0], pg[1] - 70, u, 6.6, dur=1.4, style="h2", unit="MJ/L")
    if u > 8.2:
        count(img, 0, 21, pe[0], pe[1] - 70, u, 8.2, dur=1.4, style="h2", unit="MJ/L")
        pop_in(img, chip("≈ 2/3", 48, fg=G.T_ETH), pe[0], pe[1] - 160, u, 9.6, 10.6)
    if p10 is not None:
        G.chip_at(img, cam, (x10, -1.9, 0), "E10", u, 10.4, fg=G.T_INK, dy=0, size=38)
        pop_in(img, chip("E10 ≈ −3 % per litre", 46, fg=(200, 90, 10)), CX, 470, u, 12.6)
    return None


# =====================================================================  KHUNG 10 — octan, làm mát, cháy kiệt
def _piston_y(u):
    """Tâm pít-tông: dưới -0.95, trên 0.75."""
    lo, hi = -0.95, 0.75
    k = (in_out_cubic(seg(u, 0.3, 1.8)) * (1 - in_out_cubic(seg(u, 2.3, 2.9)))
         + in_out_cubic(seg(u, 2.9, 4.0)) * (1 - in_out_cubic(seg(u, 4.9, 6.4)))
         + in_out_cubic(seg(u, 8.2, 10.6)))
    return lo + (hi - lo) * min(1.0, k)


def khung10(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((2.6, 1.6, 10.2), (0, 0.4, 0), 38)),
                       (4.9, look_at((-1.6, 1.8, 9.8), (-0.4, 0.6, 0), 38)),
                       (8.0, look_at((2.0, 1.7, 10.2), (0.5, 0.6, 0), 38)),
                       (D, look_at((2.8, 1.5, 10.6), (0.8, 0.6, 0), 38))])
    m, s3 = G.scene(cam, 4, 40)
    E = G.engine_static()
    yp = _piston_y(u)
    # khí trong xi-lanh: ấm (cam) → mát (xanh) khi phun nhiên liệu bay hơi
    cool = G.smooth(seg(u, 5.6, 7.6)) * (1 - seg(u, 8.0, 8.6))
    gas_h = 1.5 - (yp + 0.28)
    if gas_h > 0.05:
        gcol = np.array([1.0, 0.55, 0.25]) * (1 - cool) + np.array([0.35, 0.7, 1.2]) * cool
        m.draw(cylinder_mesh(0.95, gas_h, 40), xform=T((0, yp + 0.28 + gas_h / 2, 0)), color=tuple(gcol),
               glow=0.4, alpha=0.18)
    m.draw(E["wall"], color=(0.70, 0.75, 0.85), metal=0.7, alpha=0.18)
    m.draw(E["head"], xform=T((0, 1.75, 0)), color=(0.45, 0.47, 0.52), metal=0.7, alpha=0.95)
    m.draw(E["piston"], xform=T((0, yp, 0)), color=(0.78, 0.80, 0.85), metal=0.9)
    m.draw(E["ring"], xform=T((0, yp + 0.16, 0)), color=(0.35, 0.36, 0.40), metal=0.9)
    m.draw(E["rod"], xform=T((0, yp - 0.95, 0)), color=(0.55, 0.57, 0.62), metal=0.85)
    m.draw(E["plug"], xform=T((0, 2.05, 0)), color=(0.9, 0.9, 0.92), metal=0.6)
    m.draw(E["port"], color=(0.55, 0.57, 0.62), metal=0.7, alpha=0.6)
    m.draw(E["exh"], color=(0.55, 0.50, 0.48), metal=0.7, alpha=0.6)
    m.draw(E["inj"], xform=T((-1.5, 2.25, 0)), color=(0.3, 0.3, 0.33), metal=0.6)
    tip = np.array([0, 1.48, 0])
    # (1) kích nổ với nhiên liệu octan thấp
    kn = math.sin(math.pi * seg(u, 1.55, 2.1))
    if kn > 0:
        p = np.array([0.6, yp + 0.5, 0.3])
        s3.glow(add, p, 2.6 * kn, np.array([1.3, 0.35, 0.2]) * kn)
        s3.sphere(p, 0.45 * kn, (1.0, 0.4, 0.15), a=0.7 * kn)
    # (2) cháy đều từ bugi khi có etanol
    if 3.9 < u < 4.9:
        k = seg(u, 3.95, 4.8)
        s3.glow(add, tip, 0.5 + 0.4 * math.sin(u * 40), np.array([0.8, 0.9, 1.3]) * (1 - k))
        m.draw(sphere_mesh(1.0, 28), xform=T(tip + (0, -0.25 * k, 0)) @ S((0.95 * k, 0.6 * k, 0.95 * k)),
               color=(1.4, 0.75, 0.25), glow=1.0, alpha=0.55 * (1 - 0.6 * k))
    # (3) phun sương nhiên liệu
    if 5.0 < u < 7.6:
        for i in range(26):
            t0 = 5.0 + 0.09 * i
            k = seg(u, t0, t0 + 1.0)
            if 0 < k < 1:
                p = np.array([-1.5 + 0.9 * k + 0.15 * G.hsh(i, 1), 1.95 - 0.7 * k - 0.3 * G.hsh(i, 2),
                              -0.2 + 0.4 * G.hsh(i, 3)])
                s3.sphere(p, 0.04, (0.6, 1.0, 0.65), a=1 - k)
    # (4) khí xả: CO ít dần
    if u > 8.2:
        for i in range(18):
            t0 = 8.3 + 0.32 * i
            k = seg(u, t0, t0 + 1.7)
            if 0 < k < 1:
                p = np.array([0.75 + 2.2 * k, 1.45 + 0.5 * min(1, k * 2.5), 0.15 * math.sin(i * 1.7)])
                frac_co = 0.45 * (1 - seg(t0, 9.0, 12.0)) + 0.05
                name = "co" if G.hsh(i, 9) < frac_co else ("co2" if i % 2 else "water")
                X = T(p) @ Ry(u * 2 + i) @ Rz(u + i) @ S(0.16)
                G.draw_mol(m, name, X, a=min(1, (1 - k) * 3))
    G.flush(img, m, s3)
    shake = 0.0
    if u < 5.0:
        if 1.55 < u < 2.6:
            pop_in(img, chip("knock!", 50, fg=(200, 40, 40), angle=-6), 760, 640, u, 1.6, 2.5)
        wipe(img, ribbon("ANTI-KNOCK", 56), CX, TOP, u, 2.9, 4.8)
        pop_in(img, chip("ethanol RON ≈ 108", 46, fg=G.T_ETH), CX, 1440, u, 3.3, 4.8)
    elif u < 8.0:
        pop_in(img, chip("evaporation cools intake", 44, fg=(30, 100, 200)), CX, TOP, u, 5.6, 7.9)
    else:
        pop_in(img, chip("built-in O → more complete burn", 42, fg=G.T_O), CX, TOP, u, 8.6)
        pop_in(img, chip("less CO", 50, fg=G.T_GOOD), CX, 1440, u, 11.6)
    return impact_shake(u, 1.6, 10.0)


# =====================================================================  KHUNG 11 — cảm giác thật
def khung11(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((3.8, 1.4, 5.0), (0.05, 0.45, 0), 38)),
                       (6.0, look_at((0.9, 1.6, 5.9), (0.0, 0.45, 0), 38)),
                       (D, look_at((-3.2, 1.3, 5.2), (0.0, 0.5, 0), 38))])
    m, s3 = G.scene(cam, 3, 25)
    speed = 6.0
    # mặt đường + vạch kẻ chạy lùi
    m.draw(box_mesh((40, 0.05, 6), 0.0), xform=T((0, -0.40, 0)), color=(0.10, 0.11, 0.13), metal=0.2)
    off = (u * speed) % 3.0
    for k in range(-6, 7):
        x = k * 3.0 - off
        m.draw(box_mesh((1.4, 0.012, 0.12), 0.0), xform=T((x, -0.37, -0.7)), color=(1.2, 1.15, 0.9), glow=0.4)
    # cột đèn lướt qua
    offl = (u * speed) % 8.0
    for k in range(-2, 3):
        x = k * 8.0 - offl
        m.draw(cylinder_mesh(0.05, 3.0, 12), xform=T((x, 1.1, -2.6)), color=(0.4, 0.42, 0.48), metal=0.8)
        s3.glow(add, (x, 2.6, -2.4), 1.4, np.array([1.0, 0.8, 0.5]) * 0.45)
    bob = 0.012 * math.sin(u * 13)
    G.draw_scooter(m, s3, add, T((0, -0.02 + bob, 0)), u, speed)
    G.flush(img, m, s3)
    cards = [("power: ~same", G.T_GOOD, 1.6), ("cleaner burn", G.T_GOOD, 3.0),
             ("~3 % less energy / L", (200, 90, 10), 4.4), ("old tank: watch for water", (200, 90, 10), 6.6)]
    for i, (s, col, t0) in enumerate(cards):
        pop_in(img, chip(s, 42, fg=col), CX, 420 + 100 * i, u, t0, 8.8)
    if u > 9.0:
        pop_in(img, zigzag("YOUR BIKE ON E10?", "", 60, 50, width=880), CX, 560, u, 9.2)
        slam(img, extrude("?", 200), CX, 1340, u, 10.4)
    return impact_shake(u, 10.45, 6.0)
