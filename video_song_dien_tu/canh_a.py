"""Khung 1–6: mở đầu · sóng ngang E ⊥ B ⊥ v · cùng pha · chân không / không khí / nước ·
đổi môi trường (f giữ nguyên, λ đổi) · thang sóng điện từ.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt)."""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, W, add_glow, circle, line as draw_line, polyline, seg, size_of
from core.hoat_hinh import ease_io, in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Cam3, Scene3, cam_path, drift, look_at
from core.luoi_3d import Mesh3D
from core.the_chu import (GREEN, chip, extrude, formula_card, frame_box, note, pop_in, ribbon, slam, slide, wipe,
                          zigzag)
from core.typography import callout, count, line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh, cylinder_mesh, lathe, sphere_mesh
import the_gioi as G

TOP = ZONE_TOP + 30
FORM_Y = ZONE_TOP + 230
LOW = ZONE_LOW - 30


def T(v):
    m = np.eye(4, dtype=np.float32)
    m[:3, 3] = v
    return m


def S(k):
    k = np.broadcast_to(np.asarray(k, np.float32), (3,))
    return np.diag([k[0], k[1], k[2], 1.0]).astype(np.float32)


def Rz(t):
    c, s = math.cos(t), math.sin(t)
    m = np.eye(4, dtype=np.float32)
    m[:2, :2] = ((c, -s), (s, c))
    return m


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dx=0, dy=-90, fg=(176, 22, 30), size=40, angle=0.0, font=None):
    q = on_screen(cam, p, m=-200)
    if q:
        im = chip(text, size, fg=fg, angle=angle, font=font)
        half = size_of(im)[0] / 2 - 25
        x = min(max(q[0] + dx, half + 40), W - half - 40)
        pop_in(img, im, x, q[1] + dy, u, t0, t1)


def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


# =====================================================================  KHUNG 1 — cùng một loại sóng
PROPS = [(0.3, (-1.6, 2.4, 0.0), "Wi-Fi"), (0.9, (1.6, 2.4, 0.0), "microwave"),
         (1.7, (-1.6, -1.0, 0.0), "remote"), (2.9, (1.6, -1.0, 0.0), "sunlight")]


def _prop(m, s3, add, i, p, u, a):
    p = np.asarray(p)
    if i == 0:      # router Wi-Fi
        m.draw(box_mesh((1.3, 0.28, 0.85), 0.06), xform=T(p), color=(0.92, 0.93, 0.96), alpha=a, metal=0.2)
        for dx in (-0.45, 0.45):
            m.draw(cylinder_mesh(0.05, 0.9, 10), xform=T(p + (dx, 0.55, -0.3)), color=(0.25, 0.26, 0.3), alpha=a)
        s3.glow(add, p + (0.4, 0.15, 0.44), 0.18, np.array([0.3, 1.3, 0.5]) * a)
    elif i == 1:    # lò vi sóng
        m.draw(box_mesh((1.7, 1.05, 1.1), 0.06), xform=T(p), color=(0.82, 0.84, 0.88), alpha=a, metal=0.4)
        m.draw(box_mesh((1.0, 0.7, 0.02)), xform=T(p + (-0.25, 0, 0.56)), color=(0.08, 0.09, 0.1), alpha=a)
        s3.glow(add, p + (-0.25, 0, 0.6), 0.6, np.array([1.2, 0.8, 0.3]) * 0.35 * a)
    elif i == 2:    # điều khiển ti vi
        m.draw(box_mesh((0.42, 1.4, 0.16), 0.05), xform=T(p) @ Rz(-0.5), color=(0.15, 0.16, 0.19), alpha=a,
               metal=0.3)
        blink = 1.0 if (u * 6) % 1.0 < 0.5 else 0.2
        s3.glow(add, p + (0.35, 0.6, 0.1), 0.35, np.array([1.3, 0.2, 0.2]) * blink * a)
    else:           # Mặt Trời
        m.draw(sphere_mesh(0.7, 32), xform=T(p), color=(1.4, 1.1, 0.5), alpha=a, glow=1.0)
        s3.glow(add, p, 2.8, np.array([1.3, 0.9, 0.3]) * 0.5 * a)


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.6, 1.6, 19.0), (0, 0.7, 0), 38, sy=60)),
                       (D, look_at((-0.8, 1.9, 19.5), (0, 0.5, 0), 38, sy=60))])
    m, s3 = scene(cam, 8, 40)
    merge = in_out_cubic(seg(u, 5.4, 7.2))
    for i, (t0, p, _) in enumerate(PROPS):
        a = seg(u, t0, t0 + 0.35) * (1 - 0.85 * merge)
        if a <= 0:
            continue
        _prop(m, s3, add, i, p, u, a)
        for r in range(3):                                  # vòng sóng toả ra
            ph = (u * 0.8 + r / 3) % 1.0
            th = np.linspace(0, 2 * math.pi, 48)
            R = 0.6 + 1.6 * ph
            s3.strip(np.stack([p[0] + R * np.cos(th), p[1] + R * np.sin(th), np.full_like(th, -0.3)], 1),
                     G.C_EM, px=2.0, a=0.45 * (1 - ph) * a)
        # mỗi vật phóng ra một sợi sóng hội tụ về đường giữa
        if merge > 0:
            q = np.asarray(p) * (1 - merge) + np.array([-4.0 + 2.6 * i, 0.7, 0.0]) * merge
            G.wave_strip(s3, add, np.asarray(p), q, 0.6, 0.12, u, G.C_EM, a=merge * (1 - seg(u, 6.8, 7.3)), px=3)
    if u > 6.6:                                             # một sợi sóng duy nhất; λ co giãn ở "bước sóng"
        k = seg(u, 6.6, 7.2)
        lam = 1.6 + 0.9 * math.sin(max(0.0, u - 9.4) * 3.2) * seg(u, 9.4, 9.8)
        G.wave_strip(s3, add, (-5.5, 0.7, 0), (-5.5 + 11.0 * out_cubic(k), 0.7, 0), lam, 0.7, u * 0.8, G.C_EM, a=k,
                     px=6)
    flush(img, m, s3)
    if u < 5.2:
        for i, (t0, p, lab) in enumerate(PROPS):
            chip_at(img, cam, np.asarray(p) + (0, -1.0, 0), lab, u, t0 + 0.1, 5.2, dy=0, size=38)
    wipe(img, ribbon("ONE KIND OF WAVE", 58), CX, TOP, u, 6.4)
    pop_in(img, frame_box("ONLY DIFFERENCE:", "wavelength λ", 58, 58), CX, LOW, u, 9.3)
    return 0.0, 0.0


