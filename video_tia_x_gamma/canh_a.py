"""Khung 1–7: bàn tay 1895 · vị trí trên thang sóng · ống tia X · 99 % thành nhiệt · gamma từ hạt nhân ·
không mang điện, đi thẳng · tính chất chung.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math

import numpy as np

from core.engine import RECT, W, add_glow, circle, line as draw_line, seg
from core.hoat_hinh import in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, pop_in, ribbon, slam, wipe
from core.typography import count, line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh
from thu_vien_3d.hat_nhan import nucleus
from thu_vien_3d.y_khoa import atom, cell
import the_gioi as G
from the_gioi import T, S, Rz

TOP = ZONE_TOP + 30
FORM_Y = ZONE_TOP + 230
LOW = ZONE_LOW - 30

# bàn tay nằm sấp trên tấm phim (khung 1 và 8 dùng chung)
HAND_X = T((0.0, 0.30, 1.45)) @ G.R_FLAT @ S(1.9)
FILM_C, FILM_SIZE = np.array([0.0, -0.03, 0.15]), (3.3, 0.05, 5.0)


def film_hand(m, s3, add, skin_a, bone, image=0.0, film_dark=0.0, lift=0.0, hand_a=1.0):
    """Tấm phim + bàn tay. image: độ hiện ảnh xương trên phim; lift: nhấc tay lên (để lộ ảnh)."""
    fc = (0.30 * (1 - film_dark) + 0.03, 0.32 * (1 - film_dark) + 0.035, 0.36 * (1 - film_dark) + 0.05)
    m.draw(box_mesh(FILM_SIZE, 0.02), xform=T(FILM_C), color=fc, metal=0.2)
    if image > 0:
        m.draw(G.bones_mesh("flat"), xform=G.flatten(HAND_X), color=tuple(np.array(G.C_BONE) * image),
               glow=0.9 * image)
        m.draw(G.ring_mesh("flat"), xform=G.flatten(HAND_X, 0.014), color=(1.6, 1.6, 1.5), glow=image)
    if hand_a > 0.01:
        X = T((0.0, lift, 0.0)) @ HAND_X
        G.xray_hand(m, s3, add, X, skin_a=skin_a * hand_a, bone=bone * hand_a)


# =====================================================================  KHUNG 1 — bàn tay năm 1895
def khung1(img, add, u, D):
    # 0–1.6 và 8–D: thước sóng; 1.6–8.2: cảnh 3D bàn tay
    k3 = seg(u, 1.3, 1.9) * (1 - seg(u, 7.7, 8.3))
    ks = 1 - k3
    if k3 > 0:
        cam = cam_path(u, [(1.3, look_at((2.2, 3.6, 9.6), (0, 0.2, 0.4), 38)),
                           (3.6, look_at((3.0, 5.4, 8.6), (0, 0.0, 0.2), 38)),
                           (5.6, look_at((0.4, 8.2, 2.2), (0, 0.0, 0.3), 38, sy=40)),
                           (8.3, look_at((0.0, 8.6, 0.5), (0, 0.0, 0.3), 38, sy=40))])
        m, s3 = G.scene(cam, 4, 30)
        xr = seg(u, 3.0, 3.6)                                  # "chụp": da trong dần, xương sáng lên
        film_hand(m, s3, add, skin_a=1 - 0.72 * xr - 0.2 * seg(u, 5.6, 7.0), bone=xr,
                  image=seg(u, 5.8, 7.0), film_dark=seg(u, 5.6, 6.8))
        if 2.95 < u < 3.5:                                     # chớp sáng lúc chụp
            s3.glow(add, (0, 3.0, 0.3), 8.0, G.C_X * 0.9 * math.sin(math.pi * seg(u, 2.95, 3.5)))
        G.flush(img, m, s3)
        pop_in(img, chip("Röntgen · 1895", 46, fg=G.T_INK), CX, FORM_Y, u, 2.0, 7.5, a=k3)
        wipe(img, ribbon("THE FIRST X-RAY PHOTO", 52), CX, TOP, u, 3.4, 7.5, a=k3)
        G.chip_at(img, cam, G.apply(HAND_X, G.ring_center()), "ring", u, 6.2, 7.5, dx=170, dy=0, fg=G.T_INK,
                  size=38, a=k3)
        G.chip_at(img, cam, G.apply(HAND_X, (0.1, 0.45, 0)), "bones", u, 5.0, 7.5, dx=-290, dy=0, fg=G.T_INK,
                  size=38, a=k3, ymin=700)
    if ks > 0:
        late = u > 5
        light = None if not late else ("gamma" if u > 10.6 else "xray")
        mys = 1.0 if not late else 1 - seg(u, 8.4, 9.0)
        X = G.spectrum_bar(img, add, u, 70, 1010, 980, 70, light=light, a=ks, mystery=mys,
                           dim_old=1.0 if not late else 0.6, labels=True)
        xx, xg = X(-9.5), X(-12.2)
        pulse = 0.5 + 0.5 * math.sin(u * 6)
        if not late:
            add_glow(add, xx, 980, 170, G.C_X * 0.25 * pulse * ks)
            add_glow(add, xg, 980, 150, G.C_G * 0.25 * (1 - pulse) * ks)
            pop_in(img, chip("X-RAY ?", 40, fg=G.T_INK, angle=-3), 760, 800, u, 0.15, 1.3)
            pop_in(img, chip("GAMMA ?", 40, fg=G.T_INK, angle=3), 900, 700, u, 0.45, 1.3)
        else:
            pop_in(img, chip("X-RAY", 44, fg=G.T_X, angle=-3), 720, 800, u, 8.8, a=ks)
            pop_in(img, chip("GAMMA ?", 44, fg=G.T_G, angle=3), 880, 690, u, 10.6, a=ks)
            if u > 10.6:
                add_glow(add, xg, 980, 260 + 60 * pulse, G.C_G * 0.55 * seg(u, 10.6, 11.0))
            wipe(img, ribbon("END OF THE SPECTRUM", 50), CX, TOP, u, 8.6)
            line(img, "λ shorter →", 320, 1180, u, 9.2, None, style="h2", color=(200, 225, 255), a=ks)
    return impact_shake(u, 10.65, 4.0)


# =====================================================================  KHUNG 2 — vị trí trên thang sóng
def _atom2d(img, add, x, y, u, a, k=1.0):
    circle(img, (x, y), 9 * k, (1.0, 0.6, 0.3), a=a)
    for i, (rx, ry, rot) in enumerate(((60 * k, 22 * k, 0.0), (60 * k, 22 * k, 1.05), (60 * k, 22 * k, -1.05))):
        P = []
        for t in np.linspace(0, 2 * math.pi, 40):
            px, py = rx * math.cos(t), ry * math.sin(t)
            P.append((x + px * math.cos(rot) - py * math.sin(rot), y + px * math.sin(rot) + py * math.cos(rot)))
        for p, q in zip(P, P[1:]):
            draw_line(img, p, q, (0.45, 0.6, 0.95), 2, 0.7 * a)
        t = u * (2.0 + 0.4 * i) + i * 2
        px, py = rx * math.cos(t), ry * math.sin(t)
        ex, ey = x + px * math.cos(rot) - py * math.sin(rot), y + px * math.sin(rot) + py * math.cos(rot)
        circle(img, (ex, ey), 6, (0.4, 0.9, 1.2), a=a)
        add_glow(add, ex, ey, 26, (0.3 * a, 0.7 * a, 1.0 * a))


def khung2(img, add, u, D):
    ext = in_out_cubic(seg(u, 0.6, 2.4))
    log_r = G.LOG_R_OLD + (G.LOG_R - G.LOG_R_OLD) * ext
    light = "xray" if 3.0 < u < 8.2 else ("gamma" if u >= 8.2 else None)
    y = 1040
    X = G.spectrum_bar(img, add, u, 70, 1010, y, 74, light=light, ext=ext, log_r=log_r)
    # sợi sóng chạy dọc thước: bước sóng co dần, màu theo dải
    if u > 0.3:
        xs = np.linspace(70, 1010, 700)
        lg = G.LOG_L + (log_r - G.LOG_L) * (xs - 70) / 940
        lam = 5 + 250 * ((lg - log_r) / (G.LOG_L - log_r)) ** 2.0
        ph = np.r_[0, np.cumsum(2 * math.pi * np.diff(xs) / lam[1:])] - u * 7
        amp = 46 * np.minimum(1, (xs - 70) / 60)
        pts = list(zip(xs, y - 190 + amp * np.sin(ph)))
        ka = seg(u, 0.3, 1.0)
        for i in range(len(pts) - 1):
            draw_line(img, pts[i], pts[i + 1], G.band_color(lg[i]), 4, ka)
    xx, xg = X(-9.5), X(-12.3)
    if u > 3.6:                                                # nguyên tử so với bước sóng tia X
        ka = seg(u, 3.6, 4.1) * (1 - seg(u, 8.0, 8.4))
        _atom2d(img, add, xx - 20, 660, u, ka, k=1.8)
        pop_in(img, chip("≈ atom size", 36, fg=G.T_X), min(xx - 60, 860), 510, u, 4.0, 8.0)
    pop_in(img, chip("X-RAY · 10⁻¹¹ – 10⁻⁸ m", 42, fg=G.T_X), CX, 1250, u, 5.0)
    pop_in(img, chip("GAMMA · < 10⁻¹¹ m", 42, fg=G.T_G), CX, 1350, u, 8.4)
    if u > 8.4:
        add_glow(add, xg, y, 240, G.C_G * 0.35 * seg(u, 8.4, 8.9))
    wipe(img, ribbon("BEYOND ULTRAVIOLET", 54), CX, TOP, u, 0.2)
    # mũi tên: λ giảm, f và năng lượng tăng
    if u > 9.6:
        k = out_cubic(seg(u, 9.6, 10.6))
        x0, x1 = 120, 120 + 840 * k
        draw_line(img, (x0, 1440), (x1, 1440), (1.0, 0.75, 0.35), 6, 1.0)
        draw_line(img, (x1, 1440), (x1 - 22, 1424), (1.0, 0.75, 0.35), 6, k)
        draw_line(img, (x1, 1440), (x1 - 22, 1456), (1.0, 0.75, 0.35), 6, k)
        line(img, "λ ↓     f, energy ↑", CX, 1490, u, 9.9, None, style="label", color=(255, 205, 120))
    return None


# =====================================================================  KHUNG 3 — tia X sinh ra thế nào
def tube_cam(u, keys):
    return cam_path(u, keys)


def khung3(img, add, u, D):
    cam = tube_cam(u, [(0.0, look_at((4.5, 1.6, 13.5), (0, 0.0, 0), 38)),
                       (2.6, look_at((3.0, 1.2, 12.0), (0, 0.0, 0), 38)),
                       (4.6, look_at((2.0, 2.4, 6.0), (0, 1.1, 0), 38)),
                       (6.0, look_at((2.4, 1.8, 7.0), (0, 0.8, 0), 38)),
                       (9.2, look_at((3.2, 0.6, 10.5), (0.2, 0.0, 0), 38)),
                       (11.2, look_at((1.4, -0.2, 6.6), (0.9, -1.1, 0), 38)),
                       (D, look_at((0.6, -0.4, 6.3), (1.0, -1.2, 0), 38))])
    m, s3 = G.scene(cam, 5, 40)
    fil = seg(u, 3.0, 4.0)
    cloud = seg(u, 3.6, 4.6) * (1 - seg(u, 6.2, 6.8))
    stream = seg(u, 6.0, 6.8)
    G.xray_tube(m, s3, add, u, fil=fil, heat=0.25 * stream)
    G.electrons(m, s3, add, u, cloud=cloud, stream=stream, speed=0.8 + 0.6 * seg(u, 6.0, 8.0))
    G.xrays(s3, add, u, a=seg(u, 9.9, 10.6), t0=9.9)
    if 9.8 < u < 10.4:
        s3.glow(add, G.HIT, 2.5, np.array([1.4, 1.4, 1.6]) * math.sin(math.pi * seg(u, 9.8, 10.4)))
    G.flush(img, m, s3)
    wipe(img, ribbon("X-RAY TUBE", 56), CX, TOP, u, 0.3)
    pop_in(img, chip("vacuum", 38, fg=G.T_INK), CX, FORM_Y, u, 1.2, 2.9)
    G.chip_at(img, cam, (0, 2.2, 0), "cathode (−)", u, 3.1, 8.8, dx=-230, dy=0, fg=G.T_E, size=38)
    G.chip_at(img, cam, G.FIL + (0, -0.4, 0), "electrons", u, 4.6, 6.6, dx=230, dy=40, fg=G.T_E, size=38)
    G.chip_at(img, cam, (0, -1.8, 0), "anode (+) · tungsten", u, 8.0, 10.3, dx=-150, dy=150, fg=G.T_INK, size=38)
    if 6.0 <= u < 9.8:
        count(img, 0, 40, CX, 1300, u, 6.0, dur=1.6, unit="kV", color=(140, 220, 255), t1=9.4)
        pop_in(img, chip("tens of kV", 38, fg=G.T_E), CX, 1405, u, 6.6, 9.4)
    pop_in(img, chip("sudden braking → X-rays", 44, fg=G.T_X), CX, LOW, u, 10.6)
    return impact_shake(u, 9.9, 4.0)


# =====================================================================  KHUNG 4 — 99 % thành nhiệt
def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((3.6, 0.8, 8.4), (0.2, -0.6, 0), 38)),
                       (5.0, look_at((2.6, 1.2, 7.2), (0.2, -0.9, 0), 38)),
                       (8.2, look_at((3.4, 0.6, 9.6), (0.0, -0.4, 0), 38)),
                       (D, look_at((2.4, 3.6, 6.4), (-0.2, -1.1, 0), 38))])
    m, s3 = G.scene(cam, 5, 40)
    rot = seg(u, 9.8, 10.5)
    spin = 5.0 * max(0.0, u - 9.8) ** 1.2
    heat = seg(u, 0.4, 3.0) * (1 - 0.35 * rot)
    G.xray_tube(m, s3, add, u, fil=1.0, heat=heat, rotating=rot, spin=spin, oil=seg(u, 8.4, 9.2))
    G.electrons(m, s3, add, u, cloud=0.0, stream=1.0, speed=1.3, rotating=rot)
    G.xrays(s3, add, u, a=0.45, n=7, reach=3.0, rotating=rot)
    G.flush(img, m, s3)
    wipe(img, ribbon("WHERE DOES THE ENERGY GO?", 50), CX, TOP, u, 0.2, 8.0)
    # thanh chia năng lượng
    if 1.0 < u < 8.0:
        ka = seg(u, 1.0, 1.4) * (1 - seg(u, 7.6, 8.0))
        x0, x1, yb = 110, 970, 1330
        G.bar2d(img, x0, x1, yb, 46, 0.0, (0, 0, 0), a=ka)
        fx = seg(u, 1.4, 2.0)
        if fx > 0:
            img.put(RECT, x0 + 7, yb, 7 * fx, 20, tuple(np.minimum(G.C_X, 1)), ka, z=4)
        fh = out_cubic(seg(u, 3.4, 5.0))
        if fh > 0:
            xe = x0 + 16 + (x1 - x0 - 16) * fh
            img.put(RECT, (x0 + 16 + xe) / 2, yb, (xe - x0 - 16) / 2, 20, (1.0, 0.45, 0.10), ka, z=4)
        pop_in(img, chip("X-ray ~1 %", 40, fg=G.T_X), 250, 1230, u, 1.6, 7.6)
        pop_in(img, chip("heat ~99 %", 40, fg=G.T_HEAT), 760, 1230, u, 3.6, 7.6)
    G.chip_at(img, cam, G.TGT_C + (0.5, 0.0, 0), "high melting point", u, 5.6, 8.2, dx=0, dy=-260, fg=G.T_INK,
              size=38)
    pop_in(img, chip("oil cooling", 42, fg=G.T_HEAT), CX, 1330, u, 8.7, 10.2)
    pop_in(img, chip("rotating anode", 44, fg=G.T_INK), CX, LOW, u, 10.3)
    return None


# =====================================================================  KHUNG 5 — gamma đến từ hạt nhân
NUC_C = np.array([-0.3, 0.1, 0.0])


def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((1.5, 1.2, 13.0), (0.0, 0.2, 0), 38)),
                       (4.0, look_at((-0.5, 1.0, 11.5), (0.0, 0.2, 0), 38)),
                       (8.4, look_at((0.8, 0.6, 13.0), (0.5, 0.1, 0), 38)),
                       (D, look_at((1.8, 0.9, 14.0), (0.6, 0.2, 0), 38))])
    m, s3 = G.scene(cam, 6, 40)
    excited = seg(u, 3.4, 3.8) * (1 - seg(u, 8.6, 9.2))
    name = "Co-60" if u < 3.4 else "Ni-60"
    jig = np.array([math.sin(u * 37), math.sin(u * 29 + 1), 0.0]) * 0.05 * excited
    nucleus(s3, add, name, NUC_C + jig, 0.42, 1.0, yaw=0.4 + u * 0.25, pitch=0.3,
            glow=0.25 + 0.35 * excited * (0.6 + 0.4 * math.sin(u * 9)))
    if excited > 0:
        s3.glow(add, NUC_C, 5.0, G.C_G * 0.18 * excited)
    if 3.2 < u < 6.5:                                         # hạt bêta bay ra
        k = out_cubic(seg(u, 3.2, 5.0))
        p = NUC_C + np.array([-1.0, 1.6, 0.4]) * (0.8 + 5.0 * k)
        G.dot(m, s3, add, p, G.C_ELE, r=0.11, a=1 - seg(u, 5.6, 6.5))
        G.chip_at(img, cam, p, "β⁻", u, 3.5, 6.0, dy=-70, fg=G.T_E, size=40, font=None)
    if u > 8.7:                                               # photon gamma bắn sang phải
        k = (u - 8.7) * 3.2
        d = np.array([1.0, 0.12, 0.0])
        head_p = NUC_C + d * (1.4 + k)
        tail = NUC_C + d * max(1.3, 1.4 + k - 4.0)
        G.wave_strip(s3, add, tail, head_p, 0.32, 0.22, u, G.C_G * 1.1, px=6.0, up=(0, 1, 0), speed=2.5, n=200)
        s3.glow(add, head_p, 1.2, G.C_G * 0.8)
        if u < 9.4:
            s3.glow(add, NUC_C, 4.0, np.array([1.5, 1.2, 1.7]) * math.sin(math.pi * seg(u, 8.7, 9.4)))
    G.flush(img, m, s3)
    wipe(img, ribbon("FROM THE NUCLEUS", 56), CX, TOP, u, 0.2)
    pop_in(img, chip("⁶⁰Co", 42, fg=G.T_INK), 330, 1270, u, 0.6, 3.2)
    pop_in(img, chip("⁶⁰Ni*  excited", 42, fg=G.T_G), 330, 1270, u, 4.2, 8.7)
    pop_in(img, chip("⁶⁰Ni  ground state", 42, fg=G.T_INK), 330, 1270, u, 9.1)
    # sơ đồ hai mức năng lượng
    if u > 5.0:
        ka = seg(u, 5.0, 5.5)
        x0, x1, ye, yg = 720, 970, 560, 820
        draw_line(img, (x0, ye), (x1, ye), (0.85, 0.55, 1.2), 5, ka)
        draw_line(img, (x0, yg), (x1, yg), (0.80, 0.82, 0.90), 5, ka)
        line(img, "excited *", (x0 + x1) / 2, ye - 40, u, 5.1, None, style="caption", color=(220, 170, 255))
        line(img, "ground", (x0 + x1) / 2, yg + 40, u, 5.3, None, style="caption", color=(210, 214, 225))
        fall = in_out_cubic(seg(u, 8.6, 9.1))
        yd = ye + (yg - ye) * fall
        circle(img, (790, yd), 14, (1.2, 0.7, 1.4), a=ka)
        add_glow(add, 790, yd, 60, (0.6, 0.3, 0.9))
        if u > 8.8:                                           # mũi tên gợn sóng gamma đi ra từ sơ đồ
            k = seg(u, 8.8, 9.6)
            pts = [(820 + 140 * s * k, (ye + yg) / 2 + 14 * math.sin(s * 22 - u * 12)) for s in np.linspace(0, 1, 40)]
            for p, q in zip(pts, pts[1:]):
                draw_line(img, p, q, (0.75, 0.3, 1.25), 4, ka)
            line(img, "γ", 935, (ye + yg) / 2 - 46, u, 9.0, None, style="h2", color=(210, 150, 255))
    pop_in(img, chip("extra energy → γ photon", 40, fg=G.T_G), CX, 1150, u, 9.4)
    pop_in(img, formula_card("⁶⁰Ni* → ⁶⁰Ni + γ", 58), CX, LOW, u, 10.2)
    return impact_shake(u, 8.75, 4.0)


# =====================================================================  KHUNG 6 — không mang điện, đi thẳng
SRC_Y, PL_Y0, PL_Y1, SCR_Y, PL_X = -3.4, -1.6, 1.6, 3.6, 1.55


def beam_path(kx, s):
    """Đường bay (thẳng đứng lên) của chùm hạt: lệch ngang x = kx·(y − PL_Y0)² trong vùng hai bản, sau đó thẳng.
    s: 0..1 từ nguồn tới màn. Trả mảng điểm."""
    y = SRC_Y + 0.5 + (SCR_Y - SRC_Y - 0.5) * np.asarray(s, float)
    L = PL_Y1 - PL_Y0
    x = np.where(y < PL_Y0, 0.0, np.where(y < PL_Y1, kx * (y - PL_Y0) ** 2, kx * L * L + 2 * kx * L * (y - PL_Y1)))
    return np.stack([x, y, np.zeros_like(y)], -1)


K_ALPHA, K_BETA = 0.05, -0.11


def khung6(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((3.0, 1.0, 18.5), (0, 0.9, 0), 38)),
                       (6.0, look_at((-2.4, 1.4, 18.0), (0, 0.9, 0), 38)),
                       (D, look_at((2.8, 2.0, 17.5), (0, 0.9, 0), 38))])
    m, s3 = G.scene(cam, 6, 40)
    # nguồn trong hộp chì, hai bản tích điện, màn
    m.draw(box_mesh((1.1, 1.0, 1.1), 0.05), xform=T((0, SRC_Y, 0)), color=G.C_LEAD, metal=0.35)
    s3.glow(add, (0, SRC_Y + 0.5, 0), 0.6, np.array([1.0, 0.8, 1.2]) * 0.4)
    m.draw(box_mesh((0.10, PL_Y1 - PL_Y0, 1.5), 0.02), xform=T((-PL_X, 0, 0)), color=(0.95, 0.30, 0.28), metal=0.6)
    m.draw(box_mesh((0.10, PL_Y1 - PL_Y0, 1.5), 0.02), xform=T((PL_X, 0, 0)), color=(0.28, 0.42, 0.95), metal=0.6)
    m.draw(box_mesh((5.8, 0.06, 1.6), 0.02), xform=T((0, SCR_Y + 0.05, 0)), color=(0.75, 0.78, 0.84), metal=0.1)
    for i in range(9):                                       # đường sức điện trường (+ -> −)
        yy = PL_Y0 + 0.2 + i * 0.35
        s3.line((-PL_X + 0.1, yy, -0.5), (PL_X - 0.1, yy, -0.5), (0.95, 0.85, 0.40), px=1.5, a=0.25 * seg(u, 2.4, 3.0))
    rays = [(K_ALPHA, G.C_ALPHA, 3.4, "α", G.T_A, 0.0), (K_BETA, G.C_ELE, 4.3, "β⁻", G.T_E, 0.0),
            (0.0, G.C_G, 5.2, "γ", G.T_G, 0.0)]
    if u > 10.2:
        rays.append((0.0, G.C_X, 10.2, None, None, 0.22))
    for kx, col, t0, lab, tc, dz in rays:
        if u < t0:
            continue
        prog = out_cubic(seg(u, t0, t0 + 1.4))
        s = np.linspace(0, prog, 60)
        P = beam_path(kx, s) + (0, 0, dz)
        s3.strip(P, col, px=5.0, a=0.9)
        for j in range(6):                                   # hạt / gói sóng chạy dọc chùm
            sj = (u * 0.5 + j / 6) % 1.0
            if sj < prog:
                q = beam_path(kx, sj) + (0, 0, dz)
                if kx == 0.0:
                    s3.glow(add, q, 0.45, col * 0.6)
                else:
                    G.dot(m, s3, add, q, col, r=0.08)
        end = beam_path(kx, prog) + (0, 0, dz)
        if prog >= 1:
            s3.glow(add, end, 0.8 + 0.2 * math.sin(u * 8), col * 0.7)
        if lab:
            G.chip_at(img, cam, beam_path(kx, 1.0), lab, u, t0 + 1.4, None, dy=-80, fg=tc, size=44, ymin=520)
    G.flush(img, m, s3)
    pop_in(img, chip("γ : no charge", 44, fg=G.T_G), CX, FORM_Y, u, 0.4, 2.4)
    G.chip_at(img, cam, (-PL_X, PL_Y1 + 0.3, 0), "+", u, 2.5, None, dx=-50, dy=-10, fg=(200, 40, 40), size=44)
    G.chip_at(img, cam, (PL_X, PL_Y1 + 0.3, 0), "−", u, 2.6, None, dx=50, dy=-10, fg=(40, 80, 200), size=44)
    wipe(img, ribbon("THROUGH AN ELECTRIC FIELD", 50), CX, TOP, u, 0.2)
    pop_in(img, chip("no charge → no deflection", 42, fg=G.T_G), CX, 1330, u, 9.6, 11.8)
    if u > 10.2:
        G.chip_at(img, cam, beam_path(0.0, 0.55) + (0, 0, 0.22), "X-ray", u, 10.6, None, dx=150, dy=0, fg=G.T_X,
                  size=40)
    pop_in(img, chip("γ, X-ray: EM waves", 46, fg=G.T_INK), CX, LOW, u, 12.0)
    return None


# =====================================================================  KHUNG 7 — tính chất chung
ST = [0.0, 6.0, 12.0, 18.0, 24.0]            # vị trí 5 trạm dọc chùm tia
T7 = [3.4, 4.4, 5.8, 7.6, 9.0]               # thời điểm từng tính chất (theo voice)
PROPS = ["penetrating", "darkens film", "fluorescence", "ionizes air", "kills cells"]
CHIP_XY = [(220, 1250), (540, 1250), (860, 1250), (360, 1355), (720, 1355)]


def khung7(img, add, u, D):
    keys = [(0.0, look_at((-4.0, 2.2, 10.5), (-3.5, 0, 0), 38)), (2.6, look_at((-3.0, 1.6, 9.0), (-3.0, 0, 0), 38))]
    for x, t in zip(ST, T7):
        keys += [(t, look_at((x + 2.2, 1.6, 7.6), (x, 0.0, 0), 38)), (t + 0.8, look_at((x + 1.6, 1.4, 7.2), (x, 0, 0), 38))]
    keys.append((D, look_at((25.6, 1.4, 7.0), (24.0, 0, 0), 38)))
    cam = cam_path(u, keys)
    m, s3 = G.scene(cam, 6, 30)
    src = np.array([-6.0, 0.0, 0.0])
    m.draw(box_mesh((1.2, 1.2, 1.2), 0.06), xform=T(src), color=G.C_LEAD, metal=0.35)
    reach = -5.4 + 32 * out_cubic(seg(u, 0.8, 3.0))
    for dy, col in ((0.12, G.C_X), (-0.12, G.C_G)):
        s3.beam(add, src + (0.6, dy, 0), (reach, dy, 0), 0.18, col * 0.10)
        for j in range(18):
            ph = (u * 0.35 + j / 18) % 1.0
            xx = -5.4 + 31 * ph
            if xx < reach:
                G.photon(s3, add, (xx, dy, 0), (1, 0, 0), col, u, a=0.8, length=0.8, lam=0.14, amp=0.06, px=3.0)
    # 1 — gỗ
    m.draw(box_mesh((0.5, 2.2, 2.2), 0.05), xform=T((ST[0], 0, 0)), color=(0.62, 0.42, 0.22), metal=0.05)
    s3.glow(add, (ST[0] + 0.4, 0, 0), 0.9, np.array([1.0, 1.0, 1.2]) * 0.35 * seg(u, 2.0, 2.6))
    # 2 — phim ảnh đen dần chỗ bị chiếu
    m.draw(box_mesh((0.06, 2.2, 1.8), 0.02), xform=T((ST[1], 0, 0)), color=(0.80, 0.80, 0.76))
    dk = seg(u, T7[1], T7[1] + 1.2)
    m.draw(box_mesh((0.08, 0.9 * (0.4 + 0.6 * dk), 0.9 * (0.4 + 0.6 * dk)), 0.2), xform=T((ST[1] - 0.01, 0, 0)),
           color=(0.80 - 0.74 * dk, 0.80 - 0.74 * dk, 0.76 - 0.70 * dk))
    # 3 — màn huỳnh quang
    fl = seg(u, T7[2], T7[2] + 0.6)
    m.draw(box_mesh((0.06, 2.2, 1.8), 0.02), xform=T((ST[2], 0, 0)), color=(0.35 + 0.3 * fl, 0.55 + 0.9 * fl, 0.35),
           glow=1.2 * fl)
    s3.glow(add, (ST[2], 0, 0), 3.0, np.array([0.3, 1.3, 0.4]) * 0.45 * fl)
    # 4 — iôn hoá: electron bị bật ra khỏi nguyên tử
    ion = seg(u, T7[3], T7[3] + 0.5)
    lost = None
    if ion > 0:
        lost = (1, np.array([ST[3], 0, 0]) + np.array([0.9, 2.2, 0.8]) * 0.35 * (1 + 4 * out_cubic(seg(u, T7[3],
                                                                                                   T7[3] + 1.2))))
    atom(s3, add, (ST[3], 0, 0), u, a=0.9, lost=lost, ion=ion)
    # 5 — tế bào bị huỷ
    dead = seg(u, T7[4] + 0.4, T7[4] + 2.0)
    cell(s3, add, (ST[4], 0, 0), 1.2, a=1.0, hit=seg(u, T7[4], T7[4] + 0.4) * (1 - dead), dead=dead)
    G.flush(img, m, s3)
    wipe(img, ribbon("SHARED PROPERTIES", 56), CX, TOP, u, 0.2)
    G.chip_at(img, cam, src + (1.6, 0.6, 0), "X-ray", u, 1.0, 3.2, dy=-40, fg=G.T_X, size=40)
    G.chip_at(img, cam, src + (1.6, -0.6, 0), "γ", u, 1.2, 3.2, dy=40, fg=G.T_G, size=40)
    for i, (lab, (x, y)) in enumerate(zip(PROPS, CHIP_XY)):
        pop_in(img, chip(lab, 34, fg=G.T_INK if i != 4 else (190, 40, 40)), x, y, u, T7[i])
    return None
