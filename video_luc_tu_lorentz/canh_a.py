"""Khung 1–7: phân biệt hai lực, lực từ lên đoạn dây, quy tắc nắm tay phải, quy tắc bàn tay trái."""

import math
from functools import lru_cache

import numpy as np

from core.engine import RECT, line as draw_line, seg
from core.hoat_hinh import ease_io, in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Cam3, cam_path, look_at
from core.the_chu import chip, extrude, formula_card, frame_box, pop_in, ribbon, slam, slide, step, wipe
from core.typography import line, number
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz

TOP = ZONE_TOP + 30
FORM_Y = ZONE_TOP + 230
LOW = ZONE_LOW - 30


# =====================================================================  KHUNG 1 — hai cái tên, một nguồn gốc
@lru_cache(maxsize=1)
def _speaker_parts():
    cone = lathe(((0.18, 0.0), (0.35, 0.12), (0.8, 0.42), (1.15, 0.62), (1.25, 0.66)), 40)
    th = np.linspace(0, 2 * math.pi, 48, endpoint=False)
    surround = tube_along(np.stack([1.3 * np.cos(th), np.full_like(th, 0.66), 1.3 * np.sin(th)], 1), 0.08, 10,
                          closed=True)
    return cone, surround


def speaker(m, s3, add, p, u, a=1.0):
    cone, surround = _speaker_parts()
    vib = 0.05 * math.sin(u * 45)
    base = T(p) @ Rx(math.pi / 2)
    m.draw(cone, xform=T((0, 0, vib)) @ base, color=(0.22, 0.23, 0.27), metal=0.2, alpha=a)
    m.draw(surround, xform=base, color=(0.12, 0.12, 0.14), alpha=a)
    m.draw(sphere_mesh(0.3, 20), xform=T(np.asarray(p) + (0, 0, 0.12 + vib)) @ S((1, 1, 0.5)), color=(0.3, 0.3, 0.34),
           metal=0.5, alpha=a)
    m.draw(cylinder_mesh(0.55, 0.45, 28), xform=T(np.asarray(p) + (0, 0, -0.3)) @ Rx(math.pi / 2),
           color=(0.55, 0.57, 0.62), metal=0.8, alpha=a)
    for r in range(3):                                     # vòng sóng âm
        ph = (u * 1.4 + r / 3) % 1.0
        th = np.linspace(0, 2 * math.pi, 56)
        R = 1.4 + 1.6 * ph
        s3.strip(np.stack([p[0] + R * np.cos(th), p[1] + R * np.sin(th), np.full_like(th, p[2] + 0.4)], 1),
                 np.array([0.9, 0.9, 1.0]), px=2.5, a=0.5 * (1 - ph) * a)


def motor(m, s3, add, p, u, a=1.0, spin=None):
    p = np.asarray(p, float)
    ang = u * 7.0 if spin is None else spin
    m.draw(box_mesh((0.5, 2.0, 0.9), 0.08), xform=T(p + (-1.75, 0, 0)), color=(0.85, 0.16, 0.16), metal=0.4, alpha=a)
    m.draw(box_mesh((0.5, 2.0, 0.9), 0.08), xform=T(p + (1.75, 0, 0)), color=(0.16, 0.32, 0.85), metal=0.4, alpha=a)
    m.draw(cylinder_mesh(0.09, 1.6, 12), xform=T(p) @ Rx(math.pi / 2), color=(0.8, 0.8, 0.85), metal=0.9, alpha=a)
    for k in range(3):
        R = T(p) @ Rz(ang + k * 2 * math.pi / 3)
        m.draw(box_mesh((0.26, 1.35, 0.5), 0.05), xform=R @ T((0, 0.68, 0)), color=(0.6, 0.62, 0.68), metal=0.7,
               alpha=a)
        m.draw(box_mesh((0.5, 0.55, 0.66), 0.12), xform=R @ T((0, 0.85, 0)), color=G.C_CU, metal=0.6, alpha=a)
    s3.glow(add, p, 1.6, np.array([0.3, 0.5, 1.2]) * 0.25 * a)


