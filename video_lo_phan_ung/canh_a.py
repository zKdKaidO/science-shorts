"""Khung 1–6: mở đầu (ấm đun nước) · dòng năng lượng · phân hạch · khối lượng thành nhiệt ·
phản ứng dây chuyền + thanh điều khiển · nước làm chậm nơtron.
Mỗi hàm khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem kich_ban.txt).
Chữ trên hình: tiếng Anh. Công thức chỉ hiện, không đọc; tối đa 1 thẻ công thức / khung."""

import math

import numpy as np

from core.engine import W, add_glow, circle, line as draw_line, seg
from core.hoat_hinh import ease_io, in_out_cubic, out_back, out_cubic
from core.design_tokens import CX, MUTED, ZONE_LOW, ZONE_TOP
from core.khong_gian import Scene3, cam_path, drift, look_at
from core.luoi_3d import Mesh3D
from core.the_chu import (GREEN, chip, extrude, formula_card, frame_box, note, pop_in, ribbon, slam, slide, wipe,
                          zigzag)
from core.typography import callout, count, line
from am_thanh.am_thanh import impact_shake
from thu_vien_3d.hat_nhan import burst, nucleons_at, nucleon, nucleus
from thu_vien_3d.hinh_hoc import arrow3d, box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along
import the_gioi as G
from the_gioi import Rx, Ry, Rz, S, T

TOP = ZONE_TOP + 30
FORM_Y = ZONE_TOP + 230        # vị trí thẻ công thức (dưới tiêu đề)
LOW = ZONE_LOW - 30
OVERVIEW = look_at((-14.5, 10.0, 23.5), (0.2, 1.4, 0.0), 38, sy=60)


def on_screen(cam, p, m=60):
    x, y, z = cam.p(p)
    return (x, y) if z > 0 and m < x < W - m and 240 < y < 1650 else None


def chip_at(img, cam, p, text, u, t0, t1=None, dy=-90, fg=(176, 22, 30), size=40, angle=0.0):
    q = on_screen(cam, p, m=-200)
    if q:
        from core.engine import size_of
        im = chip(text, size, fg=fg, angle=angle)
        half = size_of(im)[0] / 2 - 25
        x = min(max(q[0], half + 40), W - half - 40)
        pop_in(img, im, x, q[1] + dy, u, t0, t1)


def scene(cam, fog0=10, fog1=60):
    return Mesh3D(cam, fog0, fog1), Scene3(cam, fog0, fog1)


def flush(img, m, s3):
    m.flush(img)
    s3.flush(img)


# =====================================================================  KHUNG 1 — chiếc ấm khổng lồ
@__import__("functools").lru_cache(maxsize=1)
def kettle_meshes():
    prof = ((0.0, 0.0), (1.15, 0.0), (1.45, 0.45), (1.5, 1.0), (1.35, 1.55), (0.95, 1.95), (0.45, 2.1), (0.0, 2.12))
    body = lathe(prof, 48)
    spout = tube_along(np.array([(1.3, 0.55, 0), (1.9, 0.95, 0), (2.3, 1.6, 0)]), 0.13, 14)
    handle = tube_along(np.array([(-1.35, 1.55, 0)] + [(-1.45 - 0.55 * math.sin(t), 1.0 + 0.6 * math.cos(t), 0)
                                                       for t in np.linspace(0.2, math.pi - 0.2, 10)] +
                                 [(-1.45, 0.45, 0)]), 0.1, 12)
    knob = sphere_mesh(0.18, 20)
    return body, spout, handle, knob


