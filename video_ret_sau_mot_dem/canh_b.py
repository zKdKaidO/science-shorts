"""Khung 5–7: khí lạnh luồn xuống như cái nêm (frông lạnh) · đổi cả khối khí sau một đêm · El Niño và rét 1/2016."""

import math

import numpy as np

from core.engine import add_glow, planet
from core.hoat_hinh import in_out_cubic, in_out_sine, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, pop_in, ribbon, wipe
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh
import the_gioi as G
from the_gioi import T, S, Ry, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 5 — nêm khí lạnh, frông lạnh
WL, WH = 4.0, 1.8


def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 2.0, 9.6), (0.0, 1.55, 0.0), 40)),
                       (10.8, lk((0.3, 2.1, 9.4), (0.1, 1.55, 0.0), 40)),
                       (D, lk((2.6, 2.6, 8.6), (0.3, 1.45, 0.0), 40))])
    m, s3 = G.scene(cam, 6, 40)
    m.draw(box_mesh((14.0, 0.2, 3.0), 0.0), xform=T((0, -0.1, 0)), color=G.C_LAND, metal=0.05)
    xf = -1.2 + 2.6 * in_out_sine(seg(u, 0.4, 9.0))           # mũi nêm
    # khí ấm phía trước (nền mờ)
    # nêm khí lạnh
    m.draw(G.wedge_mesh(WL, WH, 2.0), xform=T((xf, 0.0, 0.0)), color=tuple(G.C_COLD), glow=0.35, alpha=0.6)

    def wedge_top(x):
        q = min(1.0, max(0.0, (xf - x) / WL))
        return 0.12 + q * (WH - 0.12)

    # hạt khí ấm: chạy về phía frông rồi bị nâng dọc mặt nêm; lên cao thì ngưng tụ (trắng)
    for i in range(70):
        ph = (G.hsh(i, 31) + u * 0.16) % 1.0
        h0 = 0.15 + 0.7 * G.hsh(i, 32)
        z = (G.hsh(i, 33) - 0.5) * 1.6
        if ph < 0.5:
            x = xf + 0.2 + 2.6 * (1 - 2 * ph)
            y = h0
        else:
            q = (ph - 0.5) * 2
            x = xf - WL * 0.85 * q
            y = wedge_top(x) + h0 + 1.2 * q
        kc = seg(y, 2.0, 2.6) * seg(u, 5.0, 6.0)
        col = G.mix(G.C_WARM, (1.0, 1.0, 1.0), kc)
        s3.sphere((x, y, z), 0.045, tuple(np.minimum(col, 1.0)), a=0.85)
    # mây và mưa phía trên frông
    kcl = out_cubic(seg(u, 8.4, 10.2))
    G.draw_cloud(m, (xf - 0.9, 2.75, -0.3), 1.1 * kcl, seed=3)
    G.draw_cloud(m, (xf - 2.0, 3.05, -0.6), 0.9 * kcl, seed=6)
    G.flush(img, m, s3)
    kr = seg(u, 9.6, 10.4)
    if kr > 0:
        s3r = G.scene(cam, 6, 40)[1]
        for i in range(36):
            x = xf - 0.3 - 2.2 * G.hsh(i, 41)
            z = (G.hsh(i, 42) - 0.5) * 1.2
            y = 2.45 - ((u * 2.2 + G.hsh(i, 43)) % 1.0) * 2.3
            if y > wedge_top(x):
                s3r.line((x, y, z), (x - 0.05, y - 0.2, z), (0.65, 0.8, 1.0), px=2, a=0.8 * kr)
        s3r.flush(img)
    kf = seg(u, 11.6, 12.2)
    if kf > 0:
        s3f = G.scene(cam, 6, 40)[1]
        s3f.line((xf, 0.12, 1.0), (xf - WL, WH, 1.0), (0.7, 0.95, 1.2), px=6, a=kf)
        s3f.glow(add, (xf, 0.15, 1.0), 0.4, (0.15 * kf, 0.3 * kf, 0.45 * kf))
        s3f.flush(img)
    pop_in(img, chip("COLD AIR RETURNS", 42, fg=G.T_COLD), CX, TOP, u, 0.5, 3.2)
    G.chip_at(img, cam, (xf - 2.6, 0.6, 1.0), "COLD AIR = DENSER", u, 3.4, 11.4, dy=60, fg=G.T_COLD, size=40)
    G.chip_at(img, cam, (xf - 1.0, 2.0, 0.0), "WARM AIR FORCED UP", u, 6.4, 11.4, dx=60, dy=-40, fg=G.T_WARM,
              size=40, ymin=330)
    wipe(img, ribbon("COLD FRONT", 64, color=(40, 90, 170)), CX, TOP, u, 12.0)
    return impact_shake(u, 12.0, 4.0)


