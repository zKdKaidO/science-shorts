"""Khung 7–12: vòng sơ cấp (nóng mà không sôi) · bộ sinh hơi · tua bin · máy phát · bình ngưng + hiệu suất ·
toàn cảnh + kết."""

import math

import numpy as np

from core.engine import RECT, add_glow, circle, line as draw_line, polyline, seg
from core.hoat_hinh import ease_io, in_out_cubic, out_cubic
from core.design_tokens import CX, MUTED
from core.khong_gian import cam_path, look_at
from core.the_chu import (GREEN, chip, extrude, formula_card, frame_box, note, pop_in, ribbon, slam, slide, strike,
                          wipe, zigzag)
from core.typography import callout, count, line
from thu_vien_3d.hinh_hoc import box_mesh, cylinder_mesh, lathe, sphere_mesh, tube_along, arrow3d
import the_gioi as G
from the_gioi import Rx, Ry, Rz, S, T, X_AXIS
from canh_a import FORM_Y, LOW, OVERVIEW, TOP, chip_at, flush, on_screen, scene


# =====================================================================  KHUNG 7 — vòng sơ cấp: nóng mà không sôi
T7_GAUGE, T7_GRAPH = 6.6, 8.3
BOIL = [(1, 100), (10, 180), (25, 224), (50, 264), (100, 311), (155, 345)]       # (bar, °C) nước bão hoà


def _thermo(img, add, u, x, y, t0, val):
    k = seg(u, t0, t0 + 0.4)
    if k <= 0:
        return
    img.put(RECT, x, y, 24, 210, (0.85, 0.87, 0.92), 0.9 * k, z=24)
    circle(img, (x, y + 230), 44, (0.85, 0.87, 0.92), 0, k)
    lev = out_cubic(seg(u, t0 + 0.3, t0 + 2.6))
    h = 380 * lev
    img.put(RECT, x, y + 200 - h / 2, 13, h / 2 + 10, (1.2, 0.35, 0.2), k, z=13)
    circle(img, (x, y + 230), 32, (1.2, 0.35, 0.2), 0, k)
    add_glow(add, x, y + 230, 160, np.array([1.0, 0.3, 0.1]) * 0.3 * k)
    count(img, 0, val, x, y - 280, u, t0 + 0.3, dur=2.3, unit="°C", style="h1")


def _gauge(img, add, u, x, y, t0, val, vmax=200):
    k = seg(u, t0, t0 + 0.4)
    if k <= 0:
        return
    circle(img, (x, y), 150, (0.07, 0.08, 0.12), 0, 0.9 * k)
    circle(img, (x, y), 150, (0.85, 0.87, 0.92), 6, k)
    for i in range(11):
        a = math.radians(225 - 270 * i / 10)
        draw_line(img, (x + 120 * math.cos(a), y - 120 * math.sin(a)), (x + 138 * math.cos(a), y - 138 * math.sin(a)),
                  (0.7, 0.74, 0.82), 3, k)
    v = val * out_cubic(seg(u, t0 + 0.3, t0 + 1.6))
    a = math.radians(225 - 270 * v / vmax)
    draw_line(img, (x, y), (x + 115 * math.cos(a), y - 115 * math.sin(a)), (1.2, 0.3, 0.25), 7, k)
    circle(img, (x, y), 14, (0.9, 0.9, 0.95), 0, k)
    count(img, 0, val, x, y + 205, u, t0 + 0.3, dur=1.3, unit="bar", style="h1")