def khung1(img, add, u, D):
    cam = cam_path(u, [
        (0.0, look_at((-21, 13, 27), (-0.6, 1.4, 0.0), 36, sy=40)),
        (5.8, look_at((-13, 8, 19), (-0.9, 1.3, 0.0), 36, sy=40)),
        (8.4, look_at((-10, 6.5, 14), (-1.6, 1.5, 0.0), 36, sy=40)),
        (D, look_at((-6.8, 4.6, 7.2), (-3.4, 1.8, 0.0), 38, sy=40)),
    ])
    m, s3 = scene(cam, 12, 70)
    cut = ease_io(seg(u, 8.6, 10.6))
    k = seg(u, 2.6, 3.4) * (1 - seg(u, 5.8, 6.6))          # nhà lò biến thành chiếc ấm rồi trở lại
    G.plant(m, s3, add, u, cut=cut, flows=("primary", "second", "cool") if cut > 0.3 else (),
            flow_a=seg(u, 9.4, 10.4), spin=u * 2.0, dome=1.0 - k)
    if k > 0:
        body, spout, handle, knob = kettle_meshes()
        X = T((-3.55, 0.05, 0.0)) @ Ry(0.6) @ S(1.6 * (0.85 + 0.15 * k))
        for mesh in (body, spout, handle):
            m.draw(mesh, xform=X, color=(0.92, 0.55, 0.30), alpha=min(0.999, k), metal=0.75, glow=0.05)
        m.draw(knob, xform=X @ T((0, 2.2, 0)), color=(0.2, 0.2, 0.22), alpha=min(0.999, k))
        tip = np.array([-3.55, 0.05, 0.0]) + (Ry(0.6)[:3, :3] @ (np.array([2.3, 1.6, 0.0]) * 1.6))
        for i in range(10):                                  # hơi nước phụt ra từ vòi ấm
            ph = (i / 10 + u * 0.6) % 1.0
            s3.glow(add, tip + np.array([0.6 * ph, 1.6 * ph, 0.2 * math.sin(i)]), 0.4 + 1.2 * ph,
                    np.array([0.6, 0.62, 0.68]) * 0.5 * (1 - ph) * k)
    flush(img, m, s3)

    wipe(img, ribbon("NUCLEAR POWER PLANT", 56), CX, TOP, u, 0.3, 6.3)
    pop_in(img, note("= a giant kettle", 52, w=440, h=150, angle=-4), 730, TOP + 210, u, 3.0, 6.3)
    pop_in(img, frame_box("ONE JOB:", "boil water", 62, 56), CX, TOP, u, 6.6, 9.0)
    wipe(img, zigzag("GRADE 12", "physics inside", 64, 54), CX, LOW, u, 8.6)
    return 0.0, 0.0


# =====================================================================  KHUNG 2 — dòng năng lượng
ORB_KEYS = [(1.7, G.VESSEL), (3.2, G.VESSEL + (0, 0.2, 0)), (4.4, G.SG), (5.3, G.SG + (0, 1.6, 0)),
            (6.4, G.TURB - (0.6, 0, 0)), (7.3, G.GEN), (8.0, G.GEN + (1.35, 0.9, 0))]
ORB_COL = [(1.7, np.array([1.4, 0.25, 0.25])), (3.4, np.array([1.4, 0.55, 0.15])), (5.4, np.array([0.9, 1.0, 1.25])),
           (7.4, G.C_ELEC)]


def _keyed(u, keys):
    if u <= keys[0][0]:
        return np.asarray(keys[0][1], float)
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if u <= t1:
            return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * in_out_cubic(seg(u, t0, t1))
    return np.asarray(keys[-1][1], float)


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, OVERVIEW), (D, look_at((-10.5, 9.5, 17.5), (0.6, 1.3, 0.0), 36, sy=40))])
    m, s3 = scene(cam, 12, 70)
    G.plant(m, s3, add, u, cut=1.0, dim=0.35, flow_a=0.55, spin=max(0.0, u - 5.4) * 3.0,
            bulb=seg(u, 7.9, 8.4), core_glow=1.0 + 0.6 * math.sin(u * 3))
    if 1.5 < u < 8.6:
        p = _keyed(u, ORB_KEYS)
        col = _keyed(u, ORB_COL)
        a = seg(u, 1.5, 1.8) * (1 - seg(u, 8.2, 8.6))
        s3.glow(add, p, 1.5, col * 0.9 * a)
        s3.glow(add, p, 0.5, col * 1.4 * a)
    flush(img, m, s3)

    wipe(img, ribbon("FOLLOW THE ENERGY", 58), CX, TOP, u, 0.3)
    chip_at(img, cam, G.VESSEL + (0, 1.5, 0), "NUCLEAR  ·  Ch.4", u, 2.6, dy=-60, size=36)
    chip_at(img, cam, G.SG + (0, 2.4, 0), "THERMAL  ·  Ch.1", u, 4.3, dy=-60, size=36, fg=(200, 90, 20))
    chip_at(img, cam, G.TURB + (0, 1.1, 0), "MECHANICAL", u, 5.4, dy=-70, size=36, fg=(40, 80, 160))
    chip_at(img, cam, G.GEN + (0.3, -0.9, 0), "ELECTRICAL  ·  Ch.3", u, 7.4, dy=60, size=36, fg=(150, 110, 0))
    slide(img, chip("Nuclear → Heat → Motion → Electricity", 40), CX, LOW, u, 8.4)
    return 0.0, 0.0