# =====================================================================  KHUNG 2 — sóng ngang E ⊥ B ⊥ v
LAM2 = 4.0
T2_TRIAD = 6.3


def _right_angle(s3, p, a_dir, b_dir, s=0.45, a=1.0):
    a_dir, b_dir = np.asarray(a_dir, float), np.asarray(b_dir, float)
    P = [p + a_dir * s, p + a_dir * s + b_dir * s, p + b_dir * s]
    s3.strip(np.array(P), np.array([1.0, 1.0, 1.0]), px=2.5, a=a)


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, Cam3((0, 0, 0), yaw=0.05, pitch=0.05, dist=17.0, fov=38, sy=60)),
                       (5.5, Cam3((0, 0, 0), yaw=0.75, pitch=0.30, dist=15.5, fov=38, sy=60)),
                       (T2_TRIAD + 0.8, Cam3((1.6, 0.6, 0.6), yaw=0.65, pitch=0.35, dist=13.0, fov=38, sy=60)),
                       (D, Cam3((1.6, 0.6, 0.6), yaw=0.95, pitch=0.30, dist=13.5, fov=38, sy=60))])
    m, s3 = scene(cam, 8, 40)
    clip = -7.0 + 15.0 * out_cubic(seg(u, 0.3, 3.4))
    freeze = seg(u, T2_TRIAD - 0.3, T2_TRIAD + 0.4)
    t = u * (1 - 0.85 * freeze)
    G.em_wave(s3, add, -7.0, 7.0, LAM2, 1.9, t * 0.9, a=1.0, clip=clip, show_b=u > 1.4)
    if u > T2_TRIAD:                                          # bộ ba E, B, v tại một điểm
        k = out_back(seg(u, T2_TRIAD, T2_TRIAD + 0.6))
        p0 = np.array([1.0, 0.0, 0.0])
        m.draw(arrow3d(p0, p0 + (0, 2.2 * k, 0), 0.06, 0.32, 0.16), color=G.C_E, glow=0.4)
        if u > 7.6:
            kb = out_back(seg(u, 7.6, 8.2))
            m.draw(arrow3d(p0, p0 + (0, 0, 2.0 * kb), 0.06, 0.32, 0.16), color=G.C_B, glow=0.4)
        if u > 10.6:
            kv = out_back(seg(u, 10.6, 11.2))
            m.draw(arrow3d(p0, p0 + (2.2 * kv, 0, 0), 0.06, 0.32, 0.16), color=(0.95, 0.95, 1.0), glow=0.4)
        if u > 9.0:
            _right_angle(s3, p0, (0, 1, 0), (0, 0, 1), a=seg(u, 9.0, 9.4))
        if u > 11.2:
            _right_angle(s3, p0, (0, 1, 0), (1, 0, 0), a=seg(u, 11.2, 11.6))
            _right_angle(s3, p0, (0, 0, 1), (1, 0, 0), a=seg(u, 11.4, 11.8))
        s3.glow(add, p0, 0.8, np.array([1.0, 1.0, 1.0]) * 0.5)
    flush(img, m, s3)
    if u > T2_TRIAD + 0.4:
        p0 = np.array([1.0, 0.0, 0.0])
        chip_at(img, cam, p0 + (-0.5, 2.0, 0), "E", u, T2_TRIAD + 0.4, dy=0, fg=(200, 40, 40), size=44)
        if u > 7.8:
            chip_at(img, cam, p0 + (0, -0.5, 2.4), "B", u, 7.8, dy=0, fg=(40, 90, 200), size=44)
        if u > 10.8:
            chip_at(img, cam, p0 + (2.3, -0.6, 0), "v", u, 10.8, dy=0, fg=(60, 60, 70), size=44)
    else:
        chip_at(img, cam, (-3.0, 2.3, 0), "E field", u, 0.9, T2_TRIAD - 0.3, dy=0, fg=(200, 40, 40), size=38)
        chip_at(img, cam, (-1.0, -0.6, 1.9), "B field", u, 2.2, T2_TRIAD - 0.3, dy=40, fg=(40, 90, 200), size=38)
    wipe(img, ribbon("ELECTROMAGNETIC WAVE", 54), CX, TOP, u, 0.3, 11.3)
    pop_in(img, note("E and B create each other", 46, w=540, h=140, angle=-3), CX, LOW, u, 3.4, T2_TRIAD)
    pop_in(img, G.perp_card("E ⊥ B ⊥ v", 64, "all perpendicular"), CX, LOW, u, 9.2)
    slam(img, extrude("TRANSVERSE", 104), CX, TOP + 20, u, 11.5)
    return impact_shake(u, 11.5, 5.0)