SCENES = [("speaker", (0.0, 4.6, 0.0)), ("motor", (0.0, 0.0, 0.0)), ("aurora", (0.0, -4.6, 0.0))]


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((1.6, 5.6, 11.5), (0, 4.4, 0), 38)),
                       (1.4, look_at((0.8, 5.4, 10.8), (0, 4.4, 0), 38)),
                       (1.8, look_at((2.0, 1.4, 10.5), (0, -0.2, 0), 38)),
                       (3.1, look_at((1.0, 1.0, 10.0), (0, -0.2, 0), 38)),
                       (3.5, look_at((-1.8, -3.4, 9.6), (0, -4.8, 0), 38)),
                       (5.3, look_at((-0.8, -3.6, 9.2), (0, -4.8, 0), 38)),
                       (6.6, look_at((0.0, 0.8, 19.5), (0, 0.0, 0), 38, sy=-40)),
                       (D, look_at((-1.0, 0.8, 20.0), (0, 0.0, 0), 38, sy=-40))])
    m, s3 = G.scene(cam, 4, 40)
    fade = 1 - 0.75 * seg(u, 7.6, 8.4)                       # ba cảnh lùi mờ làm nền cho hai thẻ
    if fade > 0:
        speaker(m, s3, add, np.array(SCENES[0][1]), u, fade)
        motor(m, s3, add, SCENES[1][1], u, fade)
        G.earth(img, s3, add, cam, c=SCENES[2][1], R=1.5, spin=u * 0.05, a=fade, aurora=fade * seg(u, 3.4, 3.9),
                t=u)
        for i, lat in enumerate((0.55, 0.75, 0.95)):        # đường sức Trái Đất
            for side in (1, -1):
                P = G.dipole_line(np.array(SCENES[2][1]), 1.5, lat, side=side, plane_ang=0.3)
                s3.strip(P, G.C_B, px=2.0, a=0.35 * fade * seg(u, 3.6, 4.2))
    G.flush(img, m, s3)
    if u < 7.5:
        for i, ((lab, p), t0) in enumerate(zip(SCENES, (0.3, 1.9, 3.6))):
            G.chip_at(img, cam, np.asarray(p) + (0, -2.4, 0), lab, u, t0, 7.4, dy=0, size=44)
    # hai thẻ đối diện + "vs"
    slide(img, frame_box("MAGNETIC", "FORCE", 58, 58), 285, 930, u, 8.4, frm=-1)
    slide(img, frame_box("LORENTZ", "FORCE", 58, 58), 795, 930, u, 9.6, frm=1)
    slam(img, extrude("vs", 110), CX, 1150, u, 10.5)
    wipe(img, ribbon("WHAT'S THE DIFFERENCE?", 50), CX, TOP, u, 11.3)
    return impact_shake(u, 10.5, 6.0)


# =====================================================================  KHUNG 2 — từ trường tác dụng lên ai?
T2_SPLIT = 6.4


def _orbit(u, t0, c=(-0.6, -0.9, 0.0), R=2.0, w=1.3):
    """Hạt dương v = +x, B = −z: quay ngược chiều kim đồng hồ, tâm ở phía trên điểm xuất phát."""
    ang = max(0.0, u - t0) * w
    c = np.asarray(c, float)
    return c + R * np.array([math.sin(ang), -math.cos(ang), 0.0]), ang


