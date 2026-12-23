from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    q = ease(u, 8.12, 9.42)
    ph = u * 5.2
    with vector_layer(img) as d:
        d.rect('2596bd/0d5a8c/062a4e', 0, 0, 1080, 1920)
        for i in range(7):
            x = 80 + i * 165 + 40 * sin(u * 0.35 + i * 1.7)
            for j in range(9):
                f = 0.22 + 0.09 * j
                d.shape('bfefff', (x, -20), (x + 46 + i % 3 * 22, -20), (x + 46 + i % 3 * 22 + (-296 + i % 2 * 90 - i % 3 * 22) * f, -20 + 1700 * f), (x - 400 * f, -20 + 1700 * f), a=(0.05 + 0.02 * sin(u * 0.6 + i * 2.1)) * 0.34 * (1.02 - f))
        for i in range(34):
            d.oval('d7f6ff', (i * 197.3 + 14 * sin(u * 0.5 + i)) % 1080, (i * 331.7 - u * (9 + i % 5 * 4)) % 1920, 2.2 + i % 3, a=0.16 + 0.05 * (i % 4))
        mat = [(i * 54, 170 + 16 * sin(i * 0.8 + u * 1.5) + 9 * sin(i * 0.37 - u)) for i in range(21)]
        d.shape('d9f7ff/7fd0ea', (0, -10), *mat, (1080, -10), a=0.75)
        d.line('ffffff', 7, *mat, a=0.8)
        d.oval('ffffff', 250, 60, 420, 260, a=0.5, k=3)
        X = 540 - 150 * (1 - ease(u, 0, 3.2)) * (1 - q)
        Y = 690 + 16 * sin(u * 1.7)
        for i in range(12):
            t = (u * 0.55 + i / 12) % 1
            d.oval('e8fbff', X - 230 - 190 * t + 14 * sin(i * 5), Y + 60 - 300 * t + i % 4 * 22, 4 + 9 * t, a=(1 - q) * 0.55 * (1 - t))
        if q < 0.55:
            rr = -0.22 - 1.35 * q
            with d.group(X, Y, r=rr, s=1.62 * (1 - 0.12 * q)):
                ax = -0.4 * (1 - q) * cos(rr) + (0.34 + 0.66 * q) * sin(rr)
                ay = (0.34 + 0.66 * q) * cos(rr) - -0.4 * (1 - q) * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0.8) * sin(ph - 0.25 - 0.95 * 0.8))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                    cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1 - ease(q, 0.38, 0.55))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1 - ease(q, 0.38, 0.55))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1 - ease(q, 0.38, 0.55))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1 - ease(q, 0.38, 0.55))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1 - ease(q, 0.38, 0.55))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1 - ease(q, 0.38, 0.55))
                with d.group(-150, 0, r=0.16 * sin(ph - 1), s=1):
                    d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=1 - ease(q, 0.38, 0.55))
                    d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=1 - ease(q, 0.38, 0.55))
                    d.line('26323c', 3, (0, 0), (-98, -16), a=1 - ease(q, 0.38, 0.55))
                d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=1 - ease(q, 0.38, 0.55))
                d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=1 - ease(q, 0.38, 0.55))
                d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=1 - ease(q, 0.38, 0.55))
                d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * 1 - ease(q, 0.38, 0.55))
                d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * 1 - ease(q, 0.38, 0.55))
                d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * 1 - ease(q, 0.38, 0.55))
                d.oval('0c131a', 138, -9, 9, a=1 - ease(q, 0.38, 0.55))
                d.oval('4fd0ff', 136, -11, 4.5, a=1 - ease(q, 0.38, 0.55))
                for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                    d.oval('0f171e', x, y, 3, a=0.6 * 1 - ease(q, 0.38, 0.55))
                ax = -0.4 * (1 - q) * cos(rr) + (0.34 + 0.66 * q) * sin(rr)
                ay = (0.34 + 0.66 * q) * cos(rr) - -0.4 * (1 - q) * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0.8) * sin(ph - 0.25 - 0.95 * 0.8))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                    cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1 - ease(q, 0.38, 0.55))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1 - ease(q, 0.38, 0.55))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1 - ease(q, 0.38, 0.55))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1 - ease(q, 0.38, 0.55))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1 - ease(q, 0.38, 0.55))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1 - ease(q, 0.38, 0.55))
                (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * 1 - ease(q, 0.38, 0.55), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=1 - ease(q, 0.38, 0.55))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=1 - ease(q, 0.38, 0.55))
                d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * 1 - ease(q, 0.38, 0.55))
                d.oval('141d25', -6, -14, 31, 19, a=1 - ease(q, 0.38, 0.55))
                d.oval('8a9ca8/465865', -6, -16, 27, 15, a=1 - ease(q, 0.38, 0.55))
                d.oval('1b2730', -6, -15, 8, a=1 - ease(q, 0.38, 0.55))
        if q > 0.36:
            with d.group(540, Y, r=-0.1 * (1 - q) + 0.03 * sin(u), s=1.52):
                hh = 285 * (0.86 + 0.14 * ease(q, 0.4, 1)) * -1 * (0.8 + 0.2 * cos(ph * 0.7))
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=ease(q, 0.36, 0.54))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=ease(q, 0.36, 0.54))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * ease(q, 0.36, 0.54))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * ease(q, 0.36, 0.54))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=ease(q, 0.36, 0.54))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * ease(q, 0.36, 0.54))
                hh = 285 * (0.86 + 0.14 * ease(q, 0.4, 1)) * 1 * (0.8 + 0.2 * cos(ph * 0.7))
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=ease(q, 0.36, 0.54))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=ease(q, 0.36, 0.54))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * ease(q, 0.36, 0.54))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * ease(q, 0.36, 0.54))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=ease(q, 0.36, 0.54))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * ease(q, 0.36, 0.54))
                (xd, yd) = (W[10][0], W[10][1] + 8)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * ease(q, 0.36, 0.54), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=ease(q, 0.36, 0.54))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=ease(q, 0.36, 0.54))
                d.shape('8296a3/4c606d', (-8, 150), (-62, 236), (-40, 250), (0, 214), (40, 250), (62, 236), (8, 150), a=ease(q, 0.36, 0.54))
                d.shape('141d25', (0, -186), (-30, -168, -46, -110), (-52, 20, -36, 110), (-20, 164, 0, 176), (20, 164, 36, 110), (52, 20, 46, -110), (30, -168, 0, -186), a=ease(q, 0.36, 0.54))
                d.shape('8fa3b0/dfe9ed/8499a6', (0, -181), (-27, -164, -42, -108), (-47, 20, -32, 108), (-17, 158, 0, 170), (17, 158, 32, 108), (47, 20, 42, -108), (27, -164, 0, -181), a=ease(q, 0.36, 0.54), k=1)
                d.line('5d7280', 2.6, (-41, -96), (0, -88, 41, -96), a=0.8 * ease(q, 0.36, 0.54))
                d.line('5d7280', 2.6, (-41, 84), (0, 92, 40, 84), a=0.8 * ease(q, 0.36, 0.54))
                d.line('5d7280', 2, (0, -88), (0, 86), a=0.45 * ease(q, 0.36, 0.54))
                for (x, y) in [(-28, -78), (28, -78), (-26, 68), (26, 68)]:
                    d.oval('4a5d6a', x, y, 3.4, a=0.9 * ease(q, 0.36, 0.54))
        k = ease(u, 5.6, 6.1) * (1 - ease(u, 7.919999999999999, 8.42))
        if k > 0:
            x = X + 250 * cos((u - 5.6) * 1.5 + 2.6)
            y = Y + 25 + 120 * sin((u - 5.6) * 2.1)
            d.oval('eafcff', x, y, 104, a=0.16 * k)
            d.line('10202c', 17, *[(x + 104 * cos(i * tau / 40), y + 104 * sin(i * tau / 40)) for i in range(41)], a=k)
            d.line('f2d58a', 9, *[(x + 104 * cos(i * tau / 40), y + 104 * sin(i * tau / 40)) for i in range(41)], a=k)
            d.line('10202c', 26, (x + 76, y + 76), (x + 158, y + 158), a=k)
            d.line('b77a35', 17, (x + 78, y + 78), (x + 156, y + 156), a=k)
        s = ease(u, 9.73, 11.38)
        if 0 < s < 1:
            y = Y - 300 + 640 * s
            d.oval('ffffff', 540, y, 190, 46, a=0.85 * sin(pi * s), k=3)
            d.line('ffffff', 4, (478, y), (602, y), a=0.8 * sin(pi * s))
        k = ease(u, 12.22, 12.67) * (1 - ease(u, 13.82, 14.42))
        if k > 0:
            for sd in (-1, 1):
                with d.group(540 + sd * 64, Y + 130, r=sd * -0.16, s=1.35):
                    P = [(0, 0), (4, 50), (-34, 104), (-12, 98), (0, 116), (14, 98), (38, 104), (12, 50), (0, 0)]
                    for i in range(8):
                        for j in range(3):
                            a0 = j / 3
                            a1 = a0 + 0.2
                            (p, q1) = (P[i], P[i + 1])
                            d.line('ffb35c', 5, (p[0] + (q1[0] - p[0]) * a0, p[1] + (q1[1] - p[1]) * a0), (p[0] + (q1[0] - p[0]) * a1, p[1] + (q1[1] - p[1]) * a1), a=k)