# =====================================================================  KHUNG 3 — cùng pha
def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, Cam3((0.5, 0.3, 0), yaw=0.75, pitch=0.30, dist=12.5, fov=38, sy=-60)),
                       (D, Cam3((0.5, 0.3, 0), yaw=0.55, pitch=0.25, dist=13.0, fov=38, sy=-60))])
    m, s3 = scene(cam, 8, 40)
    t = u * 0.22                                              # chạy chậm (slow motion)
    G.em_wave(s3, add, -6.0, 6.0, 4.0, 1.9, t, a=0.55)
    k = 2 * math.pi / 4.0
    val = math.sin(k * 1.0 - k * t)
    p0 = np.array([1.0, 0.0, 0.0])
    m.draw(arrow3d(p0, p0 + (0, 2.0 * val + 1e-3, 0), 0.07, 0.3, 0.17), color=G.C_E, glow=0.5)
    m.draw(arrow3d(p0, p0 + (0, 0, 1.6 * val + 1e-3), 0.07, 0.3, 0.17), color=G.C_B, glow=0.5)
    s3.glow(add, p0, 0.9, np.array([1.0, 1.0, 1.0]) * 0.6)
    flush(img, m, s3)
    # hai thanh đo |E|, |B| + đồ thị E(t), B(t) chồng khít
    kk = seg(u, 0.6, 1.1)
    for x, col, lab in ((90, G.C_E, "E"), (990, G.C_B, "B")):
        h = 230 * abs(val)
        img.put(RECT, x, 1240, 34, 118, (0.10, 0.11, 0.16), 0.9 * kk, z=12)
        img.put(RECT, x, 1358 - h / 2, 28, h / 2 + 1, tuple(col), kk, z=10)
        line(img, lab, x, 1410, u, 0.6, None, style="h2", color=tuple(int(min(255, c * 200)) for c in col))
    x0, x1, yc = 190, 890, 1290
    WIN = 4.0
    ts = np.linspace(t - WIN, t, 200)
    E = np.sin(k * 1.0 - k * ts)
    X = x0 + (ts - (t - WIN)) / WIN * (x1 - x0)
    img.put(RECT, (x0 + x1) / 2, yc, (x1 - x0) / 2 + 20, 100, (0.05, 0.06, 0.10), 0.7 * kk, z=16)
    line(img, "E(t) and B(t) overlap", CX, yc + 135, u, 1.0, None, style="label", color=MUTED)
    draw_line(img, (x0, yc), (x1, yc), (0.35, 0.4, 0.5), 2, kk)
    polyline(img, list(zip(X, yc - 70 * E)), tuple(G.C_B), 9, kk)
    polyline(img, list(zip(X, yc - 70 * E)), tuple(G.C_E), 4, kk)
    circle(img, (x1, yc - 70 * E[-1]), 9, (1.3, 1.3, 1.3), a=kk)
    wipe(img, ribbon("SLOW MOTION", 58), CX, TOP, u, 0.3, 6.4)
    pop_in(img, chip("max  ·  max", 46), CX, FORM_Y, u, 2.2, 4.2)
    pop_in(img, chip("0  ·  0", 46), CX, FORM_Y, u, 4.4, 6.4)
    slam(img, extrude("IN PHASE", 112), CX, TOP + 20, u, 6.6)
    return impact_shake(u, 6.6, 4.0)