def khung2(img, add, u, D):
    if u < T2_SPLIT:
        cam = cam_path(u, [(0.0, look_at((7.5, 3.0, 9.0), (0, 0.0, 0), 38)),
                           (T2_SPLIT, look_at((5.5, 2.4, 10.5), (0, 0.4, 0), 38))])
        m, s3 = G.scene(cam, 6, 40)
        ka = seg(u, 0.2, 0.9)
        for x in (-2.4, -0.8, 0.8, 2.4):                    # đường sức chạy ngang (dọc −z)
            for y in (-1.8, 0.2, 2.2):
                s3.line((x, y, 3.0), (x, y, -3.5), tuple(G.C_B), px=2.5, a=0.55 * ka)
                G.arrow(m, (x, y, -2.7), (x, y, -3.4), G.C_B, r=0.03, head=0.3, a=0.8 * ka)
        start = np.array([-0.4, -2.0, 0.0])
        if u < 3.6:
            p = start
            jig = 0.0
        else:
            p, ang = _orbit(u, 3.6, c=(-0.4, -0.6, 0.0), R=1.4)
            angs = np.linspace(0, ang, 40)
            G.trail(s3, np.stack([-0.4 + 1.4 * np.sin(angs), -0.6 - 1.4 * np.cos(angs), np.zeros(40)], 1),
                    G.C_POS, a=0.8)
            v = np.array([math.cos(ang), math.sin(ang), 0.0])
            G.arrow(m, p, p + v * 1.0, G.C_V, r=0.04, head=0.22, glow=0.3)
            G.arrow(m, p, p + np.cross(v, -G.Z3) * 0.9, G.C_F, r=0.045, head=0.24)
        G.particle(m, s3, add, p * ka + start * (1 - ka), "+", a=ka)
        G.flush(img, m, s3)
        pop_in(img, chip("at rest → no force", 44, fg=G.T_V), CX, LOW, u, 1.0, 3.5)
        pop_in(img, chip("moving → force", 44, fg=G.T_F), CX, LOW, u, 3.8, T2_SPLIT - 0.4)
        G.chip_at(img, cam, (2.4, 2.4, -2.0), "B", u, 0.6, T2_SPLIT - 0.4, dy=0, fg=G.T_B, size=44)
        wipe(img, ribbon("WHO FEELS THE FIELD?", 54), CX, TOP, u, 0.2, T2_SPLIT - 0.3)
        return 0.0, 0.0
    # màn hình tách đôi: B vào màn hình (×)
    cam = Cam3((0, 0.2, 0), yaw=0.0, pitch=0.0, dist=19.0, fov=38)
    m, s3 = G.scene(cam, 8, 40)
    k = seg(u, T2_SPLIT, T2_SPLIT + 0.5)
    G.field_grid(img, u, T2_SPLIT, into=True, box=(60, 640, 1020, 1380), step=120, a=0.8)
    img.put(RECT, CX, 1010, 3, 330, (0.6, 0.65, 0.8), 0.6 * k, z=20)
    # trái: cả đoạn dây (I = +x) bị đẩy LÊN: F = I × B = x × (−z) = +y
    push = 0.9 * out_cubic(seg(u, 7.6, 8.6))
    y = -0.6 + push
    m.draw(cylinder_mesh(0.09, 1.0, 16), xform=T((-2.35, y, 0)) @ Rz(math.pi / 2) @ S((1, 3.2, 1)), color=G.C_CU,
           metal=0.6, alpha=k)
    G.current_marks(s3, (-3.95, y, 0.15), (-0.75, y, 0.15), u, a=k * seg(u, 7.0, 7.4))
    if u > 7.6:
        G.arrow(m, (-2.35, y + 0.15, 0), (-2.35, y + 1.5, 0), G.C_F, r=0.08, head=0.32, a=seg(u, 7.6, 8.0))
    # phải: một hạt bay cong lên
    if u > 10.2:
        p, ang = _orbit(u, 10.2, c=(1.9, 0.1, 0.0), R=1.0, w=1.4)
        angs = np.linspace(0, ang, 40)
        G.trail(s3, np.stack([1.9 + 1.0 * np.sin(angs), 0.1 - 1.0 * np.cos(angs), np.zeros(40)], 1), G.C_POS)
        v = np.array([math.cos(ang), math.sin(ang), 0.0])
        G.arrow(m, p, p + np.cross(v, -G.Z3) * 0.8, G.C_F, r=0.05, head=0.24)
    else:
        p = np.array([1.9, -0.9, 0.0])
    G.particle(m, s3, add, p, "+", a=seg(u, 9.8, 10.2))
    G.flush(img, m, s3)
    line(img, "whole wire", 270, 700, u, 6.8, None, style="h2", color=(255, 214, 120))
    line(img, "one particle", 810, 700, u, 10.0, None, style="h2", color=(255, 160, 150))
    pop_in(img, frame_box("MAGNETIC", "FORCE", 46, 46), 270, LOW, u, 8.6)
    pop_in(img, frame_box("LORENTZ", "FORCE", 46, 46), 810, LOW, u, 12.0)
    wipe(img, ribbon("SAME FIELD, TWO VIEWS", 52), CX, TOP, u, T2_SPLIT + 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 3 — lực từ lên đoạn dây: điểm đặt và phương
T3_ON, T3_F = 2.6, 6.4


def _magnet_scene(m, s3, add, u, swing, cur_a, t_field=0.4, a=1.0):
    G.magnet_u(m, a=a)
    G.gap_field(m, s3, a=a * seg(u, t_field, t_field + 0.5))
    c = G.hung_wire(m, s3, swing, a=a)
    G.current_marks(s3, c + (-2.2, 0, 0.12), c + (2.2, 0, 0.12), u, n=8, a=cur_a)
    return c


def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((1.5, 3.6, 14.0), (0, 0.4, -0.8), 38, sy=40)),
                       (4.2, look_at((3.6, 5.2, 12.5), (0, 0.4, -0.6), 38, sy=40)),
                       (D, look_at((5.2, 6.2, 10.8), (0, 0.4, -0.4), 38, sy=40))])
    m, s3 = G.scene(cam, 6, 40)
    swing = 0.42 * out_back(seg(u, 3.2, 4.0))
    c = _magnet_scene(m, s3, add, u, swing, seg(u, T3_ON, T3_ON + 0.3))
    F = np.cross(G.I_K3, G.B_K3)                              # = +z
    if u > T3_F:
        G.arrow(m, c, c + F * 1.7 * out_back(seg(u, T3_F, T3_F + 0.5)), G.C_F, r=0.08, head=0.34)
        s3.glow(add, c, 0.7, G.C_F * 0.5)
    if u > 8.6:
        G.right_angle(s3, c, F, G.I_K3, a=seg(u, 8.6, 8.9))
    if u > 9.4:
        G.right_angle(s3, c + (0.3, 0, 0), F, G.B_K3, a=seg(u, 9.4, 9.7), color=(0.6, 0.8, 1.3))
    G.flush(img, m, s3)
    G.chip_at(img, cam, (0.0, -1.35, 0.35), "N", u, 0.5, dy=0, fg=(200, 30, 30), size=40)
    G.chip_at(img, cam, (0.0, 1.35, 0.35), "S", u, 0.5, dy=0, fg=(30, 60, 200), size=40)
    G.chip_at(img, cam, (0.5, 0.0, -1.2), "B", u, 1.0, dy=-10, dx=-60, fg=G.T_B, size=44)
    G.chip_at(img, cam, c + (1.9, 0.1, 0), "I", u, T3_ON + 0.2, dy=-60, fg=G.T_I, size=44)
    G.chip_at(img, cam, c + F * 1.9, "F", u, T3_F + 0.3, dy=-50, fg=G.T_F, size=44)
    wipe(img, ribbon("FORCE ON A WIRE", 56), CX, TOP, u, 0.3)
    pop_in(img, G.sym_card("F ⊥ wire, F ⊥ B", 58, "direction"), CX, LOW, u, 9.0)
    return impact_shake(u, 3.25, 4.0)


