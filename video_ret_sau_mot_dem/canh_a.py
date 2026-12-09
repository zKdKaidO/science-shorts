"""Khung 1–4: móc 34 °C giữa đông · giằng co hai khối khí · khí chìm xuống bị nén nóng lên · trời quang, đêm vẫn ấm.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import add_glow, circle
from core.hoat_hinh import in_out_cubic, in_out_sine, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, note, pop_in, ribbon, wipe, zigzag
from core.typography import count
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh
import the_gioi as G
from the_gioi import T, S, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 1 — 34 °C giữa tháng 12
TH1 = (-1.35, 0.25, 1.75)


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((-0.25, 1.45, 5.9), (-1.2, 1.0, 1.75), 34)),
                       (3.4, lk((-0.15, 1.55, 5.7), (-1.15, 0.95, 1.7), 34)),
                       (5.2, lk((0.0, 7.4, 7.4), (0.0, 0.0, 0.1), 38)),
                       (D, lk((0.35, 7.0, 7.2), (0.05, 0.0, 0.0), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    # nhiệt kế: 22 → 34 °C, rồi tụt khi khí lạnh tràn về
    tc = 22 + 12 * out_cubic(seg(u, 0.6, 3.0)) - 16 * in_out_cubic(seg(u, 8.6, 10.8))
    kc = seg(u, 8.6, 10.8)
    G.draw_thermo(m, T(TH1), G.thermo_level(tc), G.mix(G.C_HOT, G.C_COLD, kc))
    # khí lạnh tràn từ phía bắc
    kf = in_out_sine(seg(u, 8.0, 11.0))
    if kf > 0:
        G.draw_airmass(m, s3, (0.0, 0.9, -5.0 + 4.6 * kf), (3.0, 0.8, 2.4), G.C_COLD, u, a=min(1.0, kf * 2),
                       n=50, seed=3)
    G.flush(img, m, s3)

    # các trạm phá kỷ lục bật đỏ, rồi chuyển xanh khi khí lạnh tới
    if u > 4.8:
        for i, p in enumerate(G.stations()):
            t0 = 4.8 + 0.07 * i
            k = out_back(seg(u, t0, t0 + 0.3))
            if k <= 0:
                continue
            x, y, z = cam.p(p)
            if z <= 0:
                continue
            col = G.mix((1.0, 0.25, 0.18), (0.45, 0.75, 1.0), seg(u, 8.8 + 0.04 * i, 9.4 + 0.04 * i))
            circle(img, (x, y), 11 * k, tuple(col))
            ph = (u * 0.9 + G.hsh(i, 9)) % 1.0
            circle(img, (x, y), 14 + 26 * ph, tuple(col), width=3, a=(1 - ph) * 0.8)
            add_glow(add, x, y, 70, tuple(col * 0.25))
    if u < 4.8:
        x, y, z = cam.p((TH1[0] + 0.45, TH1[1] + 1.2, TH1[2]))
        count(img, 22, 34, min(x + 170, 880), y, u, 0.6, dur=2.4, unit="°C", t1=4.4)
    pop_in(img, note("DECEMBER", 64, w=380, h=230, angle=-0.05), 780, 760, u, 0.5, 4.4)
    wipe(img, ribbon("34 °C IN DECEMBER?", 60), CX, TOP, u, 0.3, 8.0)
    pop_in(img, chip("42 STATIONS · RECORD HEAT (DEC 6)", 40, fg=G.T_HOT), CX, LOW, u, 5.6, 8.2)
    wipe(img, zigzag("THEN…", "ONE NIGHT LATER", 60, 52), CX, TOP + 40, u, 8.4, 10.6)
    pop_in(img, ribbon("WHAT DID THE AIR DO?", 56, color=(40, 90, 170)), CX, TOP, u, 10.8)
    return None


# =====================================================================  KHUNG 2 — giằng co hai khối khí
def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 9.6, 7.4), (0.0, 0.0, -0.6), 38)),
                       (D, lk((0.5, 8.2, 6.6), (0.0, 0.0, -0.3), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    ki = out_cubic(seg(u, 0.3, 2.2))
    kw = in_out_cubic(seg(u, 9.6, 12.5))          # khối lạnh yếu đi, lùi về bắc
    kg = in_out_cubic(seg(u, 11.0, 14.5))         # khí ấm tràn về
    cold_c = np.array([0.0, 1.1, -4.6 + 2.6 * ki - 1.0 * kw])
    cold_s = np.array([2.9, 0.9, 1.6]) * (1 - 0.25 * kw)
    warm_c = np.array([-4.6 + 2.9 * ki + 1.6 * kg, 0.85, 3.0 - 1.4 * ki - 1.0 * kg])
    warm_s = np.array([1.9, 0.7, 1.5]) * (1 + 0.35 * kg)
    G.draw_airmass(m, s3, cold_c, cold_s, G.C_COLD * (1 + 0.25 * seg(u, 3.4, 4.0) * (1 - kw)), u, a=ki, n=55,
                   seed=1)
    G.draw_airmass(m, s3, warm_c, warm_s, G.C_WARM * (1 + 0.2 * seg(u, 6.6, 7.2)), u, a=ki, n=45, seed=7)
    # mũi tên gió lạnh từ phía bắc, co lại khi yếu đi
    ka = seg(u, 3.6, 4.4)
    if ka > 0:
        end = -1.6 - 1.3 * kw
        m.draw(arrow3d((0.0, 1.6, -4.3), (0.0, 1.6, end), 0.07, 0.35, 0.18), color=tuple(G.C_COLD), glow=0.5,
               alpha=ka)
    # vùng áp thấp phía tây: xoáy hút khí ấm
    kl = seg(u, 10.0, 10.8)
    if kl > 0:
        c = np.array([-1.75, 0.75, 0.55])
        for arm in range(3):
            pts = []
            for j in range(40):
                r = 0.08 + 0.75 * j / 39
                th = -u * 1.6 + arm * 2.094 + j * 0.16
                pts.append(c + (r * math.cos(th), 0.02 * j / 39, r * math.sin(th)))
            s3.strip(np.array(pts), (1.0, 0.45, 0.25), px=5, a=kl * 0.9)
        s3.glow(add, c, 0.5, (0.4 * kl, 0.12 * kl, 0.05 * kl))
    kr = seg(u, 11.6, 12.4)
    if kr > 0:
        for i, (p0, p1) in enumerate((((-1.4, 1.2, 1.4), (0.5, 1.2, -0.4)), ((-1.0, 1.0, 2.0), (1.0, 1.0, 0.4)))):
            q = out_cubic(seg(u, 11.6 + 0.3 * i, 12.6 + 0.3 * i))
            p1 = np.asarray(p0) + (np.asarray(p1) - np.asarray(p0)) * max(q, 0.05)
            m.draw(arrow3d(p0, p1, 0.06, 0.3, 0.16), color=tuple(G.C_WARM), glow=0.5, alpha=kr)
    G.flush(img, m, s3)
    wipe(img, ribbon("TUG OF WAR", 60), CX, TOP, u, 0.4, 14.6)
    G.chip_at(img, cam, cold_c + (0, 0.6, 0), "COLD, DRY AIR · SIBERIA", u, 3.6, 9.4, dy=-60, fg=G.T_COLD,
              ymin=470)
    G.chip_at(img, cam, warm_c + (0, 0.5, 0), "WARM AIR", u, 6.6, 10.2, dy=-60, fg=G.T_WARM)
    G.chip_at(img, cam, (-1.75, 0.8, 0.55), "LOW PRESSURE", u, 10.3, dy=110, fg=G.T_HOT, size=38)
    pop_in(img, chip("THIS TIME: THE COLD AIR IS WEAK", 38, fg=G.T_INK), CX, LOW, u, 9.6)
    return None


# =====================================================================  KHUNG 3 — khí chìm xuống bị nén, nóng lên
KM = 1.1                                      # đơn vị cảnh mỗi km


def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.55, 2.2, 7.4), (0.35, 2.05, 0.0), 40)),
                       (9.5, lk((0.75, 1.9, 7.2), (0.35, 1.85, 0.0), 40)),
                       (D, lk((0.9, 2.0, 7.8), (0.4, 1.85, 0.0), 40))])
    m, s3 = G.scene(cam, 5, 30)
    m.draw(box_mesh((9.0, 0.2, 3.0), 0.0), xform=T((0, -0.1, 0)), color=G.C_LAND, metal=0.05)
    # trục độ cao
    for km in range(4):
        y = km * KM
        s3.line((-1.25, y, 0), (-0.95, y, 0), (0.75, 0.8, 0.9), px=3)
    s3.line((-1.1, 0, 0), (-1.1, 3.3, 0), (0.6, 0.65, 0.75), px=2)
    # bó khí chìm từ 3 km xuống ~0,7 km
    kd = in_out_sine(seg(u, 0.8, 10.0))
    alt = 3.0 - 2.35 * kd                       # km
    p = np.array([0.35, alt * KM, 0.0])
    r = 0.5 - 0.13 * kd
    col = G.mix(G.C_COLD * 0.9 + 0.1, G.C_HOT, kd)
    G.draw_airmass(m, s3, p, (r, r * 1.05, r), col, u, n=34, speed=1 + 4 * kd, seed=4, glow=0.45)
    # mũi tên áp suất ép vào bốn phía, dài dần khi xuống thấp
    kp = seg(u, 3.4, 4.2)
    if kp > 0:
        L = 0.18 + 0.4 * kd
        for j in range(6):
            th = j * math.pi / 3 + 0.3
            d = np.array([math.cos(th), math.sin(th), 0.0])
            a0 = p + d * (r + 0.1 + L)
            a1 = p + d * (r + 0.06)
            m.draw(arrow3d(tuple(a0), tuple(a1), 0.03, 0.12, 0.07), color=(0.9, 0.92, 1.0), glow=0.3,
                   alpha=kp * 0.9)
    # mây tan dần
    kcl = seg(u, 10.4, 13.0)
    G.draw_cloud(m, (1.65, 2.95, -0.6), 0.9 - 0.5 * kcl, seed=2, a=1 - kcl)
    G.draw_cloud(m, (2.35, 3.35, -1.4), 0.75 - 0.45 * kcl, seed=5, a=1 - kcl)
    G.flush(img, m, s3)
    for km in range(4):
        G.chip_at(img, cam, (-1.3, km * KM, 0), "%d km" % km, u, 0.4 + 0.1 * km, dx=-40, dy=0, size=32,
                  ymin=300, ymax=1700)
    if u > 1.0:
        dT = int(round(10 * (3.0 - alt)))
        G.chip_at(img, cam, p - (r + 0.1, 0, 0), "+%d °C" % dT, u, 1.0, dx=-110, dy=0, fg=G.T_HOT if dT else G.T_INK,
                  size=40, ymin=300, ymax=1500)
    wipe(img, ribbon("SINKING AIR WARMS UP", 56), CX, TOP, u, 0.3, 7.2)
    G.chip_at(img, cam, p + (0, -r, 0), "SQUEEZED", u, 4.0, 9.6, dy=70, fg=G.T_INK, size=38, ymax=1500)
    pop_in(img, formula_card("ΔT ≈ 9.8 °C / km", 56, "dry air, sinking"), CX, TOP + 30, u, 7.6)
    G.chip_at(img, cam, (1.65, 2.95, -0.6), "CLOUDS EVAPORATE", u, 10.8, dy=-140, fg=G.T_COLD, size=38)
    return None


# =====================================================================  KHUNG 4 — trời quang, đêm vẫn ấm
def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 1.0, 5.4), (0.0, 2.0, -2.0), 42)),
                       (5.2, lk((0.1, 1.1, 5.2), (0.0, 1.9, -2.0), 42)),
                       (7.2, lk((0.0, 2.8, 5.2), (0.0, 1.3, -1.6), 42)),
                       (D, lk((-0.3, 2.9, 5.0), (0.0, 1.3, -1.6), 42))])
    m, s3 = G.scene(cam, 6, 40)
    kn = in_out_cubic(seg(u, 5.0, 6.8))         # ngày → đêm
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((16.0, 11.0, 0.1), 0.0), xform=T((0, 4.0, -6.5)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((12.0, 0.05, 10.0), 0.0), xform=T((0, -0.025, -1.5)),
           color=tuple(G.mix((0.55, 0.53, 0.5), (0.12, 0.12, 0.15), kn)), metal=0.2)
    m.draw(G.city_mesh(), color=tuple(G.mix((0.80, 0.76, 0.70), (0.22, 0.22, 0.30), kn)), metal=0.15)
    if kn > 0.01:
        m.draw(G.stars_mesh(), color=(1.2, 1.2, 1.25), glow=1.0, alpha=kn * (0.75 + 0.25 * math.sin(u * 2.5)))
        m.draw(G.windows_mesh(), color=(1.3, 0.95, 0.5), glow=1.0, alpha=kn)
    # lớp khí ấm phủ trên mái nhà ban đêm
    kb = seg(u, 6.4, 7.8)
    if kb > 0:
        G.draw_airmass(m, s3, (0, 2.6, -1.8), (3.6, 0.55, 2.6), G.C_WARM, u, a=kb, n=50, seed=11, glow=0.5)
    G.flush(img, m, s3)
    sun = np.array([1.4, 4.6, -6.0])
    if kn < 1:                                  # nắng: hào quang + chùm tia (lớp cộng sáng)
        a = 1 - kn
        s3.glow(add, sun, 2.2, (1.0 * a, 0.85 * a, 0.5 * a))
        kbeam = seg(u, 1.2, 2.2) * a
        for i in range(5):
            gp = np.array([-1.6 + 0.8 * i, 0.0, -0.2 - 0.6 * G.hsh(i, 3)])
            s3.beam(add, sun, gp, 0.08, (0.35 * kbeam, 0.28 * kbeam, 0.12 * kbeam))
            s3.glow(add, gp, 0.35, (0.3 * kbeam, 0.22 * kbeam, 0.08 * kbeam))
    pop_in(img, chip("NOON", 40, fg=G.T_WARM), 880, TOP + 150, u, 0.4, 5.0)
    pop_in(img, chip("NIGHT", 40, fg=G.T_COLD), 880, TOP + 150, u, 6.2)
    wipe(img, ribbon("CLEAR SKY = MORE SUNSHINE", 54), CX, TOP, u, 1.8, 5.0)
    if u > 7.9:
        tn = int(round(34 - 10 * out_cubic(seg(u, 8.0, 10.0))))
        pop_in(img, chip("%d °C AT NIGHT" % tn, 60, fg=G.T_WARM), CX, 1250, u, 8.0)
    pop_in(img, chip("+4 TO 6 °C ABOVE NORMAL", 40, fg=G.T_HOT), CX, LOW, u, 10.9)
    return None