# =====================================================================  KHUNG 3 — phân hạch
T3_NUC = 3.7
T3_N_ARRIVE, T3_SPLIT = 8.0, 8.7
T3_NEW_N = 10.6
FRAG_DIR = np.array([1.0, 0.18, 0.1])
NEW_N_DIRS = [np.array(v) / np.linalg.norm(v) for v in ((0.3, 1.0, 0.2), (-0.4, -1.0, 0.3), (0.9, -0.6, -0.2))]


@__import__("functools").lru_cache(maxsize=1)
def fuel_grid():
    return [(x, z) for x in np.linspace(-1.2, 1.2, 7) for z in np.linspace(-1.2, 1.2, 7)]


def _rods(m, a, glow=1.0, highlight=None, cut=0.0):
    for i, (x, z) in enumerate(fuel_grid()):
        hi = i == highlight
        col = (0.75, 0.78, 0.84) if not hi else (0.95, 0.85, 0.65)
        m.draw(cylinder_mesh(0.13, 4.0, 20), xform=T((x, 0, z)), color=col, metal=0.6,
               alpha=a * (1 - 0.7 * cut) if hi else a, glow=0.1 * glow)
        if hi and cut > 0:
            for k in range(14):                          # viên gốm nhiên liệu bên trong thanh
                m.draw(cylinder_mesh(0.105, 0.24, 20), xform=T((x, -1.6 + k * 0.255, z)),
                       color=(0.30, 0.30, 0.34), metal=0.2, alpha=a * cut, glow=0.25 * glow)


def _neutron(s3, add, p, a=1.0, trail=None):
    s3.sphere(p, 0.32, (0.55, 0.62, 0.70), a)
    s3.glow(add, p, 1.6, np.array([0.5, 0.75, 1.3]) * 0.5 * a)
    if trail is not None:
        s3.strip(np.array([p - trail, p]), np.array([0.5, 0.75, 1.3]), px=6, a=0.6 * a, ramp=(0.0, 1.0))