# =====================================================================  KHUNG 4 — độ lớn lực từ và góc θ
T4_ROT = 5.0


def _theta(u):
    """θ giữa dây và đường sức: 90° -> 0° -> 90°."""
    if u < T4_ROT + 0.3:
        return math.pi / 2
    k = in_out_cubic(seg(u, T4_ROT + 0.3, 7.0)) - in_out_cubic(seg(u, 8.4, 9.8))
    return math.pi / 2 * (1 - k)


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((6.0, 6.0, 11.0), (0, 1.0, 0), 38, sy=0)),
                       (D, look_at((8.0, 6.4, 8.6), (0, 1.0, 0), 38, sy=0))])
    m, s3 = G.scene(cam, 6, 40)
    ka = seg(u, 0.2, 0.7)
    for z in np.arange(-2.4, 2.5, 0.8):                      # từ trường đều dọc +x, trong mặt phẳng ngang
        s3.line((-3.2, 0, z), (3.0, 0, z), tuple(G.C_B), px=2.5, a=0.5 * ka)
        G.arrow(m, (2.6, 0, z), (3.3, 0, z), G.C_B, r=0.025, head=0.25, a=0.8 * ka)
    kb = 1 + out_cubic(seg(u, 0.8, 1.8))
    ki = 1 + out_cubic(seg(u, 2.2, 3.2))
    kl = 1 + out_cubic(seg(u, 3.6, 4.6))
    th = _theta(u)
    L = 1.6 * kl
    d = np.array([math.cos(th), 0.0, math.sin(th)])            # chiều dòng điện
    m.draw(cylinder_mesh(0.07, 1.0, 16), xform=Ry(math.pi / 2 - th) @ Rx(math.pi / 2) @ S((1, 2 * L, 1)),
           color=G.C_CU, metal=0.6, alpha=ka)
    G.current_marks(s3, -d * L, d * L, u, n=7, up=(0, 1, 0), a=ka)
    F = np.cross(d, G.X3)                                     # F = I × B, B = +x  -> (0, sinθ, 0)
    mag = 0.22 * kb * ki * kl * abs(math.sin(th))
    Fdir = G.Y3
    G.arrow(m, (0, 0.08, 0), Fdir * (0.08 + mag), G.C_F, r=0.08, head=0.34, a=ka)
    if u > T4_ROT:                                            # cung góc θ
        angs = np.linspace(0, th, 24)
        s3.strip(np.stack([1.1 * np.cos(angs), np.full(24, 0.02), 1.1 * np.sin(angs)], 1), np.array([1.2, 1.2, 1.2]),
                 px=3.0, a=seg(u, T4_ROT, T4_ROT + 0.3))
    G.flush(img, m, s3)
    if u > T4_ROT + 0.2:
        q = cam.p((1.35 * math.cos(th / 2), 0.0, 1.35 * math.sin(th / 2)))
        line(img, "θ", q[0], q[1], u, T4_ROT + 0.2, None, style="h2", color=(240, 240, 250))
    # thanh trượt B, I, L (phần 1) -> đồng hồ sinθ (phần 2)
    ks = seg(u, 0.4, 0.8) * (1 - seg(u, T4_ROT - 0.2, T4_ROT + 0.2))
    if ks > 0:
        for i, (lab, val, col) in enumerate((("B", kb, G.C_B), ("I", ki, G.C_I), ("L", kl, (0.9, 0.6, 0.35)))):
            y = 1250 + 72 * i
            line(img, lab, 180, y, u, 0.4, None, style="h2", color=tuple(int(min(255, c * 200)) for c in col), a=ks)
            img.put(RECT, 560, y, 320, 9, (0.15, 0.17, 0.24), 0.9 * ks, z=4)
            w = 320 * (val - 0.5) / 1.5
            img.put(RECT, 240 + w, y, w, 9, tuple(col), ks, z=2)
            img.put(RECT, 240 + 2 * w, y, 15, 22, (1.0, 1.0, 1.0), ks, z=6)
    kg = seg(u, T4_ROT + 0.2, T4_ROT + 0.6)
    if kg > 0:
        sv = abs(math.sin(th))
        img.put(RECT, CX, 1330, 330, 70, (0.05, 0.06, 0.10), 0.8 * kg, z=12)
        img.put(RECT, 290 + 250 * sv, 1330, 250 * sv + 1, 18, tuple(G.C_F), kg, z=8)
        line(img, "sin θ", 200, 1330, u, T4_ROT + 0.2, None, style="label", color=MUTED, a=kg)
        number(img, "{:.2f}".format(round(sv * 20) / 20), 900, 1330, style="h2", a=kg)
    pop_in(img, formula_card("F = B·I·L·sinθ", 60, label="magnitude"), CX, FORM_Y, u, 0.6)
    pop_in(img, chip("θ = 0° → F = 0", 44, fg=G.T_V), CX, LOW, u, 7.0, 8.3)
    pop_in(img, chip("θ = 90° → F max", 44, fg=G.T_F), CX, LOW, u, 9.8)
    wipe(img, ribbon("HOW STRONG?", 58), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 5 — nắm tay phải: dây thẳng
T5_IN, T5_GRIP, T5_OFF = 3.6, 5.6, 9.0
COMPASS = [(2.1 * math.cos(a), -2.0, 2.1 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]


def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((0.4, 1.4, 12.5), (-0.4, 0.0, 0), 38, sy=0)),
                       (T5_GRIP, look_at((3.0, 1.8, 11.8), (-0.6, 0.3, 0), 38, sy=0)),
                       (T5_OFF + 0.4, look_at((2.0, 6.2, 10.5), (0, -0.4, 0), 38, sy=0)),
                       (D, look_at((-1.0, 7.0, 10.0), (0, -0.4, 0), 38, sy=0))])
    m, s3 = G.scene(cam, 6, 40)
    m.draw(cylinder_mesh(0.09, 1.0, 16), xform=T((0, 0, 0)) @ S((1, 8.0, 1)), color=G.C_CU, metal=0.6)
    G.current_marks(s3, (0, -3.8, 0.0), (0, 3.8, 0.0), u, n=9, up=(1, 0, 0), size=0.16)
    # bàn tay phải bay tới, khép lại quanh dây
    if u > T5_IN and u < T5_OFF + 1.0:
        kf = in_out_cubic(seg(u, T5_IN, T5_GRIP))
        kg = in_out_cubic(seg(u, T5_GRIP - 0.4, T5_GRIP + 0.7))
        pose = G.blend_pose("open", "grip", kg)
        X = G.place_grip("R", G.R_K5, (0, 0.6, 0), scale=1.45)
        X = T(np.array([4.5, 1.2, 1.0]) * (1 - kf)) @ X
        a = 1 - seg(u, T5_OFF, T5_OFF + 0.8)
        hf = G.hand(m, s3, add, "R", pose, X, a=a)
        if u > 6.3:
            G.arrow(m, hf["thumb_tip"] + (0, 0.1, 0), hf["thumb_tip"] + (0, 1.3, 0), G.C_I, r=0.05, head=0.25,
                    a=seg(u, 6.3, 6.7) * a)
    # đường sức tròn: dòng điện +y -> ngược chiều kim đồng hồ nhìn từ trên
    kr = seg(u, T5_OFF + 0.2, T5_OFF + 0.9)
    if kr > 0:
        for i, y in enumerate((-2.0, -0.6, 0.8, 2.2)):
            for j, r in enumerate((0.9, 1.5)):
                G.ring_arrows(s3, (0, y, 0), G.Y3, r, G.C_B, n=4, a=kr * (0.9 - 0.25 * j), phase=u * 0.9)
    kc = in_out_cubic(seg(u, 9.4, 10.6))
    for p in COMPASS:                                         # kim la bàn quay theo đường sức
        p = np.asarray(p)
        tang = np.cross(G.Y3, p / np.linalg.norm(p))
        dirn = np.array([1.0, 0, 0]) * (1 - kc) + tang * kc
        dirn /= np.linalg.norm(dirn)
        m.draw(arrow3d(p, p + dirn * 0.35, 0.03, 0.3, 0.09), color=(1.3, 0.25, 0.22), alpha=seg(u, 1.0, 1.4))
        m.draw(arrow3d(p, p - dirn * 0.35, 0.03, 0.3, 0.09), color=(0.9, 0.9, 0.95), alpha=seg(u, 1.0, 1.4))
    G.flush(img, m, s3)
    G.chip_at(img, cam, (0, 3.3, 0), "I", u, 0.6, dx=70, dy=0, fg=G.T_I, size=44)
    if u < T5_OFF + 0.3:
        G.chip_at(img, cam, (0.0, 2.3, 0.0), "thumb = current", u, 6.6, T5_OFF, dx=0, dy=-60, fg=G.T_I, size=38)
    pop_in(img, chip("fingers = field lines", 44, fg=G.T_B), CX, LOW, u, 10.0)
    wipe(img, ribbon("RIGHT HAND → field", 56), CX, TOP, u, 3.4)
    return 0.0, 0.0