def _boil_graph(img, add, u):
    """Nhiệt độ sôi của nước theo áp suất (đồ thị nhỏ, chấm chạy từ 1 bar lên 155 bar)."""
    x0, x1, y0, y1 = 170, 910, 1500, 1060
    k = seg(u, T7_GRAPH, T7_GRAPH + 0.5)
    img.put(RECT, CX, 1270, 470, 330, (0.03, 0.04, 0.08), 0.82 * k, z=26)        # nền tối cho đồ thị
    draw_line(img, (x0, y0), (x1, y0), (0.55, 0.6, 0.72), 3, k)
    draw_line(img, (x0, y0), (x0, y1 - 30), (0.55, 0.6, 0.72), 3, k)
    line(img, "pressure (bar)", x1 - 110, y0 + 45, u, T7_GRAPH + 0.2, None, style="caption", color=MUTED)
    line(img, "boiling point (°C)", x0 + 140, y1 - 60, u, T7_GRAPH + 0.2, None, style="caption", color=MUTED)
    ps = np.linspace(1, 155, 120)
    ts = np.interp(ps, [b[0] for b in BOIL], [b[1] for b in BOIL])
    X = x0 + (x1 - x0) * ps / 160
    Y = y0 - (y0 - y1) * (ts - 80) / 280
    p = in_out_cubic(seg(u, T7_GRAPH + 0.6, 13.6))
    n = max(2, int(len(X) * p))
    polyline(img, list(zip(X[:n], Y[:n])), (0.45, 0.75, 1.2), 5, k)
    circle(img, (X[n - 1], Y[n - 1]), 13, (1.2, 0.45, 0.25), 0, k)
    add_glow(add, X[n - 1], Y[n - 1], 90, np.array([1.0, 0.4, 0.2]) * 0.35 * k)
    if u > 8.9:
        line(img, "1 bar · 100 °C", X[0] + 10, Y[0] - 40, u, 8.9, None, style="label", color=(150, 200, 255),
             align="left")
    if u > 13.6:
        line(img, "155 bar · ~345 °C", X[-1] - 10, Y[-1] - 45, u, 13.6, None, style="label", color=(255, 160, 120),
             align="right")


def khung7(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((-10.5, 5.5, 10.5), (-3.3, 1.6, 0.0), 36, sy=-120)),
                       (D, look_at((-8.0, 6.5, 12.0), (-3.0, 1.6, 0.0), 36, sy=-120))])
    m, s3 = scene(cam, 10, 50)
    G.plant(m, s3, add, u, cut=1.0, focus="primary", flows=("primary",), spin=u * 2, dim=0.3)
    flush(img, m, s3)
    if u < T7_GRAPH - 0.1:
        _thermo(img, add, u, 880, 1080, 1.6, 320)
        _gauge(img, add, u, 270, 1130, T7_GAUGE, 155)
    else:
        _boil_graph(img, add, u)
    wipe(img, ribbon("PRIMARY LOOP", 58), CX, TOP, u, 0.3)
    pop_in(img, formula_card("Q = m·c·Δt", 60, label="Ch.1 · heat"), CX, FORM_Y, u, 1.4, 6.4)
    pop_in(img, chip("still liquid!", 46, angle=-4), 720, FORM_Y + 170, u, 4.9, 8.1)
    pop_in(img, frame_box("HIGH PRESSURE", "= higher boiling point", 52, 44), CX, FORM_Y, u, 8.4)
    return 0.0, 0.0


# =====================================================================  KHUNG 8 — bộ sinh hơi
U_TUBES = [(-0.45, 0.0), (-0.22, 0.25), (0.0, -0.25), (0.22, 0.25), (0.45, 0.0)]


def _u_path(x, z, w=0.16, h=2.6):
    top = [(x + w * math.cos(t), -1.4 + h + w * math.sin(t) * 1.4, z) for t in np.linspace(math.pi, 0, 9)]
    return np.array([(x - w, -1.9, z), (x - w, -1.4 + h, z)] + top + [(x + w, -1.9, z)])