def khung3(img, add, u, D):
    # A: lõi lò -> thanh nhiên liệu -> viên gốm
    if u < T3_NUC + 0.4:
        cam = cam_path(u, [(0.0, look_at((8.5, 7.5, 11.0), (0, 0.3, 0), 38, sy=40)),
                           (2.2, look_at((3.4, 2.2, 9.6), (0.0, 0.2, 1.2), 38, sy=40)),
                           (T3_NUC + 0.4, look_at((1.6, 1.0, 6.4), (0.0, 0.2, 1.2), 38, sy=40))])
        m, s3 = scene(cam, 4, 30)
        a = 1 - seg(u, T3_NUC - 0.2, T3_NUC + 0.4)
        _rods(m, a, 1.0, highlight=27, cut=seg(u, 1.6, 2.4))
        s3.glow(add, (0, 0, 0), 6.0, G.C_CORE * 0.18 * a)
        flush(img, m, s3)
        q = on_screen(cam, (0.0, 1.4, 1.2))
        if q and u < T3_NUC - 0.3:
            callout(img, add, q, (q[0] - 230, q[1] + 300), "fuel rod", u, 1.0, T3_NUC - 0.5, sub="UO₂ ceramic pellets",
                    color=(255, 220, 160))
    # B: cấp hạt nhân
    if u >= T3_NUC - 0.2:
        cam = cam_path(u, [(T3_NUC - 0.2, look_at((0.0, 2.0, 22.0), (0, 0, 0), 38, sy=0)),
                           (T3_SPLIT, look_at((-3.0, 2.5, 17.0), (0, 0, 0), 38, sy=0)),
                           (D, look_at((2.0, 3.0, 25.0), (1.0, 0, 0), 38, sy=0))])
        m, s3 = scene(cam, 14, 60)
        a = seg(u, T3_NUC - 0.2, T3_NUC + 0.5) * (1 - 0.7 * seg(u, 12.0, 12.6))
        if u < T3_SPLIT:
            wob = math.sin(max(0.0, u - T3_N_ARRIVE) * 30) * 0.06 * seg(u, T3_N_ARRIVE, T3_SPLIT)
            stretch = 1 + 0.35 * seg(u, T3_N_ARRIVE + 0.2, T3_SPLIT)
            P, isp, sh = nucleons_at("U-235", (0, 0, 0), 0.34, yaw=u * 0.3, pitch=0.3)
            P = P * np.array([stretch + wob, 1 / math.sqrt(stretch) - wob, 1.0])
            r = np.linalg.norm(P, axis=1)
            keep = r > r.max() - 1.0
            for i in np.nonzero(keep)[0]:
                nucleon(s3, P[i], isp[i], 0.34, a, sh[i])
            s3.glow(add, (0, 0, 0), 7.0, np.array([0.55, 0.5, 0.65]) * 0.25 * a)
            # nơtron chậm bay tới
            if u > 5.4:
                k = out_cubic(seg(u, 5.4, T3_N_ARRIVE))
                p = np.array([-12.0, 3.0, 0.0]) * (1 - k) + np.array([-2.1, 0.3, 0.0]) * k
                _neutron(s3, add, p, a * (1 - seg(u, T3_N_ARRIVE - 0.1, T3_N_ARRIVE + 0.1)),
                         trail=np.array([-1.5, 0.4, 0.0]))
        else:
            e = out_cubic(seg(u, T3_SPLIT, T3_SPLIT + 3.0))
            nucleus(s3, add, "Ba-141", -FRAG_DIR * (1.3 + 1.5 * e), 0.30, a, yaw=u, glow=0.3)
            nucleus(s3, add, "Kr-92", FRAG_DIR * (1.2 + 1.8 * e), 0.30, a, yaw=-u, glow=0.3)
            burst(s3, add, (0, 0, 0), seg(u, T3_SPLIT, T3_SPLIT + 1.4), 1.2, a=a)
            if u > T3_NEW_N - 1.4:
                for d in NEW_N_DIRS:
                    k = out_cubic(seg(u, T3_NEW_N - 1.4, T3_NEW_N + 1.6))
                    _neutron(s3, add, d * (0.8 + 4.6 * k), a, trail=d * 1.6)
        flush(img, m, s3)
        if T3_SPLIT - 0.2 > u > 4.4:
            q = on_screen(cam, (-1.6, -0.6, 0))
            if q:
                callout(img, add, q, (q[0] - 60, q[1] + 380), "U-235", u, 4.4, T3_SPLIT - 0.2, sub="92 p + 143 n",
                        color=(255, 200, 150))
    if u >= 12.0:                       # độ hụt khối: hai cột khối lượng trước / sau
        _mass_bars(img, add, u)

    wipe(img, ribbon("FISSION", 62), CX, TOP, u, T3_NUC)
    pop_in(img, formula_card("n + U-235 → X + Y + (2–3) n", 46, label="Ch.4 · nuclear fission"), CX, FORM_Y,
           u, 9.2)
    return impact_shake(u, T3_SPLIT, 7.0)


def _mass_bars(img, add, u):
    from core.engine import RECT
    k = out_cubic(seg(u, 12.0, 12.8))
    base = 1430
    for i, (x, h, lab) in enumerate(((380, 330, "before"), (700, 300, "after"))):
        hh = h * k
        img.put(RECT, x, base - hh / 2, 70, hh / 2, (0.85, 0.87, 0.92) if i == 0 else (0.55, 0.75, 1.0), 0.95, z=10)
        line(img, lab, x, base + 45, u, 12.2, None, style="label", color=MUTED)
    if u > 12.9:
        f = 0.6 + 0.4 * math.sin(u * 9)
        img.put(RECT, 700, base - 315, 70, 15 * k, (1.3, 0.35, 0.3), f, z=4)
        add_glow(add, 700, base - 315, 220, np.array([1.2, 0.35, 0.3]) * 0.25 * f)
        line(img, "Δm", 820, base - 315, u, 12.9, None, style="h2", color=(255, 120, 110), align="left")


# =====================================================================  KHUNG 4 — khối lượng thành nhiệt
LAT = [(x, y) for x in np.linspace(-2.5, 2.5, 6) for y in np.linspace(-2.0, 2.0, 5)]
T4_SCALE = 6.3


