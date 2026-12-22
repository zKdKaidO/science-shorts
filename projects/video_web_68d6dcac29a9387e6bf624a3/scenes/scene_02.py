from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    (cx, cy, R) = (540, 900, 300)
    zm = 1 + 0.06 * ease(u, 2.5, 9.0)
    sh = ease(u, 8.8, 9.5) * (1 - ease(u, 13.3, 14.4))
    ox = sh * (8 * sin(u * 23.0) + 4 * sin(u * 37.0 + 0.6))
    oy = sh * (6 * sin(u * 29.0 + 1.1) + 3 * sin(u * 43.0))
    r = ease(u, 13.5, 15.5)
    (tx, ty) = (-30 * r, 90 * r)
    blow = 0.45 + 0.55 * ease(u, 8.6, 9.8)
    c = ease(u, 15.1, 15.9)
    dark = ease(u, 15.3, 16.28)
    haze = 1 - ease(u, 1.5, 6.5)
    lamp = (0.55 + 0.45 * ease(u, 0.0, 2.0)) * (1 - 0.75 * dark)
    T = u + 1.3 * max(0.0, u - 9.2)
    puffs = [(cycle(T, 2.6, i / 30.0), i) for i in range(30)]
    far = [(cycle(u, 4.0, i / 10.0), i) for i in range(10)]
    (sx0, sy0) = (60.0, 1520.0)
    (wx, wy) = (250 + 270 * r, 1300 - 500 * r)
    (dx, dy) = (wx - sx0, wy - sy0)
    dd = max(sqrt(dx * dx + dy * dy), 1.0)
    h = sqrt(max(440.0 * 440.0 - dd * dd / 4, 0.0))
    (ex, ey) = (sx0 + dx / 2 - dy / dd * h, sy0 + dy / 2 + dx / dd * h)
    fl = max(sqrt((wx - ex) ** 2 + (wy - ey) ** 2), 1.0)
    (ux, uy) = ((wx - ex) / fl, (wy - ey) / fl)
    (px, py) = (wx + ux * 190, wy + uy * 190)
    (nx, ny) = (-uy, ux)
    eddy = [(cycle(u, 1.1, j / 7.0), j) for j in range(7)]
    top = [(0, cy), (0, 0), (1080, 0), (1080, cy)] + [(cx + R * cos(-pi * j / 48), cy + R * sin(-pi * j / 48)) for j in range(49)]
    bot = [(0, cy), (0, 1920), (1080, 1920), (1080, cy)] + [(cx + R * cos(pi * j / 48), cy + R * sin(pi * j / 48)) for j in range(49)]
    chim = [(470, 1260), (478, 1180), (468, 1110), (490, 1030), (486, 960), (505, 880), (500, 810), (516, 750), (505, 712), (520, 700), (590, 698), (606, 708), (596, 742), (608, 800), (603, 870), (622, 950), (618, 1030), (640, 1110), (636, 1180), (660, 1260)]
    with vector_layer(img) as d:
        d.rect('0b2329/06151a/020709', 0, 0, 1080, 1920, k=0)
        with d.group(cx + tx + ox, cy + ty + oy, s=zm, anchor=(cx, cy)):
            d.oval('1a3a3c', 560, 1000, 420, 330, a=0.35 * lamp, k=3)
            [d.oval('0d0d0d/1c1a17', 770 + 90 * p * p + 10 * sin(tau * (p + i * 0.3)), 850 - 260 * p, 10 + 50 * p, a=0.35 * blow * (1 - p) * min(1.0, p * 6), k=2) for (p, i) in far]
            d.shape('3a362e/1f1c18/111010', (720, 1240), (732, 1120), (744, 1000), (752, 880), (746, 860), (790, 858), (786, 880), (800, 1000), (812, 1120), (830, 1240), a=0.85, k=1)
            d.shape('4a3f31/2a231c/120f0c', (120, 1300), (200, 1210), (330, 1190), (450, 1220), (560, 1190), (700, 1215), (820, 1185), (960, 1230), (1000, 1420), (100, 1420), k=0)
            [d.oval('5a4b38/2a2219', 180 + 95 * j + 18 * sin(j * 2.3), 1250 + 22 * sin(j * 1.7), 46 + 10 * (j % 3), 24, a=0.8, k=2) for j in range(9)]
            d.shape('ffd98f', (60, 1420), (430, 600), (800, 760), a=0.08 * lamp)
            d.shape('d09a5c/74482a/22150e', *chim, k=1)
            [d.oval('b07a42/4d2f1b', 556 + 34 * sin(j * 2.1) * (1 - j / 12.0), 1210 - 58 * j, 22 - j, 13, a=0.55, k=2) for j in range(9)]
            [d.line('2c1a10', 3, (482 + j * 4.5, 1180 - 70 * j), (560, 1170 - 70 * j - 8, 640 - j * 6.5, 1180 - 70 * j), a=0.45) for j in range(7)]
            d.line('e6dfcb', 5, (486, 1200), (474, 1050, 500, 880), (514, 740), a=0.35)
            d.oval('ffcf7a', 520, 980, 170, 260, a=0.25 * lamp, k=3)
            d.shape('e0ad6a/8a5530', (502, 716), (512, 700), (598, 696), (612, 712), k=0)
            d.oval('ff8b3d', 556, 702, 58, 22, a=0.3 * blow * (0.8 + 0.2 * sin(u * 17.0)), k=3)
            d.line('060606', 26 + 18 * blow, (556, 700), (548 + 8 * sin(u * 7.0), 620, 575, 540), a=0.92)
            [d.oval('7a5534', 548 + 300 * p * p + 26 * (0.3 + p) * sin(tau * (1.7 * p + i * 0.37)), 706 - 430 * p, (14 + 120 * p) * (0.7 + 0.4 * blow), a=0.16 * lamp * blow * (1 - p), k=3) for (p, i) in puffs]
            [d.oval('050505/0e0c0b/2b2119', 556 + 300 * p * p + 26 * (0.3 + p) * sin(tau * (1.7 * p + i * 0.37)), 700 - 430 * p, (14 + 120 * p) * (0.7 + 0.4 * blow), a=0.85 * blow * min(1.0, p * 10) * (1 - p), k=2) for (p, i) in puffs]
        with d.group(tx, ty):
            d.line('0b0d0f', 66, (sx0, sy0), (ex, ey), (wx, wy))
            d.line('7f878e', 48, (sx0, sy0), (ex, ey), (wx, wy))
            d.line('e3c58f', 9, (sx0 - 10, sy0 - 10), (ex - 12, ey - 10), (wx - 12, wy - 8), a=0.55 * lamp)
            d.oval('1a1d20/5d646a', ex, ey, 34, k=2)
            d.oval('1a1d20/5d646a', wx, wy, 26, k=2)
            d.line('3c4146', 12, (wx + nx * 20, wy + ny * 20), (wx + ux * 60 + nx * 14, wy + uy * 60 + ny * 14))
            d.line('3c4146', 12, (wx - nx * 20, wy - ny * 20), (wx + ux * 60 - nx * 14, wy + uy * 60 - ny * 14))
            d.line('2a2a2a', 20, (wx, wy), (px, py))
            d.line('f1ead8', 12, (wx + ux * 10, wy + uy * 10), (px, py))
            d.line('ffffff', 3, (wx + ux * 14 - nx * 3, wy + uy * 14 - ny * 3), (px - ux * 8 - nx * 3, py - uy * 8 - ny * 3), a=0.5 * lamp)
            d.oval('1e1e1e', px, py, 9)
            d.oval('ff7a2a', px, py, 46, a=0.45 * c, k=3)
            [d.oval('040404/0d0b0a/2a2018', px + (30 + 70 * q) * cos(tau * (q * 0.7 + j / 7.0)) + 120 * q, py - 90 * q + 30 * sin(tau * (q + j * 0.3)), 20 + 60 * q, a=0.9 * c * (1 - q) * min(1.0, q * 8), k=2) for (q, j) in eddy]
            d.oval('050505', px + 20, py - 30, 40 + 120 * c, a=0.6 * c, k=3)
        d.oval('2f4a4a/1d3233', cx, cy, R + 20, a=0.5 * haze, k=2)
        [d.oval('d8e6e0', 250 + i * 137 % 580, 590 + (i * 71 + u * (12 + i % 4 * 5)) % 620, 1.4 + i % 3 * 0.9, a=0.4 * lamp * (1 - 0.6 * dark)) for i in range(48)]
        d.oval('020303', cx, cy, R + 4, a=min(1.0, 0.18 * sh + 0.78 * dark))
        d.oval('7fb0b8', cx - 90, cy - 110, 160, 120, a=0.05, k=3)
        d.line('cfe6ea', 4, *[(cx + (R - 28) * cos(-pi * (0.55 + 0.25 * j / 20.0)), cy + (R - 28) * sin(-pi * (0.55 + 0.25 * j / 20.0))) for j in range(21)], a=0.18)
        d.shape('222a31/141a1f/0b0f12', *top, k=0)
        d.shape('0b0f12/131a1f/1b2227', *bot, k=0)
        d.line('050708', 110, *[(cx + (R + 55) * cos(tau * j / 72), cy + (R + 55) * sin(tau * j / 72)) for j in range(73)], a=0.45)
        d.line('3d444b', 52, *[(cx + (R + 24) * cos(tau * j / 72), cy + (R + 24) * sin(tau * j / 72)) for j in range(73)])
        d.line('8a9299', 6, *[(cx + (R + 48) * cos(tau * j / 72), cy + (R + 48) * sin(tau * j / 72)) for j in range(73)], a=0.5)
        d.line('c9a56c', 5, *[(cx + (R + 3) * cos(pi * (0.45 + 0.45 * j / 24.0)), cy + (R + 3) * sin(pi * (0.45 + 0.45 * j / 24.0))) for j in range(25)], a=0.35 * lamp)
        [d.oval('15181b/4e555c', cx + (R + 24) * cos(tau * j / 16 + 0.2), cy + (R + 24) * sin(tau * j / 16 + 0.2), 8, k=2) for j in range(16)]
        d.line('1e252b', 34, (-10, 170), (540, 120, 1090, 190))
        d.line('5a636b', 4, (-10, 158), (540, 108, 1090, 178), a=0.5)
        d.oval('f2d6a2', cx, cy + R + 80, 360, 60, a=0.05, k=3)
        d.rect('161c21/0d1114', 120, 1540, 840, 300, k=0)
        d.rect('2a1d0c', 170, 1590, 260, 120)
        d.rect('3a2a12', 470, 1590, 26, 120)
        d.rect('f2b54a', 470, 1700, 26, 10, a=0.8 * (1 - 0.5 * dark))
    blit(img, text('Diễn họa', BV_XBOLD, 30, (205, 192, 168)), 180, 252)
