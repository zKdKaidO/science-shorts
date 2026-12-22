from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    k = ease(u, 9.7, 10.9)
    fx = 540
    fy = 780 + 470 * k
    fs = 1 - 0.45 * k
    g = 1 - 0.55 * ease(u, 0.0, 1.6)
    sa = ease(u, 4.14, 4.5) * (1 - ease(u, 9.4, 9.9))
    sx = 540
    sy = 290 + 850 * ease(u, 4.4, 8.6)
    el = max(-1.0, min(1.0, (fy - 45 * fs - sy) / 400.0))
    ih = (0.5 + 0.42 * el) * sa
    il = (0.5 - 0.42 * el) * sa
    ca = ease(u, 4.2, 4.6) * (1 - ease(u, 9.7, 10.3))
    eh = (fx - 232 * fs, fy - 120 * fs)
    eo = (fx + 232 * fs, fy + 40 * fs)
    sb = ease(u, 11.6, 12.0)
    ga = ease(u, 10.0, 10.8)
    cell = ease(u, 12.85, 13.25)
    rb = ease(u, 14.0, 14.3)
    cb = ease(u, 14.42, 14.7)
    pg = ease(u, 3.7, 4.8)
    heart = ((0, -215), (-150, -300, -330, -250, -310, -60), (-295, 80, -150, 200, 0, 290), (150, 200, 295, 80, 310, -60), (330, -250, 150, -300, 0, -215))
    ring = [(cos(tau * i / 32), sin(tau * i / 32)) for i in range(33)]
    streaks = [(tau * j / 44 + 0.07 * (i % 2), r) for j in range(44) for (i, r) in enumerate((0.3, 0.47, 0.64, 0.81))]
    guides = ((-140, -252, -275, -250, -240, -165), (-306, 40, -305, -60, -252, -82), (300, -120, 302, -25, 252, -2), (120, 236, 255, 190, 244, 92))
    with vector_layer(img) as d:
        d.rect('04060c/0a1022/06080f', 0, 0, 1080, 1920)
        d.rect('3a3f4c/101420', 0, 0, 1080, 1920, a=0.07, k=4)
        d.oval('ffb347', sx, sy, 330, a=0.16 * sa, k=3)
        d.oval('ffb347', 190, 1430, 300, a=0.14 * sb, k=3)
        d.oval('1c2650', 540, 810, 340, 280, a=0.55 * ga, k=3)
        with d.group(fx, fy, s=fs):
            d.oval('060810', 20, 30, 380, 350, a=0.6, k=3)
            d.oval('c8975c/8a5f30/4a3018', 0, 0, 372, 345, k=2)
            d.shape('94614f/603d32/2a1914', *heart, k=2)
            for (ex, ey, rr, lit) in ((-232, -120, -0.3, ih), (232, 40, 0.3, il)):
                d.oval('ffc15a', ex, ey, 95, a=0.7 * lit, k=3)
                with d.group(ex, ey, r=rr):
                    d.shape('c48a72/7a4a3c', (-34, -70), (-70, -20, -60, 50, -20, 72), (-40, 20, -40, -30, -34, -70), k=1)
                    d.oval('b47a64', 0, 0, 32, 60)
                    d.oval('2a1210/050202', 0, 0, 25, 52, k=2)
                    d.line('e3a98c', 3, (-8, -48), (14, -46, 22, 0, 10, 44), a=0.8)
            for (i, sc) in enumerate((1.0, 0.84, 0.68, 0.52, 0.36)):
                with d.group(0, 0, s=sc):
                    d.shape('fdf7ea/ece0c8/d6c2a0', *heart, a=1 - 0.94 * ease(u, 3.2 + 0.2 * i, 3.75 + 0.2 * i), k=2)
            for (ang, r) in streaks:
                d.line('cdb892', 3, (290 * r * cos(ang), 255 * r * sin(ang)), (290 * (r + 0.13) * cos(ang), 255 * (r + 0.13) * sin(ang)), a=0.55 * (1 - ease(u, 3.2 + (1 - r), 3.7 + (1 - r))))
            d.line('e6d2ae', 6, (0, -200), (0, 30), a=0.6)
            for ex in (-95, 95):
                d.oval('2a1a12', ex, -18, 38, 42, a=0.5)
                d.oval('140b08/030202', ex, -20, 30, 34, k=2)
                d.oval('fff2d8', ex + 9, -32, 7, a=0.85)
            d.shape('f0dcb8/b89a76', (0, 20), (-15, 70), (0, 132), (15, 70))
            d.line('ffd98f', 44, *heart, a=0.35 * g)
            d.line('e8bf78', 14, *heart, a=0.6 + 0.4 * g)
            for p in guides:
                if pg > 0.03:
                    d.line('ffc76a', 5, *[((1 - s) * (1 - s) * p[0] + 2 * (1 - s) * s * p[2] + s * s * p[4], (1 - s) * (1 - s) * p[1] + 2 * (1 - s) * s * p[3] + s * s * p[5]) for s in [pg * i / 16 for i in range(17)]], a=0.85)
        for (ex, ey, lit) in ((eh[0], eh[1], ih), (eo[0], eo[1], il)):
            if sa > 0.01:
                d.line('ffc15a', 2 + 8 * lit, (sx, sy), (ex, ey), a=0.15 + 0.6 * lit)
        for ph in (0, 0.33, 0.66):
            c = cycle(u, 0.9, ph)
            if sa > 0.01:
                d.line('ffcf73', 3, *[(sx + (18 + 60 * c) * x, sy + (18 + 60 * c) * y) for (x, y) in ring], a=0.8 * sa * (1 - c))
            if sb > 0.01:
                d.line('ffcf73', 3, *[(190 + (18 + 70 * c) * x, 1430 + (18 + 70 * c) * y) for (x, y) in ring], a=0.8 * sb * (1 - c))
        for (px, py, pa) in ((sx, sy, sa), (190, 1430, sb)):
            if pa > 0.01:
                d.shape('fff2cf/e7b15a', *[(px + (24 if i % 2 == 0 else 14) * cos(tau * i / 9 + 0.4), py + (24 if i % 2 == 0 else 14) * sin(tau * i / 9 + 0.4)) for i in range(9)], a=pa)
                d.line('a8742c', 2, (px - 12, py - 6), (px + 4, py + 3), (px + 12, py - 8), a=pa)
        for (cx, lit, ear) in ((95, ih, eh), (985, il, eo)):
            if ca > 0.01:
                d.line('ffd27a', 2, (cx, 600), ear, a=0.25 * ca)
                d.rect('1b2442/0d1326', cx - 36, 600, 72, 510, a=0.9 * ca)
                for n in range(1, 5):
                    d.rect('3a4670', cx - 36, 1102 - 120 * n, 10, 2, a=ca)
                if lit > 0.005:
                    d.rect('ffe7a0/f2a53c/a85818', cx - 26, 1102 - 480 * lit, 52, 480 * lit, a=ca)
                d.oval('1b2238/0b0f1c', cx, 1162, 36, a=ca, k=2)
                d.line('d9cfb8', 3, *[(cx + 36 * x, 1162 + 36 * y) for (x, y) in ring], a=ca)
                d.rect('d9cfb8', cx - 6, 1118, 12, 9, a=ca)
                d.line('ffc15a', 4, (cx, 1162), (cx + 28 * cos(-pi / 2 + tau * lit), 1162 + 28 * sin(-pi / 2 + tau * lit)), a=ca)
        if ga > 0.01:
            d.rect('0b1124/141b36', 318, 588, 444, 444, a=0.85 * ga)
            d.rect('ffb347', 322, 882, 436, 66, a=0.28 * rb)
            d.rect('ffb347', 402, 592, 66, 436, a=0.28 * cb)
            for i in range(6):
                for j in range(6):
                    na = ga * ease(u, 10.6 + 0.025 * (i * 6 + j), 11.0 + 0.025 * (i * 6 + j))
                    d.line('34427a', 2, (337 + 70 * j, 657 + 70 * i), (357 + 70 * j, 641 + 70 * i), a=na)
                    d.oval('4a5c96/1c2446', 365 + 70 * j, 635 + 70 * i, 20, a=na, k=2)
            d.oval('fff0b8/ffb347/6a300a', 435, 915, 62, a=0.9 * cell * (0.85 + 0.15 * sin(tau * 1.6 * u)), k=2)
            d.oval('fff6d6', 435, 915, 18, a=cell)
        if sb > 0.01:
            for ((ex, ey), w, dl) in ((eh, 7, 0.0), (eo, 3, 0.82)):
                d.line('ffc15a', w, (190, 1430), (ex, ey), a=0.6 * sb)
                c = cycle(u, 1.0, dl)
                d.oval('fff0c0', 190 + (ex - 190) * c, 1430 + (ey - 1430) * c, 7, a=sb)
                if cell > 0.01:
                    d.line('ffd98f', w * 0.6, (ex, ey), (435, 950), a=0.45 * cell)
                    d.oval('fff0c0', ex + (435 - ex) * c, ey + (950 - ey) * c, 6, a=cell)
    if ca > 0.5:
        blit(img, text('tai cao', BV_XBOLD, 30, (242, 230, 207)), 95, 572)
        blit(img, text('tai thấp', BV_XBOLD, 30, (242, 230, 207)), 985, 572)
    if ga > 0.6 and u > 11.9:
        blit(img, text('độ trễ', BV_XBOLD, 32, (200, 212, 255)), 262, 915)
        blit(img, text('độ mạnh', BV_XBOLD, 32, (200, 212, 255)), 540, 568)