# =====================================================================  KHUNG 6 — nắm tay phải: ống dây
T6_IN, T6_GRIP, T6_THUMB = 1.4, 3.0, 6.0
SOL_L, SOL_R, SOL_N = 5.0, 0.40, 15


def khung6(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((1.2, 3.0, 16.5), (0, -0.6, 0), 38, sy=0)),
                       (T6_THUMB, look_at((-1.6, 3.4, 16.0), (0, -0.6, 0), 38, sy=0)),
                       (D, look_at((0.6, 3.6, 17.0), (0.2, -0.4, 0), 38, sy=0))])
    m, s3 = G.scene(cam, 6, 40)
    m.draw(G.solenoid_mesh(SOL_R, SOL_L, SOL_N), color=G.C_CU, metal=0.6)
    # dòng điện chạy trong vòng dây: chấm vàng trôi dọc dây quấn (quay dương quanh +x)
    th0 = np.linspace(0, 2 * math.pi * SOL_N, 60)[:-1] + u * 2.5
    xs = -SOL_L / 2 + SOL_L * (th0 / (2 * math.pi * SOL_N) % 1.0)
    for x, t in zip(xs, th0):
        p = np.array([x, (SOL_R + 0.05) * math.cos(t), (SOL_R + 0.05) * math.sin(t)])
        if p[2] > -0.1:
            s3.glow(add, p, 0.28, G.C_I * 0.7)
    kh = seg(u, T6_IN, T6_IN + 0.4) * (1 - 0.6 * seg(u, 7.0, 7.8))
    if kh > 0:
        kf = in_out_cubic(seg(u, T6_IN, T6_GRIP))
        kg = in_out_cubic(seg(u, T6_GRIP - 0.4, T6_GRIP + 0.6))
        pose = G.blend_pose("open", "grip", kg)
        X = G.place_grip("R", G.R_K6, (0.15, 0, 0), scale=(SOL_R + 0.07) / G.grip_radius())
        X = T(np.array([0.0, -3.5, -1.0]) * (1 - kf)) @ X
        hf = G.hand(m, s3, add, "R", pose, X, a=kh)
    # đường sức: thẳng trong lòng ống (+x), vòng ra ngoài từ N (+x) về S (−x)
    kl = seg(u, T6_THUMB + 0.2, T6_THUMB + 1.0)
    if kl > 0:
        G.arrow(m, (-SOL_L / 2 - 0.6, 0, 0), (SOL_L / 2 + 0.9, 0, 0), G.C_B, r=0.05, head=0.32, glow=0.8, a=kl)
        for h in (1.2, 1.9):
            for sg in (1, -1):
                s = np.linspace(0, math.pi, 50)
                P = np.stack([(SOL_L / 2 + 0.3) * np.cos(s), sg * (0.25 + (h - 0.25) * np.sin(s)), np.zeros(50)], 1)
                s3.strip(P, G.C_B, px=3.0, a=0.8 * kl)
                i = 25
                tg = P[i + 1] - P[i]
                G.arrow(m, P[i] - tg * 2, P[i] + tg * 3, G.C_B, r=0.03, head=0.22, a=kl)
    G.flush(img, m, s3)
    G.chip_at(img, cam, (SOL_L / 2 + 0.45, 0.0, 0), "N", u, 7.4, dx=40, dy=0, fg=(200, 30, 30), size=52)
    G.chip_at(img, cam, (-SOL_L / 2 - 0.45, 0.0, 0), "S", u, 7.8, dx=-40, dy=0, fg=(30, 60, 200), size=52)
    pop_in(img, chip("fingers = current", 44, fg=G.T_I), CX, LOW, u, 3.2, T6_THUMB - 0.1)
    pop_in(img, chip("thumb = field inside", 44, fg=G.T_B), CX, LOW, u, T6_THUMB + 0.2)
    wipe(img, ribbon("SOLENOID", 58), CX, TOP, u, 0.2)
    return 0.0, 0.0


