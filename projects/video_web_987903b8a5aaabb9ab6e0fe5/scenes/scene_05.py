from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    p = min(1, max(0, (u - 1.94) / 3.78))
    q = min(1, max(0, (u - 6.58) / 3.8))
    o = 1 - ease(u, 14.18, 14.979999999999999)
    z = 1 - o
    with vector_layer(img) as d:
        d.rect('6db7e6/b9def0/f7ead0', 0, 0, 1080, 1920)
        d.oval('fff6d8', 870, 300, 420, a=0.75, k=3)
        d.oval('fffdf2', 870, 300, 58, a=0.9)
        for (x, y, s) in [(250, 560, 1.0), (830, 430, 1.25), (620, 760, 0.8)]:
            for i in range(5):
                d.oval('ffffff', x + u * 6 * s + (i - 2) * 52 * s, y - abs(sin(i * 1.9)) * 24 * s, 66 * s, 30 * s, a=0.34, k=3)
        d.shape('7fa9b8/5d8a99', (0, 1062), (0, 1062 - 70), (150, 1062 - 118, 300, 1062 - 64), (470, 1062 - 150, 640, 1062 - 70), (820, 1062 - 120, 1080, 1062 - 54), (1080, 1062), a=0.75)
        mat = [(x * 54, 1060 + 8 * sin(x * 0.9 + u * 1.9) + 4.8 * sin(x * 0.43 - u * 1.3)) for x in range(21)]
        d.shape('1f8db6/0c5583/05264a', *mat, (1080, 1920), (0, 1920), a=1)
        for i in range(6):
            for j in range(6):
                f = 0.3 + 0.14 * j
                d.shape('bfefff', (90 + i * 190, 1060 + 14), (140 + i * 190, 1060 + 14), (140 + i * 190 - 200 * f, 1060 + 14 + 640 * f), (90 + i * 190 - 260 * f, 1060 + 14 + 640 * f), a=0.012)
        d.line('e9fbff', 6, *mat, a=0.9)
        d.line('8fdcf2', 16, *[(x, y + 13) for (x, y) in mat], a=0.35)
        for (y, n) in [(632, 7), (1440, 2)]:
            d.line('0c2a3e', 8, (90, y), (90 + 150 * (n - 1), y), a=0.55 * o)
            d.line('ffffff', 4, (90, y), (90 + 150 * (n - 1), y), a=0.95 * o)
            for i in range(7):
                if i < n:
                    d.line('0c2a3e', 8, (90 + i * 150, y - 19), (90 + i * 150, y + 19), a=0.5 * o)
                    d.line('ffffff', 4, (90 + i * 150, y - 17), (90 + i * 150, y + 17), a=0.95 * o)
        if p > 0:
            P = [(132 + 143 * t + 0.4 * X, 1262 + 0.4 * Y) for t in [p * i / 90 for i in range(91)] for h in [t * tau * 5] for e in [0.78 * (1.06 - 0.76 * 1) * sin(h - 0.25 - 0.95 * 1)] for (X, Y) in [(8 + 290 * cos(e) * (-0.4 * cos(0) + 0.34 * sin(0)), -12 - 290 * sin(e) + 290 * cos(e) * (0.34 * cos(0) - -0.4 * sin(0)))]]
            d.line('3a2b00', 9, *P, a=0.35 * o)
            d.line('ffd326', 6, *P, a=0.95 * o)
        rr = 0
        with d.group(132 + 143 * p, 1262, r=rr, s=0.4):
            ax = -0.4 * cos(rr) + 0.34 * sin(rr)
            ay = 0.34 * cos(rr) - -0.4 * sin(rr)
            W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(p * tau * 5 + (1 - ease(p, 0, 0.02)) * 0) + s * ((1.06 - 0.76 * 1) * sin(p * tau * 5 + (1 - ease(p, 0, 0.02)) * 0 - 0.25 - 0.95 * 1))) + 0.0]]
            for i in range(10):
                (pa, pb) = (W[i], W[i + 1])
                nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=o)
                d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=o)
            d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * o)
            d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=o)
            d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * o)
            for i in (3, 5, 7, 9):
                d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * o)
            with d.group(-150, 0, r=0, s=1):
                d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=o)
                d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=o)
                d.line('26323c', 3, (0, 0), (-98, -16), a=o)
            d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=o)
            d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=o)
            d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=o)
            d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * o)
            d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * o)
            d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * o)
            d.oval('0c131a', 138, -9, 9, a=o)
            d.oval('4fd0ff', 136, -11, 4.5, a=o)
            for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                d.oval('0f171e', x, y, 3, a=0.6 * o)
            ax = -0.4 * cos(rr) + 0.34 * sin(rr)
            ay = 0.34 * cos(rr) - -0.4 * sin(rr)
            W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(p * tau * 5 + (1 - ease(p, 0, 0.02)) * 0) + s * ((1.06 - 0.76 * 1) * sin(p * tau * 5 + (1 - ease(p, 0, 0.02)) * 0 - 0.25 - 0.95 * 1))) + 0.0]]
            for i in range(10):
                (pa, pb) = (W[i], W[i + 1])
                nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=o)
                d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=o)
            d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * o)
            d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=o)
            d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * o)
            for i in (3, 5, 7, 9):
                d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * o)
            (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
            d.oval('ffd84a', xd, yd, 38, a=0.55 * o, k=3)
            d.oval('5a3d00', xd, yd, 16.5, a=o)
            d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=o)
            d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * o)
            d.oval('141d25', -6, -14, 31, 19, a=o)
            d.oval('8a9ca8/465865', -6, -16, 27, 15, a=o)
            d.oval('1b2730', -6, -15, 8, a=o)
        for i in range(5):
            x = 250 + i * 44 + 0
            y = 1350
            k = 1 if p * 5 >= i + 0.55 else 0
            d.oval('0c2a3e', x, y, 17, a=0.55 * o)
            d.oval('ffffff', x, y, 12, a=0.35 * o)
            d.oval('ffd326', x, y, 13, a=k * o)
        if q > 0:
            P = [(132 + 900 * t + 0.4 * X, 470 + 0.4 * Y) for t in [q * i / 90 for i in range(91)] for h in [t * tau * 5] for e in [0.78 * (1.06 - 0.76 * 0) * sin(h - 0.25 - 0.95 * 0)] for (X, Y) in [(8 + 290 * cos(e) * (-0.4 * cos(0) + 0.34 * sin(0)), -12 - 290 * sin(e) + 290 * cos(e) * (0.34 * cos(0) - -0.4 * sin(0)))]]
            d.line('3a2b00', 9, *P, a=0.35 * o)
            d.line('ffd326', 6, *P, a=0.95 * o)
        rr = 0
        with d.group(132 + 900 * q, 470, r=rr, s=0.4):
            ax = -0.4 * cos(rr) + 0.34 * sin(rr)
            ay = 0.34 * cos(rr) - -0.4 * sin(rr)
            W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(q * tau * 5 + (1 - ease(q, 0, 0.02)) * 0) + s * ((1.06 - 0.76 * 0) * sin(q * tau * 5 + (1 - ease(q, 0, 0.02)) * 0 - 0.25 - 0.95 * 0))) + 0.0]]
            for i in range(10):
                (pa, pb) = (W[i], W[i + 1])
                nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=o)
                d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=o)
            d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * o)
            d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=o)
            d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * o)
            for i in (3, 5, 7, 9):
                d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * o)
            with d.group(-150, 0, r=0, s=1):
                d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=o)
                d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=o)
                d.line('26323c', 3, (0, 0), (-98, -16), a=o)
            d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=o)
            d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=o)
            d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=o)
            d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * o)
            d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * o)
            d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * o)
            d.oval('0c131a', 138, -9, 9, a=o)
            d.oval('4fd0ff', 136, -11, 4.5, a=o)
            for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                d.oval('0f171e', x, y, 3, a=0.6 * o)
            ax = -0.4 * cos(rr) + 0.34 * sin(rr)
            ay = 0.34 * cos(rr) - -0.4 * sin(rr)
            W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(q * tau * 5 + (1 - ease(q, 0, 0.02)) * 0) + s * ((1.06 - 0.76 * 0) * sin(q * tau * 5 + (1 - ease(q, 0, 0.02)) * 0 - 0.25 - 0.95 * 0))) + 0.0]]
            for i in range(10):
                (pa, pb) = (W[i], W[i + 1])
                nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=o)
                d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=o)
            d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * o)
            d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=o)
            d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * o)
            for i in (3, 5, 7, 9):
                d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * o)
            (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
            d.oval('ffd84a', xd, yd, 38, a=0.55 * o, k=3)
            d.oval('5a3d00', xd, yd, 16.5, a=o)
            d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=o)
            d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * o)
            d.oval('141d25', -6, -14, 31, 19, a=o)
            d.oval('8a9ca8/465865', -6, -16, 27, 15, a=o)
            d.oval('1b2730', -6, -15, 8, a=o)
        for i in range(5):
            x = 250 + i * 44 + 0
            y = 330
            k = 1 if q * 5 >= i + 0.55 else 0
            d.oval('0c2a3e', x, y, 17, a=0.55 * o)
            d.oval('ffffff', x, y, 12, a=0.35 * o)
            d.oval('ffd326', x, y, 13, a=k * o)
        if z > 0:
            h = ease(u, 16.139999999999997, 16.939999999999998)
            rr = -1.12
            with d.group(560, 1330 - 70 * z + 12 * sin(u * 2) - 26 * h, r=rr, s=1.02):
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + -290 * s * cos(t) * ax, -290 * s * sin(t) + -290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(1.3 + 2.2 * sin(u * 1.6) * (0.5 + 0.5 * h)) + s * ((1.06 - 0.76 * 0.7) * sin(1.3 + 2.2 * sin(u * 1.6) * (0.5 + 0.5 * h) - 0.25 - 0.95 * 0.7))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * -1
                    cc = ('aebdc6' if i % 2 else '95a7b2') if nn < 0 else '6f8492' if i % 2 else '5d7180'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=z)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=z)
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * z)
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=z)
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * z)
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * z)
                with d.group(-150, 0, r=0, s=1):
                    d.shape('90a4b0/5b6f7d', (4, -6), (-60, -26, -104, -34), (-112, -20, -96, 6), (-40, 10, 4, 8), a=z)
                    d.shape('4a5d6a/2c3a45', (0, 2), (-50, 20, -92, 34), (-84, 8, -70, 0), a=z)
                    d.line('26323c', 3, (0, 0), (-98, -16), a=z)
                d.shape('1a242d', (-168, 0), (-120, -30, -40, -39), (40, -46, 120, -34), (172, -20, 184, 2), (168, 22, 110, 31), (20, 42, -70, 30), (-130, 20, -168, 0), a=z)
                d.shape('6d818f/3b4a56/202b35', (-164, 0), (-118, -27, -40, -35), (40, -42, 118, -31), (168, -18, 179, 1), (164, 19, 108, 27), (20, 37, -70, 26), (-128, 17, -164, 0), a=z)
                d.shape('f3f7f8/c4d2d9', (-60, -32), (30, -42, 116, -31), (166, -18, 179, 0), (140, -6, 96, -9), (20, -14, -46, -16), (-58, -22, -60, -32), a=z)
                d.line('ffffff', 3, (-40, -32), (40, -38, 118, -27), a=0.8 * z)
                d.line('0f171e', 2.4, (84, -34), (92, 0, 82, 29), a=0.55 * z)
                d.line('0f171e', 2.4, (-76, -28), (-70, 0, -78, 25), a=0.55 * z)
                d.oval('0c131a', 138, -9, 9, a=z)
                d.oval('4fd0ff', 136, -11, 4.5, a=z)
                for (x, y) in [(-60, 16), (0, 24), (60, 22), (-20, -24)]:
                    d.oval('0f171e', x, y, 3, a=0.6 * z)
                ax = -0.4 * cos(rr) + 0.34 * sin(rr)
                ay = 0.34 * cos(rr) - -0.4 * sin(rr)
                W = [(44 + 26 * s - 58 * s * s + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14, -66 + 8 * s + 46 * s ** 4 + 290 * s * cos(t) * ax, -290 * s * sin(t) + 290 * s * cos(t) * ay - 14 + 10 * s) for s in [i / 10 for i in range(11)] for t in [0.78 * ((1 - s) * sin(1.3 + 2.2 * sin(u * 1.6) * (0.5 + 0.5 * h)) + s * ((1.06 - 0.76 * 0.7) * sin(1.3 + 2.2 * sin(u * 1.6) * (0.5 + 0.5 * h) - 0.25 - 0.95 * 0.7))) + 0.0]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    nn = ((pb[0] - pa[0]) * (pa[3] - pa[1]) - (pb[1] - pa[1]) * (pa[2] - pa[0])) * 1
                    cc = ('dfe8ea' if i % 2 else 'b9c9d0') if nn < 0 else '8fa4b0' if i % 2 else '75899a'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=z)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=z)
                d.line('26323c', 3, *[(p[2], p[3]) for p in W], a=0.45 * z)
                d.line('1c262f', [9 - 0.55 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=z)
                d.line('d6e2e8', 2, *[(p[0] - 1, p[1] - 2) for p in W], a=0.55 * z)
                for i in (3, 5, 7, 9):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.8 * z)
                (xd, yd) = (W[10][0] - 4, W[10][1] + 2)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * z, k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=z)
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=z)
                d.oval('ffffff', xd - 4, yd - 5, 4, a=0.9 * z)
                d.oval('141d25', -6, -14, 31, 19, a=z)
                d.oval('8a9ca8/465865', -6, -16, 27, 15, a=z)
                d.oval('1b2730', -6, -15, 8, a=z)
            d.line('ffffff', 5, *[(660 + (120 + 90 * h) * cos(i * tau / 30), 1062 + (18 + 14 * h) * sin(i * tau / 30)) for i in range(31)], a=0.6 * h)
    if ease(u, 5.0200000000000005, 5.42) * (1 - ease(u, 14.18, 14.78)) > 0.01:
        blit(img, text('gần 1 m', BV_XBOLD, 46, (6, 18, 32)), 356 + 2, 1440 + 3, 0.8 * (ease(u, 5.0200000000000005, 5.42) * (1 - ease(u, 14.18, 14.78))))
        blit(img, text('gần 1 m', BV_XBOLD, 46, (255, 216, 74)), 356, 1440, ease(u, 5.0200000000000005, 5.42) * (1 - ease(u, 14.18, 14.78)))
    if ease(u, 9.700000000000001, 10.100000000000001) * (1 - ease(u, 14.18, 14.78)) > 0.01:
        blit(img, text('khoảng 6 m', BV_XBOLD, 46, (6, 18, 32)), 866 + 2, 690 + 3, 0.8 * (ease(u, 9.700000000000001, 10.100000000000001) * (1 - ease(u, 14.18, 14.78))))
        blit(img, text('khoảng 6 m', BV_XBOLD, 46, (255, 216, 74)), 866, 690, ease(u, 9.700000000000001, 10.100000000000001) * (1 - ease(u, 14.18, 14.78)))
