"""Khung 4–6: pin mặt trời không quay · nóng hơn, ít nước hơn · trữ nắng trưa cho buổi tối.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.engine import add_glow, blit, circle, line, panel, planet, polyline, text_line
from core.hoat_hinh import in_out_cubic, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, pop_in, ribbon, wipe
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 4 — pin mặt trời không quay
N_TOP, JUNC, P_BOT = 0.62, 0.10, -0.95
DC_PATH = np.array([(1.55, N_TOP, 0.0), (1.95, N_TOP, 0.0), (1.95, 1.5, 0.0), (2.85, 1.5, 0.0)])
AC_PATH = np.array([(3.75, 1.5, 0.0), (5.2, 1.5, 0.0), (5.2, 1.3, 0.0)])
RET_PATH = np.array([(5.2, 0.82, 0.0), (5.2, P_BOT, 0.0), (1.6, P_BOT, 0.0)])
LAMP = np.array([5.2, 1.06, 0.0])
INV = np.array([3.3, 1.5, 0.0])
PERIOD = 1.6


def photon_events(u):
    """(x, z, thời điểm hấp thụ, độ sâu) của các photon đã rơi — hàm thuần theo u."""
    out = []
    if u < 3.4:
        return out
    for i in range(6):
        base = 3.4 + 0.27 * i
        n_max = int((u - base) / PERIOD) + 1
        for n in range(max(0, n_max - 2), n_max + 1):
            t0 = base + n * PERIOD
            if t0 > u + 0.6:
                continue
            k = i * 31 + n
            out.append((-1.3 + 2.6 * G.hsh(k, 41), -0.35 + 0.7 * G.hsh(k, 42), t0 + 0.6,
                        JUNC + 0.25 * (G.hsh(k, 43) - 0.5)))
    return out


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.9, 4.2, 7.0), (0.0, 0.2, 0.0), 40)),
                       (2.4, lk((0.6, 2.6, 7.4), (0.0, 0.1, 0.0), 40)),
                       (3.6, lk((0.3, 1.3, 8.0), (0.1, 0.0, 0.0), 40)),
                       (9.9, lk((0.6, 1.4, 8.4), (0.3, 0.05, 0.0), 40)),
                       (11.3, lk((3.6, 1.7, 9.6), (3.5, 0.5, 0.0), 40)),
                       (D, lk((3.8, 1.8, 9.9), (3.6, 0.5, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 40)
    kx = in_out_cubic(seg(u, 2.6, 3.4))                    # tấm pin → lát cắt
    if kx < 1:
        G.draw_panel(m, T((0, 0, 0)) @ Rx(0.35) @ S(1.9), a=1 - kx, glint=0.4 + 0.3 * math.sin(u * 2))
    if kx > 0:
        m.draw(box_mesh((3.2, N_TOP - JUNC, 1.2), 0.0), xform=T((0, (N_TOP + JUNC) / 2, 0)), color=(0.30, 0.45, 0.85),
               metal=0.3, alpha=0.55 * kx)
        m.draw(box_mesh((3.2, JUNC - P_BOT, 1.2), 0.0), xform=T((0, (JUNC + P_BOT) / 2, 0)), color=(0.85, 0.42, 0.42),
               metal=0.3, alpha=0.55 * kx)
        kj = 0.4 + 0.6 * seg(u, 6.4, 7.0) * (0.75 + 0.25 * math.sin(u * 6))
        m.draw(box_mesh((3.22, 0.035, 1.22), 0.0), xform=T((0, JUNC, 0)), color=(1.3, 1.25, 0.9), glow=kj, alpha=kx)
        for i in range(6):
            m.draw(box_mesh((0.06, 0.03, 1.22), 0.0), xform=T((-1.35 + 0.54 * i, N_TOP + 0.015, 0)), color=G.C_FRAME,
                   metal=0.8, alpha=kx)
        m.draw(box_mesh((3.2, 0.05, 1.2), 0.0), xform=T((0, P_BOT - 0.025, 0)), color=G.C_FRAME, metal=0.8, alpha=kx)
    kw = seg(u, 9.6, 10.4)
    if kw > 0:
        for P in (DC_PATH, AC_PATH, RET_PATH):
            m.draw(tube_along(P, 0.03, 8), color=G.C_COPPER, metal=0.7, alpha=kw)
        m.draw(box_mesh((0.95, 0.7, 0.55), 0.06), xform=T(INV), color=(0.30, 0.33, 0.40), metal=0.5, alpha=kw)
        kl = seg(u, 12.6, 13.4)
        m.draw(sphere_mesh(0.22, 20), xform=T(LAMP), color=tuple(G.mix((0.8, 0.82, 0.86), (1.6, 1.35, 0.7), kl)),
               glow=kl, alpha=0.85 * kw)
        m.draw(cylinder_mesh(0.1, 0.16, 16), xform=T(LAMP + (0, 0.25, 0)), color=(0.6, 0.6, 0.62), metal=0.6, alpha=kw)
    G.flush(img, m, s3)
    if kx < 1:
        s3.glow(add, (2.5, 5.0, -3.0), 2.0 * (1 - kx), (0.9, 0.75, 0.4))
    # photon rơi xuống, sinh cặp electron – lỗ trống
    kd = seg(u, 6.4, 7.0)
    for x, z, ta, ya in photon_events(u):
        if u < ta:
            f = 1 - (ta - u) / 0.6
            p = (x - 0.5 * (1 - f), ya + 3.0 * (1 - f), z)
            s3.sphere(p, 0.05, (1.4, 1.1, 0.4))
            s3.glow(add, p, 0.35, (0.5, 0.4, 0.1))
            s3.line(p, (p[0] - 0.25, p[1] + 1.5 * 0.25 * 2, p[2]), (1.2, 1.0, 0.4), px=3, a=0.6)
            continue
        life = u - ta
        if life > 2.4:
            continue
        if life < 0.25:
            s3.glow(add, (x, ya, z), 0.6, (0.6 * (1 - life * 4), 0.5 * (1 - life * 4), 0.15))
        jig = 0.03 * math.sin(u * 9 + x * 7)
        ke = kd * in_out_cubic(seg(life, 0.1, 1.1))
        ae = 1 - seg(life, 1.8, 2.4)
        s3.sphere((x + jig, ya + (N_TOP + 0.02 - ya) * ke, z), 0.06, G.C_ELEC, a=ae)
        s3.sphere((x - jig, ya + (P_BOT + 0.05 - ya) * ke, z), 0.06, G.C_HOLE, a=ae)
    if kw > 0:                                              # dòng một chiều trước biến tần, xoay chiều sau
        for j in range(7):
            s3.sphere(G.along(DC_PATH, (u * 0.35 + j / 7)), 0.04, G.C_ELEC, a=kw)
        ka = seg(u, 11.4, 12.0)
        for j in range(6):
            s0 = j / 6 + 0.04 * math.sin(u * 8)
            s3.sphere(G.along(AC_PATH, s0 * 0.98), 0.04, G.C_ELEC, a=kw * ka)
        # đồ thị nhỏ: thẳng (DC) → sin (AC)
        y0 = 2.25
        s3.strip(np.array([(2.05 + 0.7 * t, y0, 0.0) for t in np.linspace(0, 1, 2)]), (1.2, 1.0, 0.4), px=5, a=kw)
        if ka > 0:
            pts = [(3.85 + 1.0 * t, y0 + 0.2 * math.sin(6.283 * (2 * t) - u * 6), 0.0) for t in np.linspace(0, 1, 80)]
            s3.strip(np.array(pts), (1.2, 1.0, 0.4), px=5, a=ka)
        kl = seg(u, 12.6, 13.4)
        if kl > 0:
            s3.glow(add, LAMP, 1.5 * kl, (0.6 * kl, 0.5 * kl, 0.25 * kl))

    wipe(img, ribbon("NO SPINNING PARTS", 60), CX, TOP, u, 0.4, 9.8)
    G.chip_at(img, cam, (-0.6, N_TOP + 0.5, 0.6), "SILICON", u, 3.8, 5.0, dy=-40, fg=G.T_INK, size=38)
    G.chip_at(img, cam, (-0.6, N_TOP + 0.5, 0.6), "LIGHT FREES ELECTRONS", u, 5.1, 9.6, dy=-40, fg=G.T_ELEC, size=38)
    G.chip_at(img, cam, (1.2, JUNC, 0.6), "P–N JUNCTION", u, 6.7, 9.6, dy=0, dx=60, fg=G.T_SUN, size=36)
    pop_in(img, formula_card("E = hf", 56, "photon energy"), CX, LOW, u, 4.2, 9.0)
    G.chip_at(img, cam, INV, "INVERTER", u, 10.6, dy=110, fg=G.T_INK, size=38)
    pop_in(img, chip("DC → AC", 56, fg=G.T_ELEC), CX, LOW, u, 11.4)
    wipe(img, ribbon("READY FOR YOUR SOCKET", 54, color=(40, 90, 170)), CX, TOP, u, 13.4)
    return None


# =====================================================================  KHUNG 5 — nóng hơn, ít nước hơn
FULL, DEAD = 1.5, 0.55
TOWN_X = 6.6


def water_level(u):
    return FULL - (FULL - DEAD) * in_out_cubic(seg(u, 7.0, 14.3))


def turb_angle(u):
    if u < 9.5:
        return 3.0 * u
    t = min(u, 14.5) - 9.5
    return 3.0 * 9.5 + 3.0 * t - 0.3 * t * t


def khung5(img, add, u, D):
    kp = 1 - in_out_cubic(seg(u, 4.4, 5.2))                 # địa cầu
    if kp > 0.01:
        R = 330 * (1 + 0.04 * u)
        planet(img, CX, 920, R, spin=0.6 + 0.04 * u, a=kp)
        ke = seg(u, 1.0, 2.2) * kp * (0.75 + 0.25 * math.sin(u * 3))
        for i in range(7):
            add_glow(add, CX - 260 + 85 * i, 935 + 8 * math.sin(i), 150, (0.45 * ke, 0.18 * ke, 0.04 * ke))
        pop_in(img, chip("PACIFIC OCEAN", 38, fg=G.T_INK), CX, 520, u, 0.4, 4.6, a=kp)
        pop_in(img, chip("EL NIÑO: HOTTER, DRIER", 46, fg=G.T_HOT), CX, 1330, u, 1.2, 4.6, a=kp)
    if u <= 4.4:
        return None
    ka = in_out_cubic(seg(u, 4.4, 5.2))
    cam = cam_path(u, [(4.4, lk((0.6, 8.0, -11.0), (0.0, 0.5, -2.6), 40)),
                       (9.0, lk((1.0, 7.0, -10.0), (0.0, 0.5, -2.1), 40)),
                       (14.0, lk((0.8, 5.2, -7.6), (0.0, 0.5, -1.1), 40)),
                       (15.4, lk((5.6, 2.3, 7.4), (TOWN_X, 0.8, -0.4), 40)),
                       (D, lk((5.9, 2.4, 7.7), (TOWN_X, 0.8, -0.4), 40))])
    m, s3 = G.scene(cam, 8, 45)
    kn = seg(u, 13.6, 15.4)                                 # chiều tối dần để thấy đèn phố
    sky = G.mix((0.45, 0.62, 0.90), (0.06, 0.06, 0.14), kn)
    for zs in (-16.0, 16.0):                                # phông trời hai phía (máy nhìn ngược rồi xuôi dòng)
        m.draw(box_mesh((60.0, 30.0, 0.1), 0.0), xform=T((2.0, 6.0, zs)), color=tuple(sky), glow=0.9 - 0.75 * kn,
               alpha=ka)
    m.draw(G.valley_mesh(), color=G.C_ROCK, metal=0.05, alpha=ka)
    m.draw(G.stripes_mesh(), color=(0.85, 0.82, 0.74), alpha=ka * seg(u, 8.5, 10.0))
    m.draw(G.dam_mesh(), color=(0.74, 0.74, 0.72), metal=0.2, alpha=ka)
    m.draw(box_mesh((18.0, 0.1, 6.0), 0.0), xform=T((4.0, -0.05, 3.4)), color=tuple(G.mix(G.C_GRASS, (0.1, 0.12, 0.1),
                                                                                         kn)), alpha=ka)
    lv = water_level(u)
    m.draw(box_mesh((G.RES_W, 0.04, G.RES_D), 0.0), xform=T((0, lv, -G.RES_D / 2 - 0.25)), color=(0.10, 0.32, 0.72), metal=0.3,
           glow=0.05, alpha=0.92 * ka)
    kdl = seg(u, 10.6, 11.2)
    if kdl > 0:
        m.draw(box_mesh((G.RES_W, 0.012, G.RES_D), 0.0), xform=T((0, DEAD + 0.005, -G.RES_D / 2 - 0.25)),
               color=(1.3, 0.25, 0.2), glow=0.6, alpha=0.35 * kdl)
    ang = turb_angle(u)
    G.draw_turbine(m, T((0.0, 0.3, 0.85)) @ Ry(math.pi / 2) @ S(0.35), ang, a=ka)
    # nhiệt kế + cục nóng điều hoà bên bờ trái
    kt = seg(u, 5.0, 5.6)
    if kt > 0:
        tc = 30 + 9 * out_cubic(seg(u, 5.2, 8.0))
        G.draw_thermo(m, T((-1.25, 1.75, 0.0)) @ S(0.8), (tc - 0) / 42, G.C_HOT, a=kt)
        G.draw_ac(m, T((1.25, 2.11, 0.0)), u * (4 + 14 * seg(u, 5.4, 7.5)), a=kt)
    # phố
    if u > 13.0:
        m.draw(G.town_mesh(), xform=T((TOWN_X, 0, -0.6)), color=tuple(G.mix((0.7, 0.68, 0.65), (0.2, 0.2, 0.27), kn)),
               metal=0.15)
        for g, t_off in enumerate((15.7, 16.5, 17.3)):
            wm = G.town_windows(g)
            if wm is not None:
                a = kn * (1 - seg(u, t_off, t_off + 0.15))
                if a > 0.01:
                    m.draw(wm, xform=T((TOWN_X, 0, -0.6)), color=(1.3, 0.95, 0.5), glow=1.0, alpha=a)
    G.flush(img, m, s3)
    spd = 1 - seg(u, 9.5, 14.5)
    for i in range(24):                                     # nước xả sau tua bin
        f = (u * 1.4 + G.hsh(i, 71)) % 1.0
        p = (-0.2 + 0.4 * G.hsh(i, 72), 0.25 - 0.2 * f, 0.95 + 1.4 * f)
        s3.sphere(p, 0.04, G.C_HYDRO, a=ka * spd * (1 - f))
    if kt > 0:
        s3.glow(add, (1.25, 2.15, 0.2), 0.9, (0.35 * kt, 0.12 * kt, 0.05 * kt))
    if kdl > 0:
        s3.line((-G.RES_W / 2 + 0.6, DEAD, -0.24), (G.RES_W / 2 - 0.6, DEAD, -0.24), (1.4, 0.3, 0.25), px=5, a=kdl)

    G.chip_at(img, cam, (1.25, 2.6, 0.0), "HOTTER → MORE A/C", u, 5.6, 9.0, dy=-80, fg=G.T_HOT, size=38)
    G.chip_at(img, cam, (1.2, lv, -2.0), "DRIER → LESS WATER", u, 7.2, 9.2, dy=-90, fg=G.T_HYDRO, size=38)
    wipe(img, ribbon("SUMMER 2023", 60), CX, TOP, u, 9.2, 15.2)
    G.chip_at(img, cam, (-2.0, DEAD, -0.25), "DEAD LEVEL", u, 11.0, 15.0, dy=-60, fg=G.T_HOT, size=38)
    pop_in(img, chip("NORTHERN HYDRO SHORT ~5,000 MW", 40, fg=G.T_HYDRO), CX, LOW, u, 12.2, 15.2)
    pop_in(img, chip("ROLLING BLACKOUTS", 50, fg=G.T_HOT), CX, LOW, u, 15.6)
    return None


# =====================================================================  KHUNG 6 — trữ nắng trưa cho buổi tối
def hour(u):
    if u < 5.1:
        return 7 + 5 * in_out_cubic(seg(u, 0.3, 5.1))
    if u < 9.7:
        return 12 + 2 * seg(u, 5.1, 9.7)
    if u < 14.6:
        return 14 + 7 * in_out_cubic(seg(u, 9.7, 14.6))
    return 21 + 1.0 * seg(u, 14.6, 19.6)


def demand(h):
    return 0.42 + 0.22 * math.exp(-((h - 14) / 3.2) ** 2) + 0.40 * math.exp(-((h - 21) / 1.7) ** 2) \
        - 0.12 * math.exp(-((h - 4) / 3) ** 2)


def solar(h):
    return 0.62 * max(0.0, math.sin(math.pi * (h - 6) / 12)) ** 1.4 if 6 < h < 18 else 0.0


CH_X0, CH_X1, CH_Y0, CH_Y1 = 140, 940, 470, 820            # khung đồ thị (pixel)


def chx(h):
    return CH_X0 + (CH_X1 - CH_X0) * h / 24.0


def chy(v):
    return CH_Y1 - (CH_Y1 - CH_Y0) * v / 1.1


BAT_X = T((1.15, 0.0, 0.75))
HOUSE_I = 2


def khung6(img, add, u, D):
    h = hour(u)
    kn = seg(h, 17.6, 19.6)
    cam = cam_path(u, [(0.0, lk((0.9, 3.4, 9.8), (-0.05, 2.7, 0.0), 40)),
                       (15.0, lk((0.8, 3.3, 9.4), (0.0, 2.6, 0.0), 40)),
                       (D, lk((1.3, 3.1, 8.4), (0.35, 2.4, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 45)
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((24.0, 14.0, 0.1), 0.0), xform=T((0, 5.0, -7.0)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((16.0, 0.1, 12.0), 0.0), xform=T((0, -0.05, -1.0)),
           color=tuple(G.mix(G.C_GRASS, (0.08, 0.10, 0.09), kn)), metal=0.05)
    if kn > 0.01:
        m.draw(G.stars_mesh(), color=(1.2, 1.2, 1.25), glow=1.0, alpha=kn)
    G.draw_house(m, HOUSE_I, lit=kn)                         # nhà số 2 nằm ở gốc toạ độ
    PX = G.panel_X(HOUSE_I)
    sun_k = solar(h) / 0.62
    G.draw_panel(m, PX, glint=0.6 * sun_k)
    # pin lưu trữ: sạc ban ngày, xả ban đêm
    lvl = 0.15 + 0.85 * in_out_cubic(seg(u, 2.0, 9.7)) - 0.55 * seg(u, 15.0, 19.6)
    hb = seg(u, 14.6, 15.2) * (0.6 + 0.4 * math.sin(u * 5))
    G.draw_battery(m, BAT_X, lvl, glow=hb)
    # cột điện + dây lưới
    PY = T((-1.9, 0.0, -2.4))
    m.draw(G.pylon_mesh(), xform=PY, color=(0.65, 0.67, 0.72), metal=0.6)
    grid_wire = np.array([(-1.9, 2.45, -2.4), (-1.3, 1.9, -1.2), (-0.75, 1.15, 0.0)])
    stress = seg(u, 11.0, 12.0) * (1 - seg(u, 15.0, 16.5))
    m.draw(tube_along(grid_wire, 0.018, 6), color=tuple(G.mix((0.3, 0.3, 0.32), (1.4, 0.3, 0.2), stress)),
           glow=0.8 * stress)
    m.draw(tube_along(np.array([(0.55, 0.3, 0.6), (0.9, 0.3, 0.75)]), 0.02, 6), color=(0.3, 0.3, 0.32))
    G.draw_ac(m, T((-1.05, 0.45, 0.2)) @ Ry(-math.pi / 2) @ S(0.6), u * (3 + 10 * seg(h, 11, 13)))
    G.flush(img, m, s3)
    # mặt trời theo giờ
    if h < 18.5:
        el = math.sin(math.pi * (h - 6) / 12)
        sunp = np.array([6.0 * math.cos(math.pi * (h - 6) / 12), 1.0 + 6.0 * max(el, -0.2), -6.0])
        a = 1 - seg(h, 17.5, 18.5)
        s3.glow(add, sunp, 2.2, (1.0 * a, 0.8 * a, 0.45 * a))
    roof_c = G.apply(PX, (0, 0, 0))
    house_in = np.array([0.0, 0.7, 0.4])
    bat_top = np.array([1.15, 1.05, 0.75])
    # dòng năng lượng
    def flow(p0, p1, col, a, n=7, spd=0.8, bulge=0.6):
        if a <= 0.01:
            return
        p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
        mid = (p0 + p1) / 2 + (0, bulge, 0)
        for j in range(n):
            t = (u * spd + j / n) % 1.0
            p = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * mid + t * t * p1
            s3.sphere(p, 0.045, col, a=a * (0.4 + 0.6 * math.sin(math.pi * t)))
    flow(roof_c, house_in, G.C_SUN, sun_k)
    flow(roof_c, bat_top, G.C_SUN, sun_k * seg(u, 2.0, 2.6) * (1 - seg(u, 9.4, 9.8)), bulge=0.5)
    flow(bat_top, house_in, (0.55, 1.25, 0.6), seg(u, 15.0, 15.6), bulge=0.5)
    gw_a = seg(h, 17.0, 18.0) * (1 - seg(u, 15.0, 16.0)) + 0.25 * seg(h, 12, 13) * (1 - seg(h, 16, 17))
    for j in range(7):
        t = (u * 0.9 + j / 7) % 1.0
        s3.sphere(G.along(grid_wire, t), 0.04, (1.2, 0.85, 1.2), a=gw_a)

    # ---------------- đồ thị 24 giờ (2D)
    kc = seg(u, 0.2, 0.8)
    panel(img, CH_X0 - 60, CH_Y0 - 70, CH_X1 + 60, CH_Y1 + 80, alpha=0.78 * kc, r=28)
    line(img, (chx(0), chy(0)), (chx(24), chy(0)), (0.7, 0.72, 0.8), width=2, a=kc)
    for hh, lab in ((6, "6 AM"), (12, "NOON"), (18, "6 PM"), (24, "12 AM")):
        line(img, (chx(hh), chy(0)), (chx(hh), chy(0) + 10), (0.7, 0.72, 0.8), width=2, a=kc)
        blit(img, text_line(lab, size=26, color=(200, 205, 220)), chx(hh), chy(0) + 38, a=kc)
    hs = np.linspace(0, h, max(2, int(h * 8)))
    for x in hs[::2]:
        v = solar(x)
        if v > 0.005:
            line(img, (chx(x), chy(0)), (chx(x), chy(v)), (1.0, 0.78, 0.2), width=5, a=0.55 * kc)
    polyline(img, [(chx(x), chy(solar(x))) for x in hs], (1.0, 0.85, 0.3), 4, a=kc)
    polyline(img, [(chx(x), chy(demand(x))) for x in hs], (0.95, 0.96, 1.0), 5, a=kc)
    cx, cy = chx(h), chy(demand(h))
    circle(img, (cx, cy), 10, (1.0, 1.0, 1.0), a=kc)
    add_glow(add, cx, cy, 60, (0.25, 0.25, 0.3))
    blit(img, text_line("DEMAND", size=26, color=(235, 238, 248)), CH_X0 + 40, CH_Y0 - 40, a=kc)
    blit(img, text_line("SOLAR", size=26, color=(255, 205, 70)), CH_X0 + 160, CH_Y0 - 40, a=kc)
    if u > 2.4:
        pop_in(img, chip("NOON: SOLAR PEAK", 34, fg=G.T_SUN), chx(12), chy(0.62) - 40, u, 2.6, 9.6)
    if u > 11.6:
        pop_in(img, chip("EVENING: DEMAND PEAK", 34, fg=G.T_HOT), min(chx(21), 780), chy(1.0) - 30, u, 11.8)
    pop_in(img, chip("USED AT HOME → LESS LOAD ON THE GRID", 36, fg=G.T_INK), CX, LOW, u, 5.8, 14.2)
    pop_in(img, chip("+ BATTERY = MORE SUPPORT", 44, fg=(40, 140, 70)), CX, LOW, u, 14.8)
    wipe(img, ribbon("STORE NOON SUN FOR THE NIGHT", 50), CX, TOP, u, 16.0)
    return None
