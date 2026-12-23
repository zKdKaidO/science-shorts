from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('6db7e6/b9def0/f7ead0', 0, 0, 1080, 1920)
        d.oval('fff6d8', 200, 700, 420, a=0.75, k=3)
        d.oval('fffdf2', 200, 700, 58, a=0.9)
        for (x, y, s) in [(250, 560, 1.0), (830, 430, 1.25), (620, 760, 0.8)]:
            for i in range(5):
                d.oval('ffffff', x + u * 6 * s + (i - 2) * 52 * s, y - abs(sin(i * 1.9)) * 24 * s, 66 * s, 30 * s, a=0.34, k=3)
        d.shape('7fa9b8/5d8a99', (0, 1272), (0, 1272 - 70), (150, 1272 - 118, 300, 1272 - 64), (470, 1272 - 150, 640, 1272 - 70), (820, 1272 - 120, 1080, 1272 - 54), (1080, 1272), a=0.75)
        mat = [(x * 54, 1270 + 6 * sin(x * 0.9 + u * 1.9) + 3.6 * sin(x * 0.43 - u * 1.3)) for x in range(21)]
        d.shape('1f8db6/0c5583/05264a', *mat, (1080, 1920), (0, 1920), a=1)
        for i in range(6):
            for j in range(6):
                f = 0.3 + 0.14 * j
                d.shape('bfefff', (90 + i * 190, 1270 + 14), (140 + i * 190, 1270 + 14), (140 + i * 190 - 200 * f, 1270 + 14 + 640 * f), (90 + i * 190 - 260 * f, 1270 + 14 + 640 * f), a=0.012)
        d.line('e9fbff', 6, *mat, a=0.9)
        d.line('8fdcf2', 16, *[(x, y + 13) for (x, y) in mat], a=0.35)
        s = ease(u, 6.92, 8.379999999999999)
        f = max(0, u - 9.84)
        r = -1.571 + 0.349 * s
        ph = 5 * u + 5 * ease(u, 5.22, 5.62) * (1 - s) * sin(u * 1.3)
        L = 250
        X0 = 520
        X = X0 + L * cos(-r) * 1.0 * s
        Y = 1270 + 30 - L * sin(-r)
        w = ease(f, -0.35, 1.92) - ease(0, -0.35, 1.92)
        X = X + 215 * w * w
        Y = Y - 300 * w
        r = r + 0.85 * ease(f, 0.45, 1.92)
        k = ease(u, 7.12, 7.62) * (1 - ease(u, 10.54, 11.14))
        if k > 0:
            d.shape('ffd84a', (X0, 1270), *[(X0 + 190 * cos(t), 1270 - 190 * sin(t)) for t in [1.222 * s * i / 20 for i in range(21)]], a=0.3 * k)
            d.line('ffd84a', 8, *[(X0 + 190 * cos(t), 1270 - 190 * sin(t)) for t in [1.222 * s * i / 20 for i in range(21)]], a=k)
            d.line('ffffff', 5, (X0, 1270), (X0 + 330, 1270), a=k)
            for i in range(13):
                d.line('ffffff', 5, (X0 + i * 44 * cos(-r), 1270 - i * 44 * sin(-r)), (X0 + (i * 44 + 24) * cos(-r), 1270 - (i * 44 + 24) * sin(-r)), a=0.9 * k)
        if u < 11.86:
            rr = r
            with d.group(X, Y, r=rr, s=1.22):
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.72 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0) * sin(ph - 0.25 - 0.95 * 0))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                    cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1 - ease(u, 11.54, 11.84))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1 - ease(u, 11.54, 11.84))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1 - ease(u, 11.54, 11.84))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1 - ease(u, 11.54, 11.84))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1 - ease(u, 11.54, 11.84))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1 - ease(u, 11.54, 11.84))
                with d.group(-150, 0, r=0.42 * sin((u - 4.38) * 3.2) * ease(u, 4.28, 4.58) * (1 - s), s=1):
                    d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=1 - ease(u, 11.54, 11.84))
                    d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=1 - ease(u, 11.54, 11.84))
                    d.line('26323c', 3, (0, 0), (-98, -16), a=1 - ease(u, 11.54, 11.84))
                d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=1 - ease(u, 11.54, 11.84))
                d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=1 - ease(u, 11.54, 11.84))
                d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=1 - ease(u, 11.54, 11.84))
                d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * 1 - ease(u, 11.54, 11.84))
                d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * 1 - ease(u, 11.54, 11.84))
                d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * 1 - ease(u, 11.54, 11.84))
                d.oval('0c131a', 138, -9, 9, a=1 - ease(u, 11.54, 11.84))
                d.oval('4fd0ff', 136, -11, 4.5, a=1 - ease(u, 11.54, 11.84))
                for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                    d.oval('0f171e', x, y, 3, a=0.6 * 1 - ease(u, 11.54, 11.84))
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.72 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0) * sin(ph - 0.25 - 0.95 * 0))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                    cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=1 - ease(u, 11.54, 11.84))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=1 - ease(u, 11.54, 11.84))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * 1 - ease(u, 11.54, 11.84))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=1 - ease(u, 11.54, 11.84))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * 1 - ease(u, 11.54, 11.84))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * 1 - ease(u, 11.54, 11.84))
                (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * 1 - ease(u, 11.54, 11.84), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=1 - ease(u, 11.54, 11.84))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=1 - ease(u, 11.54, 11.84))
                d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * 1 - ease(u, 11.54, 11.84))
                d.oval('141d25', -6, -14, 31, 19, a=1 - ease(u, 11.54, 11.84))
                d.oval('8a9ca8/465865', -6, -16, 27, 15, a=1 - ease(u, 11.54, 11.84))
                d.oval('1b2730', -6, -15, 8, a=1 - ease(u, 11.54, 11.84))
        else:
            g = u - 11.76
            q = ease(u, 13.21, 14.89)
            R = -1.6 - 1.55 * q
            Yb = 1010 - 60 * ease(g, 0.1, 1.0) * (1 - q) + 330 * q * q + 60 * (1 - ease(g, 0.05, 0.6))
            Xb = 540 - 190 * q
            rr = R
            with d.group(Xb, Yb, r=rr, s=1.22):
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.72 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0) * sin(ph - 0.25 - 0.95 * 0))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                    cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=ease(g, 0.05, 0.35))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=ease(g, 0.05, 0.35))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * ease(g, 0.05, 0.35))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=ease(g, 0.05, 0.35))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * ease(g, 0.05, 0.35))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * ease(g, 0.05, 0.35))
                with d.group(-150, 0, r=0, s=1):
                    d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=ease(g, 0.05, 0.35))
                    d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=ease(g, 0.05, 0.35))
                    d.line('26323c', 3, (0, 0), (-98, -16), a=ease(g, 0.05, 0.35))
                d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=ease(g, 0.05, 0.35))
                d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=ease(g, 0.05, 0.35))
                d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=ease(g, 0.05, 0.35))
                d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * ease(g, 0.05, 0.35))
                d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * ease(g, 0.05, 0.35))
                d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * ease(g, 0.05, 0.35))
                d.oval('0c131a', 138, -9, 9, a=ease(g, 0.05, 0.35))
                d.oval('4fd0ff', 136, -11, 4.5, a=ease(g, 0.05, 0.35))
                for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                    d.oval('0f171e', x, y, 3, a=0.6 * ease(g, 0.05, 0.35))
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.72 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * 0) * sin(ph - 0.25 - 0.95 * 0))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                    cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=ease(g, 0.05, 0.35))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=ease(g, 0.05, 0.35))
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * ease(g, 0.05, 0.35))
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=ease(g, 0.05, 0.35))
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * ease(g, 0.05, 0.35))
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * ease(g, 0.05, 0.35))
                (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * ease(g, 0.05, 0.35), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=ease(g, 0.05, 0.35))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=ease(g, 0.05, 0.35))
                d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * ease(g, 0.05, 0.35))
                d.oval('141d25', -6, -14, 31, 19, a=ease(g, 0.05, 0.35))
                d.oval('8a9ca8/465865', -6, -16, 27, 15, a=ease(g, 0.05, 0.35))
                d.oval('1b2730', -6, -15, 8, a=ease(g, 0.05, 0.35))
            k = ease(u, 13.360000000000001, 13.860000000000001) * (1 - ease(u, 14.940000000000001, 15.34))
            P = [(560 - 250 * cos(t), 1010 - 250 * sin(t)) for t in [2.0 - 1.5 * i / 20 * ease(u, 13.360000000000001, 14.64) for i in range(21)]]
            d.line('ff6a4a', 12, *P, a=k)
            (x, y) = P[20]
            d.oval('ff6a4a', x, y, 17, a=k)
        mat = [(i * 54, 1270 + 6 * sin(i * 0.9 + u * 1.9) + 3.6 * sin(i * 0.43 - u * 1.3)) for i in range(21)]
        d.shape('2b9cc4/0f5f90/05264a', *mat, (1080, 1920), (0, 1920), a=0.62)
        d.line('f4fdff', 6, *mat, a=0.95)
        t = u - 9.84
        if 0 < t < 1.3:
            for i in range(24):
                v = 180 + i * 44 % 276
                g = -pi / 2 + (i / 23 - 0.5) * 2.3
                d.oval('f2fcff', 600 + v * cos(g) * t, 1270 + v * 1.5 * sin(g) * t + 624 * t * t, (3 + i % 4 * 2.2) * 1.2, a=0.95 * (1 - ease(t, 0.78, 1.3)) * (1 if v * 1.5 * sin(g) + 624 * t < 0 else 0))
            d.line('ffffff', 5, *[(600 + (60 + 312 * t) * cos(i * tau / 28), 1270 + (12 + 53 * t) * sin(i * tau / 28)) for i in range(29)], a=0.6 * (1 - ease(t, 0.2, 1.3)))
        t = u - 14.76
        if 0 < t < 1.6:
            for i in range(34):
                v = 225 + i * 48 % 345
                g = -pi / 2 + (i / 33 - 0.5) * 2.3
                d.oval('f2fcff', 350 + v * cos(g) * t, 1270 + v * 1.5 * sin(g) * t + 780 * t * t, (3 + i % 4 * 2.2) * 1.5, a=0.95 * (1 - ease(t, 0.96, 1.6)) * (1 if v * 1.5 * sin(g) + 780 * t < 0 else 0))
            d.line('ffffff', 5, *[(350 + (60 + 390 * t) * cos(i * tau / 28), 1270 + (12 + 66 * t) * sin(i * tau / 28)) for i in range(29)], a=0.6 * (1 - ease(t, 0.2, 1.6)))
    if ease(u, 8.129999999999999, 8.48) * (1 - ease(u, 10.54, 11.14)) > 0.01:
        blit(img, text('70°', BV_XBOLD, 84, (6, 18, 32)), 790 + 2, 1178 + 3, 0.8 * (ease(u, 8.129999999999999, 8.48) * (1 - ease(u, 10.54, 11.14))))
        blit(img, text('70°', BV_XBOLD, 84, (255, 216, 74)), 790, 1178, ease(u, 8.129999999999999, 8.48) * (1 - ease(u, 10.54, 11.14)))