def khung8(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((4.5, 2.5, 7.5), (0, 0.6, 0), 40, sy=60)),
                       (8.0, look_at((-1.5, 1.8, 7.8), (0, 0.8, 0), 40, sy=60)),
                       (D, look_at((-4.5, 3.0, 6.5), (0, 1.0, 0), 40, sy=60))])
    m, s3 = scene(cam, 6, 30)
    m.draw(cylinder_mesh(1.25, 4.6, 48), xform=T((0, 0.3, 0)), color=(0.70, 0.75, 0.82), alpha=0.18, metal=0.3)
    level = 0.7
    m.draw(cylinder_mesh(1.18, 1.95 + level, 48), xform=T((0, -1.95 + (1.95 + level) / 2 + 0.0, 0)),
           color=(0.20, 0.42, 0.85), alpha=0.28)
    for x, z in U_TUBES:
        P = _u_path(x, z)
        m.draw(tube_along(P, 0.07, 10), color=(1.0, 0.45, 0.16), glow=0.25, metal=0.3)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        for i in range(9):                                        # nước sơ cấp chảy trong ống chữ U
            s = ((i / 9 + u * 0.25) % 1.0) * L[-1]
            p = np.array([np.interp(s, L, P[:, j]) for j in range(3)])
            s3.glow(add, p, 0.28, G.C_PRIMARY * 0.9)
    boil = seg(u, 8.3, 9.4)
    rng = np.random.default_rng(8)
    for i in range(60):                                           # bọt khí -> hơi
        x, z = rng.uniform(-0.9, 0.9), rng.uniform(-0.9, 0.9)
        ph = (rng.uniform() + u * 0.35) % 1.0
        y = -1.5 + 4.4 * ph
        r = 0.05 + 0.12 * ph
        if y < level:
            s3.glow(add, (x, y, z), r * 2.2, np.array([0.7, 0.85, 1.2]) * 0.6 * boil)
        else:
            s3.glow(add, (x * 0.7, y, z * 0.7), 0.5 + 0.6 * ph, np.array([0.75, 0.8, 0.9]) * 0.25 * boil * (1 - ph * 0.5))
    if 4.3 < u < 8.6:                                            # nhiệt truyền qua thành ống
        k = seg(u, 4.3, 4.8) * (1 - seg(u, 8.1, 8.6))
        for x, z in U_TUBES[::2]:
            p0 = np.array([x + 0.12, -0.4, z])
            m.draw(arrow3d(p0, p0 + np.array([0.42, 0.18, 0.15]), 0.03, 0.12, 0.07), color=(1.3, 0.55, 0.2),
                   alpha=k, glow=0.6)
    m.draw(tube_along(np.array([(0, 2.6, 0), (0, 3.2, 0), (2.4, 3.2, 0)]), 0.18, 16), color=(0.82, 0.86, 0.92),
           metal=0.4)
    for i in range(10):
        s = (i / 10 + u * 0.4) % 1.0
        p = np.array([0, 2.6 + 0.6 * min(1, s * 3), 0]) + np.array([2.4 * max(0, s * 1.5 - 0.5), 0, 0])
        s3.glow(add, p, 0.35, G.C_STEAM * 0.6 * boil)
    flush(img, m, s3)

    wipe(img, ribbon("STEAM GENERATOR", 56), CX, TOP, u, 0.3)
    q = on_screen(cam, (-0.45, 0.6, 0))
    if q and 1.4 < u < 11.4:
        callout(img, add, q, (q[0] - 160, q[1] + 300), "primary · hot", u, 1.6, 11.4, color=(255, 160, 100))
    q = on_screen(cam, (0.9, -1.0, 0.5))
    if q and 5.8 < u < 11.4:
        callout(img, add, q, (q[0] - 260, q[1] + 230), "secondary · boils", u, 6.0, 11.4, color=(140, 190, 255))
    pop_in(img, formula_card("Q = L·m", 64, label="Ch.1 · latent heat"), CX, FORM_Y, u, 9.4, 11.5)
    pop_in(img, frame_box("NO MIXING", "radioactivity stays in primary", 60, 40), CX, FORM_Y, u, 11.7)
    return 0.0, 0.0


# =====================================================================  KHUNG 9 — tua bin
def _rpm(u):
    return 1500 * out_cubic(seg(u, 1.7, 9.0))


def khung9(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((-8.5, 3.6, 8.5), (0, 0, 0), 40, sy=0)),
                       (5.0, look_at((-2.0, 4.2, 10.5), (0.2, 0, 0), 40, sy=0)),
                       (D, look_at((5.5, 3.2, 9.5), (0.5, 0, 0), 40, sy=0))])
    m, s3 = scene(cam, 6, 30)
    ang = 0.0
    for t in np.linspace(0, u, 40):                           # góc quay = tích phân tốc độ (tăng dần)
        ang += _rpm(t) / 60 * 2 * math.pi * (u / 40) * 0.02
    m.draw(G.turbine_mesh(), xform=X_AXIS @ Ry(ang) @ S(1.45), color=(0.82, 0.84, 0.88), metal=0.75)
    m.draw(cylinder_mesh(1.55, 4.0, 48, caps=False), xform=X_AXIS, color=(0.6, 0.65, 0.72), alpha=0.12)
    flow_k = seg(u, 1.4, 2.4)
    for i in range(70):                                       # hơi giãn nở: bán kính lớn dần, chậm & mờ dần
        ph = (i / 70 + u * 0.35) % 1.0
        x = -2.4 + 4.8 * ph
        r = 0.25 + 1.0 * ph
        th = i * 2.399 + u * 0.8
        p = (x, r * math.cos(th), r * math.sin(th))
        s3.glow(add, p, 0.25 + 0.35 * ph, G.C_STEAM * 0.55 * flow_k * (1.1 - 0.7 * ph))
    flush(img, m, s3)

    wipe(img, ribbon("STEAM TURBINE", 58), CX, TOP, u, 0.3)
    pop_in(img, note("internal energy → work", 46, w=500, h=140, angle=-3), CX, FORM_Y, u, 4.9, 10.1)
    count(img, 0, 1500, CX, LOW - 40, u, 7.7, dur=2.3, unit="rpm")
    pop_in(img, formula_card("ΔU = A + Q", 64, label="Ch.1 · first law"), CX, FORM_Y, u, 10.3)
    return 0.0, 0.0