# =====================================================================  KHUNG 6 — đổi cả khối khí
def khung6(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 8.6, 6.8), (0.0, 0.0, -0.2), 38)),
                       (D, lk((-0.4, 8.0, 6.6), (0.0, 0.0, -0.1), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    k = in_out_cubic(seg(u, 3.0, 8.4))
    G.draw_airmass(m, s3, (-4.6 * k, 0.9, 4.6 * k), (2.7, 0.45, 2.7), G.C_WARM, u, a=1 - 0.7 * k, n=55, seed=7)
    G.draw_airmass(m, s3, (4.6 * (1 - k), 0.9, -4.6 * (1 - k)), (2.7, 0.45, 2.7), G.C_COLD, u,
                   a=min(1.0, 0.3 + k), n=55, seed=1)
    # gió: hướng tây nam → đông bắc (khí ấm) xoay thành đông bắc → tây nam (gió mùa đông bắc)
    kw = in_out_cubic(seg(u, 6.6, 8.2))
    ang = math.radians(-45 + 180 * kw)                     # hướng thổi trong mặt phẳng x–z
    d = np.array([math.cos(ang), 0.0, -math.sin(ang)]) * 0.55
    col = tuple(G.mix(G.C_WARM, G.C_COLD, kw))
    for i in range(3):
        for j in range(3):
            c = np.array([-1.4 + 1.4 * i, 1.55, -1.3 + 1.3 * j])
            m.draw(arrow3d(tuple(c - d), tuple(c + d), 0.045, 0.22, 0.12), color=col, glow=0.45, alpha=0.9)
    # nhiệt kế góc tây nam: 34 → 18 °C
    tc = 34 - 16 * in_out_cubic(seg(u, 8.8, 11.0))
    G.draw_thermo(m, T((-1.95, 0.05, 1.85)) @ S(0.9), G.thermo_level(tc),
                  G.mix(G.C_HOT, G.C_COLD, seg(u, 8.8, 11.0)))
    G.flush(img, m, s3)
    wipe(img, ribbon("DEC 9 · 9 PM", 54, color=(200, 80, 30)), CX, TOP, u, 0.3, 5.6)
    wipe(img, ribbon("DEC 10 · 6 AM", 54, color=(40, 90, 170)), CX, TOP, u, 5.9)
    pop_in(img, chip("WHOLE AIR MASS REPLACED", 42, fg=G.T_INK), CX, LOW, u, 3.0, 8.4)
    G.chip_at(img, cam, (1.4, 1.6, -1.3), "NORTHEAST WIND", u, 7.0, 8.6, dy=-80, fg=G.T_COLD, size=40)
    pop_in(img, chip("HANOI · DEC 7 HIGH: 34 °C", 38, fg=G.T_HOT), CX, LOW - 110, u, 8.8)
    pop_in(img, chip("DEC 10 LOW (FORECAST): 17–19 °C", 38, fg=G.T_COLD), CX, LOW, u, 9.8)
    return None


# =====================================================================  KHUNG 7 — El Niño, nhưng đừng cất áo ấm
def khung7(img, add, u, D):
    kp = 1 - in_out_cubic(seg(u, 6.2, 7.0))          # địa cầu
    if kp > 0.01:
        R = 330 * (1 + 0.04 * u)
        planet(img, CX, 920, R, spin=0.6 + 0.04 * u, a=kp)
        ke = seg(u, 1.0, 2.2) * kp * (0.75 + 0.25 * math.sin(u * 3))
        for i in range(7):
            x = CX - 260 + 85 * i
            add_glow(add, x, 935 + 8 * math.sin(i), 150, (0.45 * ke, 0.18 * ke, 0.04 * ke))
        pop_in(img, chip("PACIFIC OCEAN", 38, fg=G.T_INK), CX, 520, u, 0.6, 6.0, a=kp)
        pop_in(img, chip("EL NIÑO: A WARMER WINTER", 42, fg=G.T_WARM), CX, 1330, u, 3.0, 6.0, a=kp)
    if u > 6.2:
        ka = in_out_cubic(seg(u, 6.2, 7.0))
        cam = cam_path(u, [(6.2, lk((0.2, 1.4, 7.0), (0.2, 1.0, -0.8), 40)),
                           (D, lk((1.4, 2.1, 5.9), (0.3, 1.0, -0.8), 40))])
        m, s3 = G.scene(cam, 6, 40)
        frost = in_out_cubic(seg(u, 10.2, 12.8))
        m.draw(box_mesh((12.0, 0.1, 8.0), 0.0), xform=T((0, -0.05, -1.0)),
               color=tuple(G.mix((0.30, 0.36, 0.28), (0.85, 0.88, 0.95), frost)), metal=0.1, alpha=ka)
        G.draw_peaks(m, frost, a=ka)
        G.draw_thermo(m, T((2.0, 0.0, 0.9)) @ S(0.8), 0.12, G.C_COLD, a=seg(u, 8.4, 9.0))
        if u > 11.0:
            ks = seg(u, 11.0, 12.0)
            for i in range(90):
                x = (G.hsh(i, 51) - 0.5) * 6
                z = -3.0 + 4.5 * G.hsh(i, 52)
                y = 4.0 - ((u * 0.35 + G.hsh(i, 53)) % 1.0) * 4.0
                x += 0.15 * math.sin(u * 1.3 + i)
                s3.sphere((x, y, z), 0.03, (1.0, 1.0, 1.0), a=0.85 * ks)
        G.flush(img, m, s3)
        pop_in(img, chip("WARM WINTER… STILL COLD SNAPS", 40, fg=G.T_INK), CX, LOW, u, 7.4, 10.4)
        pop_in(img, chip("JAN 2016: FROST & SNOW", 42, fg=G.T_COLD), CX, LOW, u, 12.0)
        wipe(img, ribbon("DON'T PUT YOUR COAT AWAY", 54, color=(40, 90, 170)), CX, TOP, u, 15.3)
    return None