# =====================================================================  KHUNG 7 — quy tắc bàn tay trái
T7_S1, T7_S2, T7_S3 = 3.4, 6.6, 9.6
HAND7 = np.array([1.15, 0.95, 0.05])      # vị trí cổ tay


def khung7(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((3.4, 4.6, 14.0), (1.2, 0.5, -0.4), 38, sy=0)),
                       (T7_S2, look_at((5.2, 5.6, 12.8), (1.3, 0.6, -0.2), 38, sy=0)),
                       (D, look_at((6.2, 5.0, 12.0), (1.3, 0.5, 0.2), 38, sy=0))])
    m, s3 = G.scene(cam, 6, 40)
    swing = 0.42 * out_back(seg(u, 11.0, 11.8))
    c = _magnet_scene(m, s3, add, u, swing, 1.0, t_field=0.0)
    # bàn tay trái: (1) lòng bàn tay úp đón B, (2) ngón theo I, (3) ngón cái choãi 90° = F
    k1 = in_out_cubic(seg(u, T7_S1, T7_S1 + 1.2))
    k2 = in_out_cubic(seg(u, T7_S2, T7_S2 + 1.2))
    k3 = in_out_cubic(seg(u, T7_S3, T7_S3 + 0.9))
    kin = in_out_cubic(seg(u, 0.6, 2.2))
    R = G.R_K7 @ Rx(-1.3 * (1 - k1)) @ Rz(0.75 * (1 - k2))
    pose = G.blend_pose(G.blend_pose("open", "flat", k1), "left_rule", k3)
    X = T(HAND7 + np.array([2.5, 1.5, 1.0]) * (1 - kin)) @ R @ S(1.15)
    hf = G.hand(m, s3, add, "L", pose, X, a=seg(u, 0.6, 1.0))
    palm = hf["palm"]
    if u > T7_S1:                                            # (1) B đâm vào lòng bàn tay
        a1 = seg(u, T7_S1 + 0.8, T7_S1 + 1.2)
        for dz in (-0.25, 0.25):
            G.arrow(m, palm + (0, -1.3, dz), palm + (0, -0.2, dz), G.C_B, r=0.045, head=0.24, glow=0.9, a=a1)
    if u > T7_S2:                                            # (2) cổ tay -> ngón giữa = I
        a2 = seg(u, T7_S2 + 0.8, T7_S2 + 1.2)
        G.arrow(m, hf["wrist"] + (0, 0.35, 0), hf["mid_tip"] + (0.25, 0.35, 0), G.C_I, r=0.05, head=0.26, glow=0.9,
                a=a2)
    if u > T7_S3:                                            # (3) ngón cái = F, trùng hướng dây văng ra ở K3
        a3 = seg(u, T7_S3 + 0.6, T7_S3 + 1.0)
        tip = hf["thumb_tip"]
        G.arrow(m, tip, tip + hf["thumb_dir"] * 1.2, G.C_F, r=0.07, head=0.32, glow=0.8, a=a3)
        if u > 11.0:
            G.arrow(m, c, c + np.cross(G.I_K3, G.B_K3) * 1.6, G.C_F, r=0.08, head=0.34, a=seg(u, 11.0, 11.4))
    G.flush(img, m, s3)
    pop_in(img, step(1, "field into palm", 40), CX, LOW, u, T7_S1, T7_S2 - 0.35)
    pop_in(img, step(2, "wrist → fingers = current", 40), CX, LOW, u, T7_S2, T7_S3 - 0.35)
    pop_in(img, step(3, "thumb = force", 40), CX, LOW, u, T7_S3)
    wipe(img, ribbon("LEFT HAND → force", 56), CX, TOP, u, 0.3)
    return impact_shake(u, T7_S3 + 0.7, 5.0)