def khung4(img, add, u, D):
    if u < T4_SCALE + 0.4:
        cam = cam_path(u, [(0.0, look_at((0.0, 1.0, 16.0), (0, 0, 0), 38, sy=-60)),
                           (T4_SCALE + 0.4, look_at((2.5, 2.0, 14.0), (0, 0, 0), 38, sy=-60))])
        m, s3 = scene(cam, 10, 40)
        a = 1 - seg(u, T4_SCALE - 0.1, T4_SCALE + 0.4)
        heat = seg(u, 1.2, 5.6)
        burst(s3, add, (0, 0, 0), seg(u, 0.3, 1.6), 1.3, a=a)
        e = out_cubic(seg(u, 0.6, 3.2))
        for j, (d, name) in enumerate(((np.array([-1.0, 0.1, 0]), "Ba-141"), (np.array([1.0, -0.1, 0]), "Kr-92"))):
            nucleus(s3, add, name, d * (0.6 + 3.2 * e), 0.16, a * (1 - seg(u, 3.4, 4.2)), yaw=u, glow=0.8)
        for i, (x, y) in enumerate(LAT):
            if abs(x) < 0.6 and abs(y) < 0.6:
                continue
            amp = 0.05 + 0.22 * heat * (1.0 if abs(y) < 1.2 else 0.7)
            jx = amp * math.sin(u * 23 + i * 1.7)
            jy = amp * math.cos(u * 19 + i * 2.3)
            col = np.array([0.45, 0.60, 0.85]) * (1 - heat) + np.array([1.05, 0.55, 0.30]) * heat
            s3.sphere((x + jx, y + jy, 0.0), 0.28, tuple(col), a)
        flush(img, m, s3)
        count(img, 0, 200, CX, LOW - 40, u, 2.4, dur=2.2, unit="MeV", t1=T4_SCALE - 0.2)
        line(img, "per fission", CX, LOW + 45, u, 2.8, T4_SCALE - 0.2, style="label", color=MUTED)
        pop_in(img, note("heat = atoms jiggling", 50, w=500, h=150, angle=-3), CX, FORM_Y, u, 4.4, T4_SCALE - 0.2)
    else:
        cam = cam_path(u, [(T4_SCALE, look_at((0.0, 4.0, 15.5), (0, 1.1, 0), 38, sy=60)),
                           (D, look_at((-2.2, 3.6, 14.5), (0, 1.1, 0), 38, sy=60))])
        m, s3 = scene(cam, 10, 40)
        a = seg(u, T4_SCALE, T4_SCALE + 0.6)
        heap = out_cubic(seg(u, 11.2, 12.8))
        tilt = 0.28 * (1 - heap) - 0.0
        _balance(m, s3, add, a, tilt, heap, u)
        flush(img, m, s3)
        q = on_screen(cam, (-2.2, 1.0 - 2.2 * math.sin(tilt), 0))
        if q:
            pop_in(img, chip("1 g U-235", 44), max(q[0], 230), q[1] - 120, u, 7.6)
        pop_in(img, frame_box("≈ 3 TONNES", "of coal", 62, 56), 760, TOP + 230, u, 12.8)
    pop_in(img, formula_card("E = Δm·c²", 62, label="Ch.4 · mass defect"), CX, FORM_Y, u, 0.9, 4.1)
    wipe(img, ribbon("MASS → ENERGY → HEAT", 52), CX, TOP, u, 0.3, T4_SCALE - 0.2)
    wipe(img, ribbon("ENERGY DENSITY", 56), CX, TOP, u, T4_SCALE + 0.2)
    return impact_shake(u, 12.8, 5.0)


@__import__("functools").lru_cache(maxsize=1)
def coal_heap():
    rng = np.random.default_rng(3)
    pts = []
    for layer_ in range(6):
        r = 0.92 - layer_ * 0.15
        n = max(1, int(20 * r * r))
        for i in range(n):
            ang = rng.uniform(0, 2 * math.pi)
            rr = r * math.sqrt(rng.uniform(0, 1))
            pts.append((rr * math.cos(ang), 0.17 + layer_ * 0.2, rr * math.sin(ang), rng.uniform(0.14, 0.2)))
    return pts


def _balance(m, s3, add, a, tilt, heap, u):
    m.draw(box_mesh((0.35, 2.0, 0.35), 0.04), xform=T((0, 1.0, 0)), color=(0.55, 0.58, 0.64), metal=0.5, alpha=a)
    beam = T((0, 2.05, 0)) @ Rz(tilt)
    m.draw(box_mesh((4.8, 0.14, 0.3), 0.04), xform=beam, color=(0.78, 0.80, 0.85), metal=0.6, alpha=a)
    for side in (-1, 1):
        end = beam @ np.array([side * 2.2, 0, 0, 1.0])
        pan_y = end[1] - 1.1
        m.draw(cylinder_mesh(0.03, 1.1, 8), xform=T((end[0], end[1] - 0.55, 0)), color=(0.6, 0.62, 0.68), alpha=a)
        m.draw(cylinder_mesh(1.0, 0.08, 40), xform=T((end[0], pan_y, 0)), color=(0.70, 0.72, 0.78), metal=0.5,
               alpha=a)
        if side < 0:
            m.draw(cylinder_mesh(0.18, 0.2, 24), xform=T((end[0], pan_y + 0.14, 0)), color=(0.35, 0.36, 0.40),
                   alpha=a, glow=0.3)
            s3.glow(add, (end[0], pan_y + 0.2, 0), 0.9, np.array([1.2, 0.7, 0.3]) * 0.5 * a)
        elif heap > 0:
            for (x, y, z, r) in coal_heap():
                m.draw(sphere_mesh(round(r, 2), 10), xform=T((end[0] + x, pan_y + y * heap, z)),
                       color=(0.13, 0.13, 0.15), metal=0.4, alpha=a)


