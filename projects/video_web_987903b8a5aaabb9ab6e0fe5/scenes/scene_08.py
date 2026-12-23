from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    if u < 7.61:
        with vector_layer(img) as d:
            d.rect('6db7e6/b9def0/f7ead0', 0, 0, 1080, 1920)
            d.oval('fff6d8', 850, 300, 420, a=0.75, k=3)
            d.oval('fffdf2', 850, 300, 58, a=0.9)
            for (x, y, s) in [(250, 560, 1.0), (830, 430, 1.25), (620, 760, 0.8)]:
                for i in range(5):
                    d.oval('ffffff', x + u * 6 * s + (i - 2) * 52 * s, y - abs(sin(i * 1.9)) * 24 * s, 66 * s, 30 * s, a=0.34, k=3)
            d.shape('7fa9b8/5d8a99', (0, 802), (0, 802 - 70), (150, 802 - 118, 300, 802 - 64), (470, 802 - 150, 640, 802 - 70), (820, 802 - 120, 1080, 802 - 54), (1080, 802), a=0.75)
            mat = [(x * 54, 800 + 6 * sin(x * 0.9 + u * 1.9) + 3.6 * sin(x * 0.43 - u * 1.3)) for x in range(21)]
            d.shape('1f8db6/0c5583/05264a', *mat, (1080, 1920), (0, 1920), a=1)
            for i in range(6):
                for j in range(6):
                    f = 0.3 + 0.14 * j
                    d.shape('bfefff', (90 + i * 190, 800 + 14), (140 + i * 190, 800 + 14), (140 + i * 190 - 200 * f, 800 + 14 + 640 * f), (90 + i * 190 - 260 * f, 800 + 14 + 640 * f), a=0.012)
            d.line('e9fbff', 6, *mat, a=0.9)
            d.line('8fdcf2', 16, *[(x, y + 13) for (x, y) in mat], a=0.35)
            k = ease(u, 1.36, 1.86) * (1 - ease(u, 5.46, 6.06))
            d.line('0c2a3e', 10, (86, 800), (86, 1120), a=0.5 * k)
            d.line('ffffff', 5, (86, 800), (86, 1120), a=k)
            for i in range(6):
                d.line('ffffff', 5, (86, 800 + i * 64), (110 + 16 * (i % 5 == 0), 800 + i * 64), a=k)
            P = [(x + 0.74 * (X * cos(r) - Y * sin(r)), y + 0.74 * (X * sin(r) + Y * cos(r))) for t in [max(2.92, 2.92 + (u - 2.92) * i / 200) for i in range(201)] for x in [210 + 190 * ease(t, 3.52, 4.79) + 60 * ease(t, 4.79, 5.66) + 470 * ease(t, 5.46, 7.86)] for y in [1120 - 190 * ease(t, 3.52, 4.79) - 250 * ease(t, 4.69, 5.96) - 250 * ease(t, 5.66, 7.86)] for r in [-0.45 - 0.77 * ease(t, 3.82, 4.79) + 0.85 * ease(t, 5.76, 7.0600000000000005)] for w in [1 - ease(t, 4.69, 5.24)] for e in [0.85 * (1.06 - 0.76 * w) * sin(t * 7.2 - 0.25 - 0.95 * w)] for (X, Y) in [(8 + 290 * cos(e) * (-0.4 * cos(r) + 0.34 * sin(r)), -12 - 290 * sin(e) + 290 * cos(e) * (0.34 * cos(r) - -0.4 * sin(r)))]]
            if u > 2.9699999999999998:
                d.line('ffe27a', 26, *P, a=0.2)
                d.line('ffd326', 9, *P, a=0.95)
            t = u
            X = 210 + 190 * ease(t, 3.52, 4.79) + 60 * ease(t, 4.79, 5.66) + 470 * ease(t, 5.46, 7.86)
            Y = 1120 - 190 * ease(t, 3.52, 4.79) - 250 * ease(t, 4.69, 5.96) - 250 * ease(t, 5.66, 7.86)
            R = -0.45 - 0.77 * ease(t, 3.82, 4.79) + 0.85 * ease(t, 5.76, 7.0600000000000005)
            w = 1 - ease(t, 4.69, 5.24)
            rr = R
            with d.group(X, Y, r=rr, s=0.74):
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.85 * ((1 - s) * sin(u * 7.2) + s * ((1.06 - 0.76 * w) * sin(u * 7.2 - 0.25 - 0.95 * w))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                    cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1)
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1)
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1)
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1)
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1)
                with d.group(-150, 0, r=0, s=1):
                    d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=1)
                    d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=1)
                    d.line('26323c', 3, (0, 0), (-98, -16), a=1)
                d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=1)
                d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=1)
                d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=1)
                d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * 1)
                d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * 1)
                d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * 1)
                d.oval('0c131a', 138, -9, 9, a=1)
                d.oval('4fd0ff', 136, -11, 4.5, a=1)
                for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                    d.oval('0f171e', x, y, 3, a=0.6 * 1)
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.85 * ((1 - s) * sin(u * 7.2) + s * ((1.06 - 0.76 * w) * sin(u * 7.2 - 0.25 - 0.95 * w))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                    cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1)
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1)
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1)
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1)
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1)
                (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * 1, k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=1)
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=1)
                d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * 1)
                d.oval('141d25', -6, -14, 31, 19, a=1)
                d.oval('8a9ca8/465865', -6, -16, 27, 15, a=1)
                d.oval('1b2730', -6, -15, 8, a=1)
            mat = [(i * 54, 800 + 6 * sin(i * 0.9 + u * 1.9) + 3.6 * sin(i * 0.43 - u * 1.3)) for i in range(21)]
            d.shape('2b9cc4/0f5f90/05264a', *mat, (1080, 1920), (0, 1920), a=0.4)
            d.line('f4fdff', 6, *mat, a=0.95)
            t = u - 4.79
            if 0 < t < 1.3:
                for i in range(28):
                    v = 165 + i * 42 % 253
                    g = -pi / 2 + (i / 27 - 0.5) * 2.3
                    d.oval('f2fcff', 450 + v * cos(g) * t, 800 + v * 1.5 * sin(g) * t + 572 * t * t, (3 + i % 4 * 2.2) * 1.1, a=0.95 * (1 - ease(t, 0.78, 1.3)) * (1 if v * 1.5 * sin(g) + 572 * t < 0 else 0))
                d.line('ffffff', 5, *[(450 + (60 + 286 * t) * cos(i * tau / 28), 800 + (12 + 48 * t) * sin(i * tau / 28)) for i in range(29)], a=0.6 * (1 - ease(t, 0.2, 1.3)))
        if ease(u, 1.46, 1.86) * (1 - ease(u, 5.46, 6.06)) > 0.01:
            blit(img, text('0,5 m', BV_XBOLD, 44, (6, 18, 32)), 190 + 2, 960 + 3, 0.8 * (ease(u, 1.46, 1.86) * (1 - ease(u, 5.46, 6.06))))
            blit(img, text('0,5 m', BV_XBOLD, 44, (255, 255, 255)), 190, 960, ease(u, 1.46, 1.86) * (1 - ease(u, 5.46, 6.06)))
    else:
        with vector_layer(img) as d:
            d.rect('4f9fd6/8fc7ea/d9ecf2', 0, 0, 1080, 1920)
            d.oval('fff6d8', 190, 300, 420, a=0.75, k=3)
            d.oval('fffdf2', 190, 300, 58, a=0.9)
            for (x, y, s) in [(250, 560, 1.0), (830, 430, 1.25), (620, 760, 0.8)]:
                for i in range(5):
                    d.oval('ffffff', x + u * 6 * s + (i - 2) * 52 * s, y - abs(sin(i * 1.9)) * 24 * s, 66 * s, 30 * s, a=0.34, k=3)
            xa = ease(u, 14.6, 16.9)
            k = ease(u, 9.219999999999999, 9.719999999999999) * (1 - ease(u, 12.120000000000001, 12.620000000000001))
            g = ease(u, 12.72, 13.22) * (1 - 0.8 * xa)
            y0 = 1500 - 330 * xa
            ph = u * 7.2
            d.shape('4f8aa3/356f8b', (0, y0), (0, y0 - 60), (220, y0 - 130, 430, y0 - 58), (700, y0 - 120, 1080, y0 - 46), (1080, y0), a=0.8 * xa)
            mat = [(x * 54, y0 + 7 * sin(x * 0.9 + u * 1.9) + 4.2 * sin(x * 0.43 - u * 1.3)) for x in range(21)]
            d.shape('1f8db6/0c5583/05264a', *mat, (1080, 1920), (0, 1920), a=1)
            for i in range(6):
                for j in range(6):
                    f = 0.3 + 0.14 * j
                    d.shape('bfefff', (90 + i * 190, y0 + 14), (140 + i * 190, y0 + 14), (140 + i * 190 - 200 * f, y0 + 14 + 640 * f), (90 + i * 190 - 260 * f, y0 + 14 + 640 * f), a=0.012)
            d.line('e9fbff', 6, *mat, a=0.9)
            d.line('8fdcf2', 16, *[(x, y + 13) for (x, y) in mat], a=0.35)
            with d.group(540 + 250 * xa, 700 - 200 * xa + 12 * sin(ph), r=0.1 * sin(u * 0.9) + 0.55 * xa, s=1.42 * (1 - xa) + 0.28 * xa):
                hh = 290 * -1 * (0.8 + 0.2 * cos(ph))
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1)
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * g * 1)
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * 1)
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1)
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * 1)
                hh = 290 * 1 * (0.8 + 0.2 * cos(ph))
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1)
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * g * 1)
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * 1)
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1)
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * 1)
                (xd, yd) = (W[10][0], W[10][1] + 8)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * 1, k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=1)
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=1)
                d.shape('8296a3/4c606d', (-8, 150), (-62, 236), (-40, 250), (0, 214), (40, 250), (62, 236), (8, 150), a=1)
                d.shape('141d25', (0, -186), (-30, -168, -46, -110), (-52, 20, -36, 110), (-20, 164, 0, 176), (20, 164, 36, 110), (52, 20, 46, -110), (30, -168, 0, -186), a=1)
                d.shape('8fa3b0/dfe9ed/8499a6', (0, -181), (-27, -164, -42, -108), (-47, 20, -32, 108), (-17, 158, 0, 170), (17, 158, 32, 108), (47, 20, 42, -108), (27, -164, 0, -181), a=1, k=1)
                d.line('5d7280', 2.6, (-41, -96), (0, -88, 41, -96), a=0.8 * 1)
                d.line('5d7280', 2.6, (-41, 84), (0, 92, 40, 84), a=0.8 * 1)
                d.line('5d7280', 2, (0, -88), (0, 86), a=0.45 * 1)
                for (x, y) in [(-28, -78), (28, -78), (-26, 68), (26, 68)]:
                    d.oval('4a5d6a', x, y, 3.4, a=0.9 * 1)
            d.line('ffffff', 9, *[(540 + 118 * cos(i * tau / 36), 720 + 215 * sin(i * tau / 36)) for i in range(37)], a=0.85 * k)
