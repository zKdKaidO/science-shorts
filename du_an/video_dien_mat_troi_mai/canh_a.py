"""Khung 1–3: tiền cho mái nhà · mọi nhà máy đều quay một máy phát · điện Việt Nam từ đâu.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.hoat_hinh import in_out_cubic, in_quad, out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, pop_in, ribbon, wipe
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


def sky_and_ground(m, kn=0.0, gw=16.0):
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((24.0, 14.0, 0.1), 0.0), xform=T((0, 5.0, -7.0)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((gw, 0.1, 12.0), 0.0), xform=T((0, -0.05, -1.0)),
           color=tuple(G.mix(G.C_GRASS, (0.08, 0.10, 0.09), kn)), metal=0.05)


# =====================================================================  KHUNG 1 — tiền cho mái nhà
ORDER = (2, 1, 3, 0, 4)


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((1.2, 2.9, 5.2), (0.0, 1.6, 0.0), 40)),
                       (2.2, lk((1.3, 3.0, 5.6), (0.0, 1.5, 0.0), 40)),
                       (7.4, lk((0.8, 4.4, 10.2), (0.0, 1.0, -0.3), 40)),
                       (D, lk((1.3, 4.6, 10.0), (0.1, 1.0, -0.3), 40))])
    m, s3 = G.scene(cam, 8, 45)
    sky_and_ground(m)
    m.draw(box_mesh((16.0, 0.02, 1.4), 0.0), xform=T((0, 0.01, 1.9)), color=(0.25, 0.26, 0.28), metal=0.1)
    glints = []
    for k, i in enumerate(ORDER):
        G.draw_house(m, i)
        t0 = 2.6 + 0.55 * k
        fl = out_back(seg(u, t0, t0 + 0.55))
        a = seg(u, t0, t0 + 0.12)
        if a > 0:
            gl = 0.5 + 0.5 * math.sin(u * 2.2 + k) if u > t0 + 0.6 else 0.0
            gl *= seg(u, t0 + 0.5, t0 + 1.2)
            G.draw_panel(m, G.panel_X(i, fl), a=a, glint=0.6 * gl)
            glints.append((i, gl))
    # đồng xu rơi xuống từng mái
    for k, i in enumerate(ORDER):
        for c in range(3):
            t0 = 7.8 + 0.22 * k + 0.12 * c
            kf = seg(u, t0, t0 + 0.7)
            if kf <= 0 or u > 11.2:
                continue
            land = G.apply(G.panel_X(i), (-0.35 + 0.35 * c, 0.08, 0.0))
            y = land[1] + 4.5 * (1 - in_quad(kf))
            fade = 1 - seg(u, 10.4, 11.2)
            X = T((land[0], y, land[2])) @ Ry(u * 5 + c) @ Rx(math.pi / 2)
            m.draw(G.coin_mesh(), xform=X, color=G.C_GOLD, metal=0.9, glow=0.25, alpha=fade)
    G.flush(img, m, s3)
    sun = np.array([3.8, 6.4, -6.0])
    s3.glow(add, sun, 2.4, (1.0, 0.85, 0.5))
    for i, gl in glints:
        p = G.apply(G.panel_X(i), (0, 0, 0))
        s3.beam(add, sun, p, 0.06, (0.30 * gl, 0.24 * gl, 0.10 * gl))
        s3.glow(add, p, 0.5, (0.25 * gl, 0.22 * gl, 0.12 * gl))

    wipe(img, ribbon("SOLAR ON YOUR ROOF", 60), CX, TOP, u, 0.3, 10.6)
    pop_in(img, chip("FROM JAN 1, 2027", 44, fg=G.T_INK), CX, TOP + 125, u, 0.9, 10.6)
    pop_in(img, chip("HAI PHONG · QUANG NINH", 46, fg=G.T_HYDRO), CX, LOW, u, 3.0, 7.6)
    if u > 7.7:
        v = int(round(2 + 4 * out_cubic(seg(u, 8.0, 10.0))))
        pop_in(img, chip("%d MILLION VND / HOME" % v, 54, fg=G.T_SUN), CX, LOW, u, 7.8)
    wipe(img, ribbon("WHY THE ROOF?", 62, color=(40, 90, 170)), CX, TOP, u, 10.9)
    return None


# =====================================================================  KHUNG 2 — mọi nhà máy đều quay
TUR_X = -2.7
WIRE = np.array([(0.0, 1.17, 0.0), (0.0, 1.65, 0.0), (0.0, 1.65, -1.6), (0.0, 1.25, -1.6)])


def rotor_angle(u):
    t = max(0.0, u - 1.0)
    return 2.6 * (t - 0.8 * (1 - math.exp(-t / 0.8)))          # tăng tốc êm từ 0


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((8.4, 0.9, 2.9), (0.0, 0.3, -0.65), 40)),
                       (10.6, lk((7.9, 1.2, 3.3), (0.0, 0.3, -0.65), 40)),
                       (12.0, lk((-1.2, 3.0, 11.0), (-1.7, 0.0, 0.0), 40)),
                       (D, lk((-1.8, 3.2, 11.4), (-2.1, 0.1, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 40)
    ang = rotor_angle(u)
    spd = seg(u, 1.0, 2.6)
    X = T((0, 0, 0))
    G.draw_generator(m, X, ang, glow_coil=spd * (0.5 + 0.5 * math.sin(ang * 2) ** 2))
    m.draw(tube_along(WIRE, 0.03, 8), color=G.C_COPPER, metal=0.7)
    bulb = np.array([0.0, 1.05, -1.6])
    m.draw(sphere_mesh(0.22, 20), xform=T(bulb), color=tuple(G.mix((0.8, 0.82, 0.86), (1.6, 1.35, 0.7), spd)),
           glow=1.0 * spd, alpha=0.85)
    m.draw(cylinder_mesh(0.1, 0.16, 16), xform=T(bulb + (0, 0.25, 0)), color=(0.6, 0.6, 0.62), metal=0.6)
    # trục + tua bin (hiện khi máy quay ra xa)
    kt = seg(u, 10.6, 11.6)
    if kt > 0:
        m.draw(cylinder_mesh(0.08, -TUR_X - 0.3, 16), xform=T(((TUR_X - 0.3) / 2 + 0.15, 0, 0)) @ Rz(math.pi / 2),
               color=(0.7, 0.72, 0.76), metal=0.8, alpha=kt)
        wind = seg(u, 17.0, 17.4)
        if wind < 1:
            G.draw_turbine(m, T((TUR_X, 0, 0)), ang, a=kt * (1 - wind))
        if wind > 0:
            m.draw(G.blade3_mesh(), xform=T((TUR_X, 0, 0)) @ Rx(ang * 0.7) @ Ry(math.pi / 2), color=(0.92, 0.94, 0.96),
                   metal=0.3, alpha=wind)
        # lò hơi (chỉ ở pha hơi nước)
        kb = seg(u, 13.0, 13.4) * (1 - seg(u, 16.8, 17.2))
        if kb > 0:
            m.draw(box_mesh((1.0, 1.3, 1.0), 0.06), xform=T((-4.4, 0.0, 0.0)), color=(0.45, 0.42, 0.40), metal=0.3,
                   alpha=kb)
            m.draw(tube_along(np.array([(-3.9, 0.4, 0), (-3.6, 0.4, 0), (-3.3, 0.0, 0)]), 0.12, 10),
                   color=(0.6, 0.6, 0.62), metal=0.6, alpha=kb)
    G.flush(img, m, s3)
    # dòng điện chạy trong dây tới bóng đèn
    if spd > 0:
        for j in range(8):
            p = G.along(WIRE, (u * 0.6 * spd + j / 8))
            s3.sphere(p, 0.035, G.C_ELEC, a=spd)
        s3.glow(add, bulb, 1.4 * spd, (0.6 * spd, 0.5 * spd, 0.25 * spd))
    # động lực làm quay tua bin
    if kt > 0:
        ph_w = seg(u, 11.3, 11.7) * (1 - seg(u, 12.9, 13.2))
        ph_s = seg(u, 13.1, 13.5) * (1 - seg(u, 16.8, 17.1))
        ph_a = seg(u, 17.1, 17.5)
        for i in range(36):
            r = 0.2 + 0.6 * G.hsh(i, 3)
            th = 6.283 * G.hsh(i, 4)
            f = (u * 0.9 + G.hsh(i, 5)) % 1.0
            x = -4.0 + 2.0 * f
            p = (x, r * math.cos(th + f * 2), r * math.sin(th + f * 2))
            if ph_w > 0:
                s3.sphere(p, 0.05, G.C_HYDRO, a=ph_w * (1 - f) * 0.9)
            if ph_s > 0:
                s3.sphere(p, 0.07 + 0.08 * f, (0.95, 0.95, 0.97), a=ph_s * (1 - f) * 0.55)
            if ph_a > 0 and i % 2 == 0:
                s3.line(p, (x + 0.5, p[1], p[2]), G.C_WIND, px=3, a=ph_a * (1 - f) * 0.8)
        if ph_s > 0:
            fl = 0.8 + 0.2 * math.sin(u * 13)
            s3.glow(add, (-4.4, -0.75, 0.0), 1.2, (0.8 * ph_s * fl, 0.35 * ph_s * fl, 0.08 * ph_s))
    wipe(img, ribbon("EVERY PLANT SPINS A GENERATOR", 44), CX, TOP, u, 3.2, 10.6)
    G.chip_at(img, cam, (0.0, 0.0, 0.0), "SPINNING MAGNET", u, 6.3, 10.4, dy=0, dx=0, fg=G.T_HOT, size=38)
    G.chip_at(img, cam, (0.0, -1.0, 0.0), "COPPER COIL", u, 7.2, 10.4, dy=110, fg=G.T_GAS, size=38)
    G.chip_at(img, cam, bulb, "ELECTRICITY", u, 8.6, 10.4, dy=-120, fg=G.T_ELEC, size=38)
    wipe(img, ribbon("WHAT SPINS IT?", 56, color=(40, 90, 170)), CX, TOP, u, 11.0)
    pop_in(img, chip("WATER · HYDROPOWER", 46, fg=G.T_HYDRO), CX, LOW, u, 11.4, 13.0)
    pop_in(img, chip("STEAM / HOT GAS", 46, fg=G.T_GAS), CX, LOW - 90, u, 13.2, 16.9)
    pop_in(img, chip("COAL · GAS · BIOMASS · WASTE", 36, fg=G.T_COAL), CX, LOW, u, 13.6, 16.9)
    pop_in(img, chip("WIND", 50, fg=G.T_WIND), CX, LOW, u, 17.2)
    return None


# =====================================================================  KHUNG 3 — điện Việt Nam từ đâu
BARS = (  # %, nhãn, màu khối, màu chữ, thời điểm
    (46.2, "COAL 46%", G.C_COAL, G.T_COAL, 3.0),
    (32.6, "HYDRO 33%", G.C_HYDRO, G.T_HYDRO, 6.0),
    (12.1, "SOLAR, WIND & OTHER RENEWABLES 12%", G.C_SUN, G.T_SUN, 8.4),
    (6.2, "GAS 6%", G.C_GAS, G.T_GAS, 12.0),
    (2.7, "IMPORTS 3%", G.C_IMPORT, G.T_IMPORT, 14.0),
)
NUC_T = 16.6
BX0, LK, ROW0, ROWD, BT = -1.15, 0.05, 3.3, 0.72, 0.34


def row_y(k):
    return ROW0 - ROWD * k


def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 2.5, 10.4), (-0.15, 1.95, 0.0), 40)),
                       (D, lk((0.5, 2.7, 10.0), (-0.1, 1.9, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 45)
    m.draw(box_mesh((0.06, 4.6, 0.5), 0.0), xform=T((BX0 - 0.03, 1.45, 0)), color=(0.6, 0.62, 0.7), metal=0.4)
    ends = []
    for k, (pct, lab, col, tc, t0) in enumerate(BARS):
        L = pct * LK * out_cubic(seg(u, t0, t0 + 1.1))
        y = row_y(k)
        ends.append(L)
        if L > 0.002:
            m.draw(box_mesh((1.0, BT, BT), 0.03), xform=T((BX0 + L / 2, y, 0)) @ S((L, 1, 1)), color=col, metal=0.25,
                   glow=0.15)
    ic = [seg(u, t0 - 0.2, t0 + 0.3) for (_, _, _, _, t0) in BARS]
    IX = BX0 - 0.45
    if ic[0] > 0:
        m.draw(G.icon_coal(), xform=T((IX, row_y(0) - 0.2, 0)) @ S(0.75), color=(0.42, 0.42, 0.46), metal=0.3, alpha=ic[0])
    if ic[1] > 0:
        m.draw(G.icon_dam(), xform=T((IX, row_y(1) - 0.2, 0)) @ S(0.8), color=(0.7, 0.72, 0.75), metal=0.2, alpha=ic[1])
        m.draw(box_mesh((0.45, 0.22, 0.25), 0.0), xform=T((IX, row_y(1) - 0.08, -0.22)), color=G.C_WATER, metal=0.6,
               alpha=0.85 * ic[1])
    if ic[2] > 0:
        G.draw_panel(m, T((IX - 0.05, row_y(2) - 0.08, 0.1)) @ Rx(0.6) @ S(0.3), a=ic[2], glint=0.3)
        m.draw(G.blade3_mesh(), xform=T((IX + 0.2, row_y(2) + 0.12, -0.05)) @ Rz(u * 2.0) @ S(0.16),
               color=(0.95, 0.96, 0.98), alpha=ic[2])
    if ic[3] > 0:
        fl = 1 + 0.12 * math.sin(u * 11)
        m.draw(sphere_mesh(0.11, 16), xform=T((IX, row_y(3), 0)) @ S((1, 1.6 * fl, 1)), color=(1.4, 0.7, 0.25),
               glow=1.0, alpha=ic[3])
    if ic[4] > 0:
        m.draw(G.icon_pylon(), xform=T((IX, row_y(4) - 0.25, 0)) @ S(0.7), color=(0.80, 0.75, 0.95), metal=0.5,
               alpha=ic[4])
    kn = seg(u, NUC_T, NUC_T + 0.6)
    yn = row_y(5)
    if kn > 0:
        m.draw(box_mesh((0.9, BT, BT), 0.0), xform=T((BX0 + 0.45, yn, 0)), color=(0.8, 0.85, 0.95), wire=True,
               alpha=0.6 * kn)
        m.draw(G.atom_mesh(), xform=T((IX, yn, 0.0)) @ Ry(u * 0.8) @ S(0.7), color=(0.6, 0.9, 0.7), glow=0.3, alpha=kn)
    G.flush(img, m, s3)
    if ic[0] > 0:                                   # khói than
        for i in range(6):
            f = (u * 0.35 + i / 6) % 1.0
            s3.sphere((IX + 0.12 + 0.06 * math.sin(i + u), row_y(0) + 0.25 + 0.6 * f, 0.0), 0.04 + 0.08 * f,
                      (0.55, 0.55, 0.58), a=0.5 * (1 - f) * ic[0])
    if ic[3] > 0:
        s3.glow(add, (IX, row_y(3), 0), 0.6, (0.5 * ic[3], 0.22 * ic[3], 0.05 * ic[3]))

    wipe(img, ribbon("VIETNAM'S POWER · JAN–OCT 2025", 46), CX, TOP, u, 0.3)
    pop_in(img, chip("SOURCE: EVN", 32, fg=G.T_INK), CX, LOW + 20, u, 1.0)
    for k, (pct, lab, col, tc, t0) in enumerate(BARS):
        G.chip_at(img, cam, (BX0 + 0.9, row_y(k) + BT / 2, 0.0), lab, u, t0 + 0.3, dy=-38, fg=tc, size=36, ymin=420)
    G.chip_at(img, cam, (BX0 + 0.9, yn + BT / 2, 0.0), "NUCLEAR: NOT YET", u, NUC_T + 0.3, dy=-38, fg=(40, 130, 80),
              size=36)
    return impact_shake(u, 3.0, 2.5)