# =====================================================================  KHUNG 4 — chân không, không khí, nước
T4_LANES = 6.3
LANES = [("vacuum", 2.2, 1.0, 0.0, (0.05, 0.05, 0.07)), ("air", 0.0, 1.0, 0.0, (0.55, 0.70, 0.90)),
         ("water", -2.2, 0.75, 0.22, (0.15, 0.40, 0.90))]       # (tên, y, v/c, hệ số hấp thụ, màu nền)


@lru_cache(maxsize=1)
def bell_meshes():
    jar = lathe(((1.25, 0.0), (1.25, 1.9), (1.05, 2.5), (0.6, 2.85), (0.0, 2.95)), 40)
    bell = lathe(((0.0, 0.0), (0.55, 0.0), (0.45, 0.25), (0.3, 0.75), (0.15, 0.9), (0.0, 0.92)), 32)
    return jar, bell


def khung4(img, add, u, D):
    if u < T4_LANES + 0.3:
        cam = cam_path(u, [(0.0, look_at((1.5, 2.8, 8.5), (0, 1.2, 0), 38, sy=40)),
                           (T4_LANES, look_at((-1.0, 2.4, 8.0), (0, 1.2, 0), 38, sy=40))])
        m, s3 = scene(cam, 6, 30)
        a = 1 - seg(u, T4_LANES - 0.2, T4_LANES + 0.3)
        jar, bell = bell_meshes()
        m.draw(box_mesh((3.4, 0.2, 3.4), 0.05), xform=T((0, -0.1, 0)), color=(0.25, 0.27, 0.32), alpha=a, metal=0.4)
        swing = 0.25 * math.sin(u * 14)
        m.draw(bell, xform=T((0, 0.6, 0)) @ Rz(swing), color=(1.0, 0.75, 0.3), metal=0.8, alpha=a)
        m.draw(jar, color=(0.75, 0.85, 1.0), alpha=0.18 * a, metal=0.2)
        air = 1 - seg(u, 1.6, 3.2)                              # hút không khí ra
        rng = np.random.default_rng(4)
        for i in range(40):
            if i / 40 > air:
                continue
            p = rng.uniform(-0.9, 0.9, 3) * (1, 1, 1) + (0, 1.3, 0)
            s3.sphere(p + 0.05 * np.sin(u * 9 + i), 0.04, (0.7, 0.75, 0.85), a)
        for r in range(4):                                      # sóng âm: tắt dần khi chân không
            ph = (u * 1.2 + r / 4) % 1.0
            th = np.linspace(0, 2 * math.pi, 48)
            R = 0.7 + 1.2 * ph
            s3.strip(np.stack([R * np.cos(th), 1.0 + R * np.sin(th), np.zeros_like(th)], 1),
                     np.array([0.85, 0.85, 0.9]), px=2.5, a=0.6 * (1 - ph) * air * a)
        if u > 3.4:                                            # sóng điện từ đi qua bình không hề chậm lại
            head = -5.0 + 11.0 * seg(u, 3.4, 5.4)
            G.wave_strip(s3, add, (-5.0, 1.6, 0.0), (head, 1.6, 0.0), 0.7, 0.18, u, G.C_EM, a=a, px=4)
        flush(img, m, s3)
        pop_in(img, note("sound needs air", 48, w=430, h=140, angle=-3), 330, FORM_Y, u, 0.6, 3.3)
        pop_in(img, frame_box("EM WAVE", "no medium needed", 60, 50), CX, LOW, u, 3.6, T4_LANES - 0.2)
        wipe(img, ribbon("THROUGH EMPTY SPACE", 54), CX, TOP, u, 0.3, T4_LANES - 0.2)
    else:
        cam = cam_path(u, [(T4_LANES, look_at((-1.0, 2.5, 21.0), (0.5, 0.0, 0), 38, sy=60)),
                           (D, look_at((1.5, 2.8, 20.0), (0.5, 0.0, 0), 38, sy=60))])
        m, s3 = scene(cam, 10, 50)
        ka = seg(u, T4_LANES, T4_LANES + 0.5)
        x0, x1 = -6.0, 7.0
        for name, y, v, absorb, col in LANES:
            m.draw(box_mesh((x1 - x0 + 0.6, 1.2, 0.6), 0.06), xform=T(((x0 + x1) / 2, y, -0.6)), color=col,
                   alpha=(0.5 if name != "vacuum" else 0.9) * ka)
            dist = (x1 - x0) * v * seg(u, 7.0, 15.4) / 1.0
            head = x0 + min(x1 - x0, dist)
            lam0 = 1.4
            G.wave_strip(s3, add, (x0, y, 0.0), (head, y, 0.0), lam0 * v, 0.45, u * 0.9 * v, G.C_EM, a=ka,
                         px=4, amp_fn=(lambda s, h=head, ab=absorb: 0.45 * math.exp(-ab * (h - x0) * s)))
            s3.glow(add, (head, y, 0.0), 0.7, G.C_EM * ka)
        flush(img, m, s3)
        for name, y, v, absorb, col in LANES:
            lab = {"vacuum": "vacuum · c", "air": "air · ≈ c", "water": "water · ≈ ¾ c"}[name]
            i = [L[0] for L in LANES].index(name)
            chip_at(img, cam, (-4.0, y + 0.95, 0.4), lab, u, T4_LANES + 0.3 + 0.2 * i, dy=0, size=36,
                    fg=(40, 80, 160) if name == "water" else (60, 60, 70))
        pop_in(img, formula_card("c = 3·10⁸ m/s", 60, label="speed in vacuum"), CX, FORM_Y, u, 7.2)
        pop_in(img, chip("absorbed", 46, angle=-4), 760, LOW, u, 14.9)
        wipe(img, ribbon("SPEED OF LIGHT", 58), CX, TOP, u, T4_LANES + 0.1)
    return 0.0, 0.0