# =====================================================================  KHUNG 10 — máy phát
T10_GRAPH = 4.3


def khung10(img, add, u, D):
    cam = cam_path(u, [(0.0, look_at((8.5, 3.0, 8.5), (0, 0, 0), 40, sy=-230)),
                       (6.0, look_at((2.0, 2.0, 11.0), (0, 0, 0), 40, sy=-230)),
                       (D, look_at((-5.5, 3.0, 9.0), (0, 0, 0), 40, sy=-230))])
    m, s3 = scene(cam, 6, 30)
    rot = u * 2.2
    # stato: vỏ trụ + 12 cuộn dây đồng
    m.draw(cylinder_mesh(1.7, 2.2, 48, caps=False), xform=X_AXIS, color=(0.45, 0.50, 0.56), alpha=0.25, metal=0.4)
    for k in range(12):
        a = 2 * math.pi * k / 12
        c = (0, 1.45 * math.cos(a), 1.45 * math.sin(a))
        m.draw(box_mesh((1.9, 0.12, 0.2), 0.03), xform=T(c) @ Rx(a), color=(0.85, 0.50, 0.22), metal=0.7)
    # rôto 4 cực
    m.draw(cylinder_mesh(0.45, 2.2, 32), xform=X_AXIS @ Ry(rot), color=(0.5, 0.52, 0.58), metal=0.6)
    for k in range(4):
        a = rot + math.pi / 2 * k
        col = (0.90, 0.25, 0.25) if k % 2 == 0 else (0.25, 0.45, 0.95)
        m.draw(G.rotor_poles(), xform=T((0, 0.72 * math.cos(a), 0.72 * math.sin(a))) @ Rx(a) @ Rz(math.pi / 2)
               @ S((1, 1, 1)), color=col, metal=0.3)
        # đường sức từ: cung nối cực này sang cực kề bên, quay cùng rôto
        for x in (-0.7, 0.0, 0.7):
            ts = np.linspace(0, 1, 14)
            ang = a + (math.pi / 2) * ts
            rr = 0.95 + 0.38 * np.sin(math.pi * ts)
            arc = np.stack([np.full_like(ts, x), rr * np.cos(ang), rr * np.sin(ang)], 1)
            s3.strip(arc, np.array([0.6, 0.85, 1.3]), px=2.5, a=0.55)
    flush(img, m, s3)
    if u > T10_GRAPH:
        _graphs(img, add, u, rot)

    wipe(img, ribbon("GENERATOR", 60), CX, TOP, u, 0.3)
    pop_in(img, chip("rotor = big electromagnet", 42, angle=-2), CX, FORM_Y, u, 2.9, 8.1)
    pop_in(img, formula_card("e = −ΔΦ/Δt", 64, label="Ch.3 · induction"), CX, FORM_Y, u, 8.3, 10.7)
    pop_in(img, frame_box("4 POLES · 1500 rpm", "→ 50 Hz", 54, 54), CX, FORM_Y, u, 10.9)
    return 0.0, 0.0