# =====================================================================  KHUNG 5 — phản ứng dây chuyền + thanh điều khiển
GENS = [(0.5, 1), (1.3, 2), (2.1, 4), (2.9, 8)]
T5_PANELS, T5_K1 = 4.0, 6.6
T5_RODS, T5_DOWN = 10.0, 12.9


def _tree_pos(g, i):
    n = 2 ** g
    return np.array([(i - (n - 1) / 2) * (5.2 / max(n, 2)) * (1.0 if g < 3 else 1.05), 2.2 - g * 2.0, 0.0])


def khung5(img, add, u, D):
    if u < T5_PANELS + 0.3:
        cam = look_at((-1.0, 1.5, 15.0), (0.0, -0.2, 0), 38, sy=60)
        m, s3 = scene(cam, 10, 40)
        a = 1 - seg(u, T5_PANELS - 0.2, T5_PANELS + 0.3)
        for g, (t, n) in enumerate(GENS):
            k = seg(u, t, t + 0.35)
            if k <= 0:
                continue
            for i in range(n):
                p = _tree_pos(g, i)
                m.draw(sphere_mesh(0.34, 24), xform=T(p), color=(0.95, 0.55, 0.3), metal=0.2, alpha=a * k)
                s3.glow(add, p, 1.6, np.array([1.2, 0.5, 0.25]) * 0.3 * a * k)
                if g > 0:
                    par = _tree_pos(g - 1, i // 2)
                    q = par + (p - par) * out_cubic(k)
                    s3.line(par, q, (0.5, 0.75, 1.3), px=3, a=0.8 * a)
                    s3.glow(add, q, 0.6, np.array([0.5, 0.75, 1.3]) * 0.8 * a * (1 - k * 0.6))
        flush(img, m, s3)
        wipe(img, ribbon("CHAIN REACTION", 58), CX, TOP, u, 0.3, T5_PANELS - 0.2)
    elif u < T5_RODS + 0.3:
        _k_panels(img, add, u)
        wipe(img, ribbon("NEUTRON MULTIPLICATION k", 50), CX, TOP, u, T5_PANELS + 0.1, T5_RODS - 0.2)
        pop_in(img, formula_card("k = 1", 70, label="reactor: steady"), CX, LOW, u, T5_K1, T5_RODS - 0.2)
    if u >= T5_RODS - 0.2:
        cam = cam_path(u, [(T5_RODS - 0.2, look_at((8.0, 8.0, 12.5), (0, 0.6, 0), 38, sy=40)),
                           (D, look_at((5.0, 6.5, 12.5), (0, 0.4, 0), 38, sy=40))])
        m, s3 = scene(cam, 6, 30)
        a = seg(u, T5_RODS - 0.2, T5_RODS + 0.4)
        _rods(m, a, 1.0)
        down = in_out_cubic(seg(u, T5_DOWN, T5_DOWN + 1.6))
        for (x, z) in ((-0.8, -0.8), (0.8, -0.8), (-0.8, 0.8), (0.8, 0.8)):
            xx, zz = x * 0.75 + 0.2, z * 0.75 + 0.2
            m.draw(cylinder_mesh(0.11, 4.0, 18), xform=T((xx, 4.3 - 3.9 * down, zz)), color=(0.20, 0.21, 0.24),
                   metal=0.6, alpha=a)
        rng = np.random.default_rng(int(u * 12))
        rate = 1.0 - 0.75 * down
        for i in range(26):
            ph = (i / 26 + u * 0.9) % 1.0
            if (i * 0.37) % 1.0 > rate:
                continue
            p = np.array([math.sin(i * 2.1 + u) * 1.3, -1.6 + 3.4 * ph, math.cos(i * 1.3 + u * 0.7) * 1.3])
            s3.glow(add, p, 0.35, np.array([0.5, 0.75, 1.3]) * 0.9 * a)
        s3.glow(add, (0, 0, 0), 6.0, G.C_CORE * 0.2 * a * (1 - 0.6 * down))
        flush(img, m, s3)
        wipe(img, ribbon("CONTROL RODS", 58), CX, TOP, u, T5_RODS)
        pop_in(img, chip("boron absorbs neutrons", 44, angle=-2), CX, LOW, u, 11.2)
    return 0.0, 0.0


def _k_panels(img, add, u):
    xs = (230, 540, 850)
    data = ((4, 2, 1, 0), (2, 2, 2, 2), (1, 2, 4, 8))
    labels = ("k < 1", "k = 1", "k > 1")
    sub = ("dies out", "steady", "runs away")
    for j, (x, counts) in enumerate(zip(xs, data)):
        t0 = T5_PANELS + 0.3 * j
        k = seg(u, t0, t0 + 0.4)
        if k <= 0:
            continue
        hi = j == 1 and u >= T5_K1
        col = (0.95, 0.30, 0.30) if hi else (0.35, 0.40, 0.55)
        from core.engine import RECT
        img.put(RECT, x, 900, 140, 330, (0.07, 0.08, 0.12), 0.85 * k, z=22)
        draw_line(img, (x - 140, 570), (x + 140, 570), col, 4, k)
        draw_line(img, (x - 140, 1230), (x + 140, 1230), col, 4, k)
        for g, n in enumerate(counts):
            tg = t0 + 0.4 + g * 0.45
            kg = seg(u, tg, tg + 0.3)
            y = 680 + g * 150
            for i in range(n):
                xx = x + (i - (n - 1) / 2) * 30
                circle(img, (xx, y), 11, (1.0, 0.6, 0.3), 0, kg * k)
                add_glow(add, xx, y, 40, np.array([1.0, 0.5, 0.2]) * 0.2 * kg)
        pop_in(img, chip(labels[j], 40, fg=(176, 22, 30) if hi or j != 1 else (60, 60, 70)), x, 520, u, t0)
        line(img, sub[j], x, 1290, u, t0 + 0.3, None, style="label", color=(255, 140, 130) if hi else MUTED)


# =====================================================================  KHUNG 6 — nước làm chậm nơtron
HITS = [(4.0, np.array([-2.4, 1.2, 0.3])), (5.0, np.array([-0.4, -0.2, -0.2])), (6.0, np.array([1.4, 0.9, 0.2])),
        (7.2, np.array([2.6, -0.4, 0.0]))]
START6 = np.array([-7.5, 3.0, 0.5])
SPEED6 = [1.0, 0.55, 0.3, 0.15, 0.07]


@__import__("functools").lru_cache(maxsize=1)
def molecules():
    rng = np.random.default_rng(6)
    out = []
    for x in np.linspace(-4.5, 4.5, 6):
        for y in np.linspace(-2.6, 2.6, 5):
            p = np.array([x + rng.uniform(-0.4, 0.4), y + rng.uniform(-0.3, 0.3), rng.uniform(-1.0, 1.0)])
            ang = rng.uniform(0, 2 * math.pi)
            out.append((p, ang))
    return out


def _neutron_pos(u):
    pts = [START6] + [h[1] for h in HITS]
    ts = [2.0] + [h[0] for h in HITS]
    if u <= ts[0]:
        return START6, 0
    for i in range(len(ts) - 1):
        if u <= ts[i + 1]:
            return pts[i] + (pts[i + 1] - pts[i]) * seg(u, ts[i], ts[i + 1]), i
    d = np.array([1.0, -0.3, 0.0])
    return pts[-1] + d * 0.5 * (u - ts[-1]), len(ts) - 1


def khung6(img, add, u, D):
    if u < 9.9:
        cam = cam_path(u, [(0.0, look_at((0.0, 2.0, 15.0), (0, 0.3, 0), 38, sy=40)),
                           (9.9, look_at((-3.0, 2.5, 13.0), (0, 0.3, 0), 38, sy=40))])
        m, s3 = scene(cam, 10, 40)
        a = 1 - seg(u, 7.9, 8.4)
        for j, (p, ang) in enumerate(molecules()):
            kick = np.zeros(3)
            for t, hp in HITS:
                if np.linalg.norm(hp - p) < 0.8 and u > t:
                    kick = (hp - p + np.array([0.6, 0.3, 0])) * 0.8 * out_cubic(seg(u, t, t + 1.0))
            m.draw(sphere_mesh(0.30, 20), xform=T(p), color=(0.85, 0.28, 0.25), metal=0.2, alpha=a)
            for s_ in (-1, 1):
                h = p + np.array([math.cos(ang + s_ * 0.9) * 0.36, math.sin(ang + s_ * 0.9) * 0.36, 0.1])
                m.draw(sphere_mesh(0.17, 16), xform=T(h + (kick if s_ == 1 else 0)), color=(0.92, 0.93, 0.96),
                       alpha=a)
        for t, hp in HITS:                                    # nguyên tử H đứng đúng chỗ va chạm
            m.draw(sphere_mesh(0.17, 16), xform=T(hp + (np.array([0.5, 0.3, 0]) * out_cubic(seg(u, t, t + 1.0)))),
                   color=(0.95, 0.96, 1.0), alpha=a, glow=0.2 if u > t else 0.0)
        if u > 1.8:
            p, i = _neutron_pos(u)
            _neutron(s3, add, p, a * seg(u, 1.8, 2.2))
            nxt = HITS[i][1] if i < len(HITS) else p + np.array([1.0, -0.3, 0])
            d = nxt - p
            d = d / (np.linalg.norm(d) + 1e-9)
            L = 0.6 + 2.6 * SPEED6[i]
            m.draw(arrow3d(p + d * 0.4, p + d * (0.4 + L), 0.06, 0.3, 0.16), color=(0.35, 0.8, 1.2), alpha=a,
                   glow=0.3)
            for t, hp in HITS:
                if 0 < u - t < 0.4:
                    s3.glow(add, hp, 2.0, np.array([1.0, 1.0, 1.2]) * (1 - (u - t) / 0.4))
        flush(img, m, s3)
        if u > 8.3:
            _billiard(img, add, u)
    else:
        cam = cam_path(u, [(9.9, look_at((7.0, 5.0, 10.5), (0, 0.3, 0), 38, sy=40)),
                           (D, look_at((4.5, 4.0, 11.0), (0, 0.6, 0), 38, sy=40))])
        m, s3 = scene(cam, 6, 30)
        a = seg(u, 9.9, 10.4)
        _rods(m, a, 1.0)
        for i in range(70):
            ph = (i / 70 + u * 0.25) % 1.0
            x = (i * 0.618 % 1.0) * 2.8 - 1.4
            z = (i * 0.381 % 1.0) * 2.8 - 1.4
            col = G.C_SECOND * (1 - ph) + G.C_PRIMARY * ph
            s3.glow(add, (x, -2.0 + 4.0 * ph, z), 0.3, col * 0.9 * a)
        flush(img, m, s3)

    wipe(img, ribbon("WATER: TWO JOBS", 56), CX, TOP, u, 0.3, 9.6)
    pop_in(img, chip("fast  →  slow", 44, angle=-3), 330, TOP + 190, u, 4.0, 9.6)
    pop_in(img, frame_box("SLOWS NEUTRONS", "+ carries heat away", 56, 48), CX, TOP, u, 10.0)
    return 0.0, 0.0


def _billiard(img, add, u):
    """Hai hòn bi cùng khối lượng va thẳng: bi đang chạy dừng lại, bi đứng yên chạy đi."""
    y = 1000
    t = seg(u, 8.6, 9.8)
    hit = 0.45
    k = seg(u, 8.3, 8.6) * (1 - seg(u, 9.7, 10.0))
    xa = 180 + 250 * min(t, hit) / hit
    xb = 550 + (0 if t < hit else 350 * (t - hit) / (1 - hit))
    circle(img, (xa, y), 60, (0.55, 0.62, 0.70), 0, k)
    circle(img, (xb, y), 60, (0.95, 0.95, 1.0), 0, k)
    add_glow(add, xa, y, 200, np.array([0.4, 0.6, 1.2]) * 0.3 * k)
    lab_a = "neutron" if t < hit else "stops"
    line(img, lab_a, xa, y + 100, u, 8.6, None, style="label", color=(150, 200, 255), a=k)
    line(img, "H nucleus", xb, y + 100, u, 8.6, None, style="label", color=MUTED, a=k)
    if t < hit:
        draw_line(img, (xa - 150, y), (xa - 75, y), (0.6, 0.8, 1.2), 5, k)
    elif t < 1:
        draw_line(img, (xb - 150, y), (xb - 75, y), (0.6, 0.8, 1.2), 5, k)
