from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    rd = u - 0.75
    dec = max(0.0, 1.0 - rd / 2.4) if rd > 0 else 1.0
    dec2 = dec * dec
    if u < 0.35:
        yb = 636 + 44 * ease(u, 0.0, 0.35)
    elif u < 0.75:
        yb = 680 + 310 * ((u - 0.35) / 0.4) ** 2
    else:
        yb = 990 + 38 * sin(tau * (u - 0.75) / 1.1) * dec2
    amp = 14 * dec2 if rd > 0 else 0.0
    xs = [150 + 10 * i for i in range(79)]
    sp = [(x, 1050 + amp * sin(0.045 * (abs(x - 540) - 140) - 10 * rd) * max(0.0, min(1.0, (420 * rd - (abs(x - 540) - 140)) / 90.0)) * (1.0 if abs(x - 540) > 140 else 0.3)) for x in xs]
    water = [(150, 1722)] + sp + [(930, 1722)]
    e = ease(u, 0.35, 1.06)
    hx = 540 + 1020 * e
    hy = yb if u < 0.35 else 680 - 60 * e
    cy = 1940 - 890 * ease(u, 6.5, 7.22)
    lit = ease(u, 5.0, 6.2)
    with vector_layer(img) as d:
        d.rect('070a10/0b1621/04060a', 0, 0, 1080, 1920)
        d.oval('36607a', 40, 1250, 560, 700, a=0.45, k=3)
        d.rect('2b2620/15120e', 0, 1730, 1080, 190)
        d.oval('000000', 540, 1736, 470, 26, a=0.6, k=3)
        d.rect('0d1a24/091219', 142, 960, 796, 770, a=0.9)
        d.shape('2f7fa0/185a78/0a2a3e', *water)
        d.rect('0a2233', 412, 1560, 280, 40, a=0.25, k=3)
        d.rect('f6f8f4/e2e8e7/b4c0c3', 400, yb, 280, 600, k=1)
        d.rect('ffffff', 404, yb + 4, 26, 592, a=0.28)
        d.line('8b979b', 3, (678, yb), (678, yb + 600), a=0.6)
        d.line('ffffff', 2, (400, yb + 1), (680, yb + 1), a=0.7)
        for j in range(23):
            by = 1520 - (79 * j + 69 * u) % 427
            bx = 366 + 353 * (j % 2) + 13 * sin(1.9 * u + j) + 11 * sin(j * 15)
            d.oval('BAE8F8', bx, by, 2 + j % 6, a=0.5 * ease(u, 0.6, 1.05) * (1 - ease(u, 2.8, 4.9)))
        d.shape('6fc3de/2b7fa1/123f5a', *water, a=0.42)
        d.line('dff6ff', 3, *sp, a=0.85)
        for i in range(7):
            s = rd
            q = s / 0.55
            d.oval('e8f8ff', 540 + (i - 3) * 55 + (i - 3) * 40 * q, 1040 - 260 * q + 380 * q * q, 7 - abs(i - 3), a=0.8 * max(0.0, 1.0 - q) if s > 0 else 0.0)
        d.line('cfe9f5', 4, (140, 960), (140, 1730), a=0.55)
        d.line('cfe9f5', 4, (940, 960), (940, 1730), a=0.55)
        d.line('e6f6fc', 5, (138, 960), (942, 960), a=0.35)
        d.line('ffffff', 12, (176, 990), (176, 1690), a=0.12)
        d.line('ffffff', 5, (906, 1000), (906, 1500), a=0.1)
        d.line('BFE6F2', 2, (52, 1050), (138, 1050), a=0.65 * lit)
        d.line('BFE6F2', 2, (942, 1050), (1028, 1050), a=0.65 * lit)
        d.line('e3b18f', 82, (hx + 70, hy - 70), (hx + 640, hy - 170))
        d.oval('edc09f/c98d6c', hx, hy - 58, 96, 56)
        d.line('e0ac8a', 26, (hx - 70, hy - 50), (hx - 136, hy + 28))
        d.line('e0ac8a', 24, (hx + 60, hy - 52), (hx + 140, hy + 34))
        d.line('d39a78', 22, (hx + 20, hy - 40), (hx + 150, hy + 6))
        d.rect('000000', 300, cy + 8, 480, 900, a=0.35, k=3)
        d.rect('8d9094/707377/55585c', 300, cy, 480, 900)
        d.rect('9a9da0', 300, cy, 480, 900, a=0.22, k=4)
        d.line('cdd0d3', 3, (300, cy + 1), (780, cy + 1), a=0.9)
        d.line('3e4144', 3, (300, cy + 6), (780, cy + 6), a=0.5)
