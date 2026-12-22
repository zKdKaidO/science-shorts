from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    e0 = ease(u, 0.0, 1.5)
    px = 280 + 260 * ease(u, 0.3, 2.0)
    py = 1380 - 730 * ease(u, 2.52, 3.5) + 1040 * ease(u, 3.9, 5.0) - 1040 * ease(u, 6.4, 7.4)
    hx = 540
    hy = 1270
    fy = 300 + 1440 * e0
    ears = [(hx - 262, hy - 30), (hx + 262, hy - 30)]
    ev = [3.6, 5.15, 6.05, 8.3, 10.46]
    f = max([0.0] + [max(0.0, 1 - (u - e) / 0.55) if u >= e else max(0.0, 1 - (e - u) / 0.08) for e in ev])
    tie = ease(u, 10.25, 10.75)
    g = ease(u, 12.5, 13.4)
    gap = u > 7.62 and py < 715
    heart = ((0, -200), (-60, -290, -250, -285, -265, -120), (-280, 40, -120, 190, 0, 270), (120, 190, 280, 40, 265, -120), (250, -285, 60, -290, 0, -200))
    outer = ((0, -305), (175, -312, 322, -200, 322, -20), (322, 185, 190, 330, 0, 338), (-190, 330, -322, 185, -322, -20), (-322, -200, -175, -312, 0, -305))
    paper = ((-34, -20), (-12, -36), (8, -28), (30, -34), (38, -6), (28, 14), (36, 32), (6, 38), (-14, 28), (-36, 34), (-30, 6))
    with vector_layer(img) as d:
        d.rect('0c1333/070a1c/03040b', 0, 0, 1080, 1920)
        d.rect('2a3150', 0, 0, 1080, 1920, a=0.14, k=4)
        d.rect('3c424e/262a34', 0, fy, 1080, 1920 - fy)
        d.rect('9aa0ac', 0, fy, 1080, 1920 - fy, a=0.12, k=4)
        for (x, y) in [(60 + i * 120, fy + 40 + j * 48) for i in range(9) for j in range(4) if fy + 40 + j * 48 < 1900]:
            d.oval('1a1e26', x, y, 16, 5, a=0.45)
        d.line('737a88', 3, (0, fy), (1080, fy), a=0.7)
        d.oval('ffb547', px, py, 300, a=0.12 + 0.1 * f, k=3)
        for y in [590 + i * 34 for i in range(34) if not (u > 7.62 and 700 < 590 + i * 34 < 980) and 590 + i * 34 < fy - 20]:
            d.line('c8f0ff', 3, (540, y), (540, y + 16), a=0.35 * ease(u, 0.8, 2.2))
        d.oval('000000', 540, 1765, 330, 30, a=0.45, k=3)
        d.oval('000000', px, fy + 6, 44, 9, a=0.45 * ease(u, 4.4, 5.0) * (1 - ease(u, 6.4, 6.9)), k=3)
        d.shape('d8a862/a67638/5a3a1e', (540, 1430), (760, 1440, 880, 1580, 900, 1760), (540, 1780), (180, 1760), (200, 1580, 320, 1440, 540, 1430))
        d.line('5a3a1e', 4, (250, 1620), (330, 1700), (380, 1770), a=0.5)
        d.line('5a3a1e', 4, (830, 1620), (750, 1700), (700, 1770), a=0.5)
        d.shape('fff8ec/efe2cc', (540, 1480), (680, 1490, 740, 1620, 720, 1770), (360, 1770), (340, 1620, 400, 1490, 540, 1480))
        for (x, y) in [(470, 1560), (600, 1590), (520, 1650), (640, 1680), (440, 1700), (570, 1720)]:
            d.oval('8a6a52', x, y, 5, 7, a=0.7)
        with d.group(hx, hy, r=-0.09 * (1 - e0), sy=0.6 + 0.4 * e0):
            d.shape('dcae66/b98548/6e4a2a', *outer)
            for (i, x) in enumerate(range(-180, 181, 40)):
                d.oval('f2e8d8', x, -252 + x * x / 1300 + 14 * (i % 2), 5, a=0.75)
                d.oval('3a2a1e', x + 3, -249 + x * x / 1300 + 14 * (i % 2), 2.5, a=0.8)
            d.shape('fffaf0/f3e4cc/cfb08e', *heart, k=2)
            d.line('d6bc98', 12, (0, -185), (0, 10), a=0.6)
            for s in (-1, 1):
                for j in range(8):
                    th = -1.3 + j * 0.36
                    d.line('b8956e', 3, (s * (95 + 54 * cos(th)), -40 + 54 * sin(th)), (s * (95 + 140 * cos(th)), -40 + 165 * sin(th)), a=0.35)
                d.oval('2a1a10', s * 262, -30, 9, 22, a=0.8)
                d.oval('7a5a40', s * 95, -40, 44, 48)
                d.oval('2a170c/0a0503', s * 95, -40, 36, 40, k=2)
                d.oval('fff6e0', s * 95 - 10, -54, 7, a=0.85)
            d.shape('efdcc2/b89a80', (0, 20), (18, 45), (0, 115), (-18, 45))
            d.line('8a5a32', 12, *heart)
            d.line('ffe9a8', 2 + 34 * g, *heart, a=0.3 * g)
            d.line('ffe7a8', 9, *heart, a=g)
        for (i, (cx, s)) in enumerate([(165, -1), (915, 1)]):
            cy = 1250
            (ex, ey) = ears[i]
            d.line('6c7480', 7, (cx - s * 56, cy), (ex, ey))
            d.oval('ffd27a', cx, cy, 110, a=0.6 * f, k=3)
            by = cy - 160 * tie
            if tie > 0.05:
                d.line('8a6a48', 8, (cx, cy - 50), (cx, by + 36), a=tie)
                d.rect('f6f1e4/d6ccb8', cx - 56, by - 38, 112, 76, a=tie)
                d.rect('1d2a4a', cx - 30, by - 16, 60, 10, a=tie)
                d.rect('1d2a4a', cx - 30, by + 6, 60, 10, a=tie)
            d.rect('aeb6c0', cx - 12, cy - 80, 24, 20)
            d.oval('eef2f6/9aa3ae/4a5260', cx, cy, 62, k=2)
            d.oval('e6ebf0', cx, cy, 49)
            d.oval('fff0b0/ffd27a', cx, cy, 49, a=f, k=2)
            for k in range(12):
                d.line('4a5260', 3, (cx + 42 * sin(tau * k / 12), cy - 42 * cos(tau * k / 12)), (cx + 48 * sin(tau * k / 12), cy - 48 * cos(tau * k / 12)))
            hand = tau * u / 2.5
            d.line('1d2a4a', 4, (cx, cy), (cx + 38 * sin(hand), cy - 38 * cos(hand)))
            d.oval('1d2a4a', cx, cy, 6)
        for (i, (ex, ey)) in enumerate(ears):
            dd = ey - py if abs(ey - py) > 1 else 1.0
            t1 = max(0.0, min(1.0, (715 - py) / dd)) if gap else 1.0
            t2 = max(0.0, min(1.0, (970 - py) / dd)) if gap else 1.0
            ar = (0.22 + 0.45 * f) * ease(u, 1.2, 2.4)
            if t1 > 0.01:
                d.line('ffb547', 3, (px, py), (px + (ex - px) * t1, py + (ey - py) * t1), a=ar)
            if t2 < 0.99:
                d.line('ffb547', 3, (px + (ex - px) * t2, py + (ey - py) * t2), (ex, ey), a=ar)
            d.oval('ffd27a', ex, ey, 30, a=0.7 * f, k=3)
            for e in ev:
                p = (u - e + 0.5) / 0.5
                if 0 < p < 1 and (not (gap and t1 < p < t2)):
                    d.oval('ffe3a0/ffb547', px + (ex - px) * p, py + (ey - py) * p, 11, k=2)
        for e in ev:
            p = (u - e + 0.5) / 0.6
            if 0 < p < 1:
                d.line('ffc46b', 3, *[(px + (35 + 35 * p) * cos(tau * k / 40), py + (35 + 35 * p) * sin(tau * k / 40)) for k in range(41)], a=0.7 * (1 - p))
        d.oval('ffb547', px, py, 80, a=0.35 + 0.4 * f, k=3)
        with d.group(px, py, r=0.25 * sin(u * 0.8)):
            d.shape('fdf9f0/e2dbcc/a8a090', *paper, k=2)
            d.line('8f8878', 2, (-22, -14), (4, 4), (24, -20))
            d.line('8f8878', 2, (4, 4), (10, 30))
