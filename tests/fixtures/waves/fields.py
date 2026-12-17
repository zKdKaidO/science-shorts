import math
import numpy as np
from core.engine import W, line as draw_line, seg, size_of
from core.hoat_hinh import out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Cam3, Scene3, cam_path, look_at
from core.luoi_3d import Mesh3D
from core.the_chu import GREEN, chip, extrude, formula_card, note, pop_in, ribbon, slam, slide, wipe
from core.typography import count, line
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import arrow3d, box_mesh
from . import drawing as G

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