def _graphs(img, add, u, rot):
    x0, x1 = 150, 930
    k = seg(u, T10_GRAPH, T10_GRAPH + 0.5)
    for yc, name, col, ph, t0 in ((1180, "Φ", (0.55, 0.8, 1.3), 0.0, T10_GRAPH), (1420, "e", (1.25, 0.95, 0.3), 1.0,
                                                                                   7.7)):
        kk = seg(u, t0, t0 + 0.5)
        if kk <= 0:
            continue
        draw_line(img, (x0, yc), (x1, yc), (0.4, 0.45, 0.55), 2, kk)
        xs = np.linspace(x0, x1, 160)
        p = seg(u, t0, t0 + 2.0)
        n = max(2, int(len(xs) * p))
        ys = yc - 85 * np.sin((xs - x0) / 95 - rot * 2 + (math.pi / 2 if name == "e" else 0))
        polyline(img, list(zip(xs[:n], ys[:n])), col, 5, kk)
        line(img, name, x0 - 40, yc - 70, u, t0, None, style="h2", color=tuple(int(min(255, c * 200)) for c in col))


# =====================================================================  KHUNG 11 — bình ngưng + hiệu suất
T11_SANKEY = 6.9


def khung11(img, add, u, D):
    if u < T11_SANKEY + 0.3:
        cam = cam_path(u, [(0.0, look_at((6.5, 4.5, 9.5), (0, 0.2, 0), 40, sy=40)),
                           (T11_SANKEY, look_at((2.0, 3.0, 10.5), (0, 0.2, 0), 40, sy=40))])
        m, s3 = scene(cam, 6, 30)
        a = 1 - seg(u, T11_SANKEY - 0.2, T11_SANKEY + 0.3)
        m.draw(box_mesh((4.2, 2.6, 2.2), 0.06), color=(0.6, 0.66, 0.72), alpha=0.16 * a + 0.01)
        for i in range(5):
            for j in range(3):
                m.draw(cylinder_mesh(0.12, 4.0, 16), xform=T((0, -0.3 + 0.32 * i, -0.6 + 0.6 * j)) @ X_AXIS,
                       color=(0.25, 0.85, 0.80), metal=0.4, alpha=a, glow=0.15)
        for i in range(70):
            ph = (i / 70 + u * 0.3) % 1.0
            x = (i * 0.618 % 1.0) * 3.6 - 1.8
            z = (i * 0.381 % 1.0) * 1.8 - 0.9
            y = 1.6 - 2.9 * ph
            if y > 0.0:
                s3.glow(add, (x, y, z), 0.45, G.C_STEAM * 0.35 * a)
            else:
                s3.sphere((x, y, z), 0.06, (0.35, 0.6, 1.1), a)
        m.draw(box_mesh((4.0, 0.25, 2.0)), xform=T((0, -1.15, 0)), color=(0.20, 0.42, 0.85), alpha=0.5 * a)
        flush(img, m, s3)
        wipe(img, ribbon("CONDENSER", 60), CX, TOP, u, 0.3, T11_SANKEY - 0.2)
        pop_in(img, chip("steam → water", 44, angle=-3), CX, LOW, u, 4.6, T11_SANKEY - 0.2)
    else:
        _sankey(img, add, u)
        wipe(img, ribbon("EVERY HEAT ENGINE DUMPS HEAT", 46), CX, TOP, u, T11_SANKEY + 0.1)
        pop_in(img, formula_card("H = A / Q₁ ≈ 1/3", 58, label="efficiency"), CX, FORM_Y, u, 9.4)
    return 0.0, 0.0


def _band(img, x0, x1, ya0, yb0, ya1, yb1, col, a, p):
    """Dải năng lượng cong mượt (giống biểu đồ Sankey) vẽ bằng các lát dọc mảnh."""
    n = 80
    for i in range(int(n * p)):
        t = (i + 0.5) / n
        s = 3 * t * t - 2 * t ** 3
        x = x0 + (x1 - x0) * t
        ya = ya0 + (ya1 - ya0) * s
        yb = yb0 + (yb1 - yb0) * s
        img.put(RECT, x, (ya + yb) / 2, (x1 - x0) / n / 2 + 1.2, abs(yb - ya) / 2, col, a, z=0)