# =====================================================================  KHUNG 5 — đổi môi trường
def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.0, 1.0, 16.5), (0.0, 0.0, 0), 38, sy=0)),
                       (D, look_at((-1.2, 1.4, 16.0), (0.0, 0.0, 0), 38, sy=0))])
    m, s3 = scene(cam, 10, 40)
    m.draw(box_mesh((6.0, 3.2, 2.0), 0.04), xform=T((3.0, 0.0, -0.2)), color=(0.15, 0.42, 0.95), alpha=0.35)
    lam_air, lam_w = 2.4, 1.8
    t = u * 0.5
    xs = np.linspace(-6.0, 6.0, 400)
    ph = np.where(xs < 0, 2 * math.pi * xs / lam_air, 2 * math.pi * xs / lam_w) - 2 * math.pi * t
    P = np.stack([xs, 1.1 * np.sin(ph), np.zeros_like(xs)], 1)
    s3.strip(P, G.C_EM, px=6, a=1.0)
    s3.line((0, -1.8, 0.8), (0, 1.8, 0.8), (0.8, 0.9, 1.0), px=2.0, a=0.6)
    flush(img, m, s3)
    line(img, "AIR", 270, 650, u, 0.3, None, style="h2", color=(200, 210, 230))
    line(img, "WATER", 810, 650, u, 0.3, None, style="h2", color=(130, 180, 255))
    n = int(max(0.0, u - 4.0) * 0.5 * 10) / 10 if u > 4.0 else 0.0   # số dao động đã đếm (f = 0,5 trong mô phỏng)
    if u > 4.0:
        for x in (270, 810):
            count(img, 0, int((u - 4.0) * 0.5 + 1e-6), x, 1250, u, 4.0, dur=0.01, unit="osc.", style="h1")
        line(img, "same count every second", CX, 1320, u, 4.3, None, style="label", color=MUTED)
    if u > 8.9:                                               # thước đo bước sóng
        k = seg(u, 8.9, 9.6)
        for xa, lam, col in ((-3.6, lam_air, (255, 220, 120)), (1.8, lam_w, (140, 200, 255))):
            p0 = cam.p((xa, -1.45, 0))
            p1 = cam.p((xa + lam * k, -1.45, 0))
            draw_line(img, p0[:2], p1[:2], tuple(c / 200 for c in col), 5, k)
            for q in (p0, p1):
                draw_line(img, (q[0], q[1] - 18), (q[0], q[1] + 18), tuple(c / 200 for c in col), 4, k)
            line(img, "λ", (p0[0] + p1[0]) / 2, p0[1] - 42, u, 8.9, None, style="h2", color=col)
    wipe(img, ribbon("AIR → WATER: WHAT CHANGES?", 46), CX, TOP, u, 0.3)
    slide(img, chip("f, T: same", 50, fg=GREEN, angle=-2), CX, LOW, u, 6.6, 9.2, frm=-1)
    slide(img, chip("v, λ: smaller", 50, angle=2), CX, LOW, u, 9.4, frm=1)
    pop_in(img, formula_card("λ = v / f", 64, label="wavelength"), CX, FORM_Y, u, 9.0)
    return 0.0, 0.0


