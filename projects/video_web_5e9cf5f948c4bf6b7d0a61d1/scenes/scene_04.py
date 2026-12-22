from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    x0 = 130.0
    x1 = 903.0
    yr = 1000.0
    f = min(max((u - 1.0) / 16.9, 0.0), 1.0)
    sim = f * 101.0
    xs = x0 + (x1 - x0) * f
    n = int(floor(sim + 1e-06))
    dg = '0123456789'
    ns = (dg[n // 100 % 10] if n >= 100 else '') + (dg[n // 10 % 10] if n >= 10 else '') + dg[n % 10] + ' s'
    g = ease(u, 0.0, 1.6)
    cr = 150.0 - 80.0 * g
    cx = 300.0 - 100.0 * g
    cy = 790.0 + 70.0 * g
    arr = min(max((u - 17.9) / 1.2, 0.0), 1.0)
    with vector_layer(img) as d:
        d.rect('0e1b38/0a1228/04070f', 0, 0, 1080, 1920)
        for i in range(110):
            d.oval('dfe8ff', (i * 397 + 53) % 1080, (i * 683 + 211) % 1920, 1.2 + i % 3 * 0.6, a=0.25 + 0.3 * (0.5 + 0.5 * sin(u * 1.3 + i)))
        d.oval('1d4fa8', 965, yr, 130, a=0.22, k=3)
        d.line('26365c', 4, (x0, yr), (x1, yr))
        for i in range(102):
            xi = x0 + (x1 - x0) * i / 101.0
            h = 16.0 if i % 10 == 0 else 8.0
            on = i <= sim
            d.line('cdb8ff' if on else '3a4a72', 2.5 if i % 10 == 0 else 1.6, (xi, yr - h), (xi, yr + h), a=0.95 if on else 0.7)
        if xs > x0 + 2.0:
            d.line('9a6cff', 10, (x0, yr), (xs, yr), a=0.25)
            d.line('e4d6ff', 2.5, (x0, yr), (xs, yr), a=0.9)
        d.oval('8fd0ff/2f78d8/0b2763', 965, yr, 62, k=2)
        d.shape('4f9a5a/2f6b3d', (940, 970), (958, 958, 975, 972), (982, 990, 966, 1004), (950, 1012, 938, 995), (932, 985, 940, 970))
        d.shape('5aa565/2f6b3d', (972, 1018), (990, 1010, 1002, 1024), (996, 1040, 980, 1044), (966, 1034, 972, 1018))
        d.line('ffffff', 3, (925, 990), (950, 980, 975, 986), a=0.55)
        d.oval('02060f', 995, yr + 6, 66, 72, a=0.6, k=3)
        if arr > 0.0:
            d.oval('e2d2ff', 965, yr, 62 + 70 * arr, a=0.55 * (1.0 - arr), k=3)
        d.oval('b48cff', xs, yr, 34, a=0.5, k=3)
        d.oval('ffffff/e2d2ff/9a6cff', xs, yr, 11, k=2)
        with d.group(70, yr, s=1.0):
            d.line('8a8f9a', 3, (0, -22), (0, -162))
            d.line('8a8f9a', 3, (0, 22), (0, 162))
            for j in range(4):
                d.rect('3550b0/1c2a6e/111a45', -26, -72 - j * 30, 52, 27, k=1)
                d.rect('3550b0/1c2a6e/111a45', -26, 45 + j * 30, 52, 27, k=1)
            d.rect('f2d27a/c3952f/6b4a12', -22, -22, 44, 44, k=1)
            d.line('fff1c0', 2, (-22, -21), (22, -21), a=0.8)
            d.line('c9ced8', 2, (22, 0), (36, 0))
            d.oval('e8edf5/9aa3b3', 38, 0, 8, 19, k=1)
        d.oval('7fc4ff', cx, cy, cr + 5, a=0.9)
        d.oval('24508a/13294f/0a1734', cx, cy, cr, k=2)
        for i in range(12):
            ag = tau * i / 12.0
            d.line('9fd4ff', 3 if i % 3 == 0 else 2, (cx + cos(ag) * cr * 0.8, cy + sin(ag) * cr * 0.8), (cx + cos(ag) * cr * 0.93, cy + sin(ag) * cr * 0.93))
        ah = tau * sim / 60.0 - pi / 2.0
        d.line('ffffff', 4, (cx, cy), (cx + cos(ah) * cr * 0.76, cy + sin(ah) * cr * 0.76))
        d.oval('ffffff', cx, cy, 5)
        d.oval('ffc061', 856, 760, 46, a=0.55)
        d.oval('4a2d0c/2a1806', 856, 760, 42, k=2)
        d.line('ffd58a', 3, (856, 760), (887, 760), a=0.8)
        d.line('ffd58a', 2, (856, 760), (856, 728), a=0.5)
        if u >= 6.28:
            d.rect('13234a', 84, 600, 676, 170, a=0.45)
        if u >= 9.38:
            d.rect('1a3a6a/112748', 378, 1105, 230, 100, a=0.85)
            d.line('8fd0ff', 2, (378, 1105), (750, 1105))
        if u >= 11.58:
            d.rect('2e2160/1a1340', 628, 1105, 230, 100, a=0.85)
            d.line('cdb8ff', 2 + 3 * arr, (628, 1105), (1000, 1105))
            if arr > 0.0:
                d.oval('cdb8ff', 743, 1155, 140, 70, a=0.3 * (1.0 - arr), k=3)
    blit(img, text(ns, BV_XBOLD, int(22 + cr * 0.16), (232, 241, 255)), int(cx), int(cy + cr * 0.45))
    blit(img, text('15 s', BV_XBOLD, 35, (255, 200, 120)), 856, 828)
    if u >= 3.94:
        blit(img, text('1 vạch ≈ 300 000 km', BV_XBOLD, 35, (205, 184, 255)), 330, 1062)
    if u >= 7.08:
        blit(img, text('≈ 30 triệu km', BV_XBOLD, 35, (232, 241, 255)), 780, 1062)
    if u >= 9.38:
        draw_formula(img, 't=\\frac{3\\times10^{7}\\,\\mathrm{km}}{3\\times10^{5}\\,\\mathrm{km/s}}\\approx 100\\,\\mathrm{s}', 422, 685, size=64, font='stix', color='#e8f1ff', box=(94, 608, 750, 762))
    elif u >= 7.22:
        draw_formula(img, 't=\\frac{3\\times10^{7}\\,\\mathrm{km}}{3\\times10^{5}\\,\\mathrm{km/s}}', 422, 685, size=64, font='stix', color='#e8f1ff', box=(94, 608, 750, 762))
    elif u >= 6.28:
        draw_formula(img, 'd=3\\times10^{7}\\,\\mathrm{km}', 422, 685, size=64, font='stix', color='#e8f1ff', box=(94, 608, 750, 762))
    if u >= 9.38:
        blit(img, text('≈ 100 s', BV_XBOLD, 46, (143, 208, 255)), 493, 1142)
        blit(img, text('tính nhẩm', BV_XBOLD, 34, (200, 222, 245)), 493, 1184)
    if u >= 11.58:
        blit(img, text('101 s', BV_XBOLD, 46, (220, 205, 255)), 743, 1142)
        blit(img, text('đo thật', BV_XBOLD, 34, (215, 205, 245)), 743, 1184)