def _sankey(img, add, u):
    k = seg(u, T11_SANKEY, T11_SANKEY + 0.5)
    p = in_out_cubic(seg(u, T11_SANKEY + 0.4, 11.4))
    xa, xb, xc = 170, 420, 880
    y0, h = 1180, 300
    img.put(RECT, (xa + xb) / 2, y0, (xb - xa) / 2, h / 2 * k, (1.1, 0.45, 0.2), k, z=10)
    line(img, "100% heat", (xa + xb) / 2, y0 - h / 2 - 50, u, T11_SANKEY + 0.3, None, style="h2", color=(255, 170, 110))
    top, mid, bot = y0 - h / 2, y0 - h / 2 + h / 3, y0 + h / 2
    _band(img, xb, xc, top, mid, top - 170, mid - 170, (1.25, 1.05, 0.35), k, p)
    _band(img, xb, xc, mid + 4, bot, mid + 150, bot + 150, (0.25, 0.85, 0.80), k, p)
    if p > 0.98:
        line(img, "~1/3 electricity", xc, top - 220, u, 11.4, None, style="h2", color=(255, 225, 120), align="right")
        line(img, "~2/3 waste heat", xc, bot + 205, u, 11.6, None, style="h2", color=(130, 230, 220), align="right")
        add_glow(add, xc, top - 85, 300, np.array([1.2, 1.0, 0.3]) * 0.2)


# =====================================================================  KHUNG 12 — toàn cảnh + kết
T12_TOWER, T12_STRIP = 7.0, 11.3
STEPS = ("FISSION", "HEAT", "STEAM", "TURBINE", "ELECTRICITY")


def khung12(img, add, u, D):
    if u < T12_STRIP:
        cam = cam_path(u, [(0.0, OVERVIEW), (T12_TOWER - 0.4, look_at((-11.5, 9.0, 18.5), (0.6, 1.3, 0.0), 36, sy=40)),
                           (T12_TOWER + 1.4, look_at((1.0, 3.0, 9.0), (5.4, 3.2, 0.0), 38, sy=0)),
                           (T12_STRIP, look_at((0.5, 2.5, 9.5), (5.4, 3.6, 0.0), 38, sy=0))])
        m, s3 = scene(cam, 12, 70)
        focus = None
        if 2.4 < u < 3.6:
            focus = "primary"
        elif 3.6 <= u < 5.1:
            focus = "second"
        elif 5.1 <= u < 6.9:
            focus = "cool"
        G.plant(m, s3, add, u, cut=1.0, focus=focus, spin=u * 3.0, dim=0.25, plume=1.4)
        flush(img, m, s3)
        if u < T12_TOWER - 0.2:
            wipe(img, ribbon("THREE SEPARATE LOOPS", 54), CX, TOP, u, 0.3, T12_TOWER - 0.2)
            for i, (t0, txt, fg) in enumerate(((2.6, "Primary", (200, 80, 20)), (3.7, "Secondary", (40, 90, 200)),
                                               (5.2, "Cooling", (20, 140, 130)))):
                slide(img, chip(txt, 44, fg=fg), 230 + 310 * i, LOW, u, t0, T12_TOWER - 0.2, frm=-1)
        else:
            pop_in(img, strike("smoke", 56), 330, TOP + 40, u, 9.9, T12_STRIP - 0.2)
            pop_in(img, frame_box("WATER VAPOR", "just condensed droplets", 60, 44), CX, LOW, u, 9.4,
                   T12_STRIP - 0.2)
    else:
        _strip(img, add, u)
        wipe(img, zigzag("Heat → Motion", "→ Electricity", 64, 56), CX, LOW, u, 14.6)
    return 0.0, 0.0


def _strip(img, add, u):
    ys = [560, 720, 880, 1040, 1200]
    for i, (txt, y) in enumerate(zip(STEPS, ys)):
        t0 = T12_STRIP + 0.15 + 0.85 * i
        last = i == len(STEPS) - 1
        pop_in(img, chip(txt, 52 if last else 46, fg=(150, 110, 0) if last else (176, 22, 30)), CX, y, u, t0)
        if i < len(STEPS) - 1 and u > t0 + 0.3:
            k = seg(u, t0 + 0.3, t0 + 0.6)
            draw_line(img, (CX, y + 45), (CX, y + 45 + 70 * k), (0.85, 0.87, 0.92), 4, 1.0)
    if u > T12_STRIP + 0.15 + 0.85 * 4 + 0.3:
        k = seg(u, 15.0, 15.6)
        add_glow(add, CX, ys[-1], 520 * k, np.array([1.2, 1.0, 0.35]) * 0.3 * k)