# =====================================================================  KHUNG 6 — thang sóng điện từ
def _spectrum_wave(s3, add, x0, x1, u, a, lo=0.0):
    """Sợi sóng dài: bước sóng co lại theo hàm mũ, màu đổi theo vùng."""
    xs = np.linspace(x0, x1, 4000)
    logl = G.LOG_L + (G.LOG_R - G.LOG_L) * (xs - x0) / (x1 - x0)
    lam = 3.2 * np.exp(-(xs - x0) / (x1 - x0) * 2.6)          # bước sóng hiển thị (thu gọn theo hàm mũ)
    ph = np.r_[0, np.cumsum(2 * math.pi * np.diff(xs) / lam[1:])] - u * 6
    Y = 0.7 * np.sin(ph)
    step = 50
    for i in range(0, len(xs) - 1, step):
        j = min(len(xs), i + step + 1)
        if abs(xs[i] - lo) > 15:
            continue
        col = np.array(G.band_color(logl[i])) * 1.2
        P = np.stack([xs[i:j], Y[i:j], np.zeros(j - i)], 1)
        s3.strip(P, col, px=4.5, a=a)


def khung6(img, add, u, D):
    fly = in_out_cubic(seg(u, 1.0, 10.6))
    cx = -20.0 + 40.0 * fly
    cam = Cam3((cx, 0.0, 0.0), yaw=0.35 - 0.2 * fly, pitch=0.18, dist=11.0, fov=40, sy=-330)
    m, s3 = scene(cam, 6, 30)
    _spectrum_wave(s3, add, -24.0, 24.0, u, seg(u, 0.2, 0.8), lo=cx)
    flush(img, m, s3)
    X = G.spectrum_bar(img, add, u, 100, 980, 1240, 56, t0=2.9, reveal=(2.9, 0.75))
    # mũi tên λ giảm / f tăng
    k = seg(u, 4.0, 4.6)
    draw_line(img, (130, 1140), (950, 1140), (0.75, 0.78, 0.86), 4, k)
    draw_line(img, (950, 1140), (915, 1122), (0.75, 0.78, 0.86), 4, k)
    draw_line(img, (950, 1140), (915, 1158), (0.75, 0.78, 0.86), 4, k)
    line(img, "wavelength λ: long → short", CX, 1095, u, 4.0, None, style="label", color=(200, 205, 220))
    k2 = seg(u, 9.0, 9.6)
    draw_line(img, (130, 1400), (950, 1400), (1.2, 0.85, 0.3), 4, k2)
    draw_line(img, (950, 1400), (915, 1382), (1.2, 0.85, 0.3), 4, k2)
    draw_line(img, (950, 1400), (915, 1418), (1.2, 0.85, 0.3), 4, k2)
    line(img, "frequency & energy: low → high", CX, 1445, u, 9.0, None, style="label", color=(255, 210, 120))
    wipe(img, ribbon("ELECTROMAGNETIC SPECTRUM", 48), CX, TOP, u, 0.3)
    pop_in(img, formula_card("f = c / λ", 64, label="same c for all"), CX, FORM_Y, u, 10.0)
    return 0.0, 0.0
