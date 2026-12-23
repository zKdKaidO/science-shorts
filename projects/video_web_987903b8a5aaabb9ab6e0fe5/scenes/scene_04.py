from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    if u < 12.11:
        with vector_layer(img) as d:
            w = 1 - ease(u, 7.6899999999999995, 8.99)
            y0 = -60 + 1410 * (1 - w)
            vo = ease(u, 1.6, 2.4)
            d.rect('6db7e6/b9def0/f7ead0', 0, 0, 1080, 1920)
            d.oval('fff6d8', 180, 330, 420, a=0.75, k=3)
            d.oval('fffdf2', 180, 330, 58, a=0.9)
            for (x, y, s) in [(250, 560, 1.0), (830, 430, 1.25), (620, 760, 0.8)]:
                for i in range(5):
                    d.oval('ffffff', x + u * 6 * s + (i - 2) * 52 * s, y - abs(sin(i * 1.9)) * 24 * s, 66 * s, 30 * s, a=0.34, k=3)
            d.shape('7fa9b8/5d8a99', (0, 1330), (0, 1330 - 70), (150, 1330 - 118, 300, 1330 - 64), (470, 1330 - 150, 640, 1330 - 70), (820, 1330 - 120, 1080, 1330 - 54), (1080, 1330), a=0.75)
            d.rect('2596bd/0d5a8c/062a4e', 0, max(0, y0), 1080, 1920)
            for i in range(6):
                d.shape('bfefff', (90 + i * 190, y0), (150 + i * 190, y0), (i * 190 - 60, 1960), (i * 190 - 170, 1960), a=0.05)
            for i in range(26):
                y = (i * 331.7 - u * (9 + i % 5 * 4)) % 1920
                d.oval('d7f6ff', (i * 197.3 + 14 * sin(u * 0.5 + i)) % 1080, y, 2.2 + i % 3, a=0.35 if y > y0 else 0)
            mat = [(i * 54, y0 + 14 * sin(i * 0.9 + u * 2) + 8 * sin(i * 0.4 - u * 1.3)) for i in range(21)]
            d.line('f1fdff', 9, *mat, a=0.95)
            d.line('8fdcf2', 22, *[(x, y + 16) for (x, y) in mat], a=0.4)
            ph = vo * (4.6 * (u - 2.0) + 1.2 * max(0, u - 7.84))
            Y = 930 - 34 * ease(u, 10.54, 11.739999999999998) + 10 * sin(ph) * vo
            dd = ease(u, 0.41000000000000003, 0.66)
            Mg = 0.7 * (1.06 - 0.76 * 1)
            Pc = [(540 + 1.62 * (23 + 250 * cos(e)), 930 + 1.62 * (-5 - 250 * sin(e))) for i in range(33) for e in [Mg * (1 - 2 * i / 32)]]
            Pc = Pc[:max(2, int(33 * ease(u, 6.08, 6.9799999999999995)))]
            d.line('ffe27a', 13, *Pc, a=0.5 * ease(u, 6.08, 6.4799999999999995) * (1 - 0.35 * (1 - w)))
            Mg = 0.7 * (1.06 - 0.76 * 0)
            Pc = [(540 + 1.62 * (23 + 250 * cos(e)), Y + 1.62 * (-5 - 250 * sin(e))) for i in range(33) for e in [Mg * (1 - 2 * i / 32)]]
            Pc = Pc[:max(2, int(33 * ease(u, 9.120000000000001, 10.120000000000001)))]
            d.line('ffd326', 15, *Pc, a=0.62 * ease(u, 9.120000000000001, 9.520000000000001))
            with d.group(540, Y, r=0, s=1.62):
                for sd in (-1, 1):
                    W = [(sd * (26 + 250 * s * cos(t)), -8 - 250 * s * sin(t), s) for s in [i / 12 for i in range(13)] for t in [0.7 * ((1 - s) * sin(ph) + s * ((1.06 - 0.76 * w) * sin(ph - 0.25 - 0.95 * w)))]]
                    B = [(x - sd * 6, y + (46 - 34 * s) * (0.55 + 0.45 * (1 - s))) for (x, y, s) in W]
                    for i in range(12):
                        cc = 'd9e4e8' if i % 2 else 'bccbd2'
                        d.shape(cc, W[i][:2], W[i + 1][:2], B[i])
                        d.shape(cc, W[i + 1][:2], B[i + 1], B[i])
                    for i in (3, 6, 9):
                        d.line('2b3843', 3, W[i][:2], B[i], a=0.8)
                    d.line('55697a', 2.4, *B, a=0.7)
                    d.line('141d25', [15 - 0.9 * i for i in range(13)], *[p[:2] for p in W])
                    d.line('dfe9ee', 2.4, *[(p[0], p[1] - 3) for p in W], a=0.6)
                d.shape('8296a3/4c606d', (-8, -20), (-74, -66), (-62, -78), (0, -44), (62, -78), (74, -66), (8, -20))
                d.oval('0e151c', 0, 0, 52, 58)
                d.oval('8da1ae/475a67/1d2832', 0, 0, 48, 54)
                d.shape('f5f9fa/cbd8de', (-40, -22), (-30, -56, 0, -56), (30, -56, 40, -22), (20, -6, 0, -4), (-20, -6, -40, -22))
                d.oval('0b1116', 0, 12, 17)
                d.oval('35566b/0d1a24', 0, 12, 13)
                d.oval('9fe3ff', -4, 7, 4)
                if dd > 0:
                    (xd, yd) = (W[12][0] - 3, W[12][1] + 3)
                    d.oval('ffd84a', xd, yd, 34, a=0.55 * dd, k=3)
                    d.oval('5a3d00', xd, yd, 14.5 * dd)
                    d.oval('fff3b0/ffd326/e89a00', xd, yd, 12.5 * dd)
            k = ease(u, -0.5399999999999999, 0.41000000000000003) - ease(u, 0.86, 1.66)
            if k > 0:
                with d.group(966 + 240 * (1 - k), 914 - 260 * (1 - k), r=0.62, s=1):
                    d.shape('8a5a2c/d99a4e/8a5a2c', (-15, -86), (-24, -420), (24, -420), (15, -86), k=1)
                    d.shape('7f909b/e9f1f4/7f909b', (-19, -60), (-17, -130), (17, -130), (19, -60), k=1)
                    d.shape('fff0a0/ffd326/e09a00', (-18, -62), (-24, -30, 0, 2), (24, -30, 18, -62))
            k = w * ease(u, 2.9199999999999995, 3.3199999999999994) * max(0, abs(cos(ph)) - 0.2)
            q = 1 if cos(ph) > 0 else -1
            for i in range(3):
                for sd in (-1, 1):
                    x = 540 + sd * (190 + i * 88)
                    y = Y - q * (128 + 10 * i) - 150 * (0.12 * i) * sin(ph)
                    d.line('dffaff', 13, (x, y - q * 76), (x, y), a=0.85 * k)
                    d.shape('dffaff', (x - 25, y - q * 4), (x + 25, y - q * 4), (x, y + q * 34), a=0.85 * k)
            k = ease(u, 10.54, 11.139999999999999)
            if k > 0:
                d.line('ffffff', 12, (540, Y + 250), (540, Y + 250 - 110 * k), a=0.8 * k)
                d.shape('ffffff', (514, Y + 254 - 110 * k), (566, Y + 254 - 110 * k), (540, Y + 214 - 110 * k), a=0.8 * k)
    else:
        with vector_layer(img) as d:
            d.rect('123247/0c2233/081622', 0, 0, 1080, 1920)
            d.oval('3d8db3', 540, 980, 760, a=0.32, k=3)
            for i in range(13):
                d.line('9fd4ea', 1.6, (60 + i * 80, 640), (60 + i * 80, 1440), a=0.12)
            s = ease(u, 14.48, 15.18)
            k = ease(u, 12.11, 12.51)
            with d.group(540, 760 + 40 * (1 - k), r=0, s=0.6):
                hh = 430.0 * -1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * (k * (1 - 0.62 * s)))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * (k * (1 - 0.62 * s)))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k * (1 - 0.62 * s))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * (k * (1 - 0.62 * s)))
                hh = 430.0 * 1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * (k * (1 - 0.62 * s)))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * (k * (1 - 0.62 * s)))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k * (1 - 0.62 * s))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * (k * (1 - 0.62 * s)))
                (xd, yd) = (W[10][0], W[10][1] + 8)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * (k * (1 - 0.62 * s)), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=k * (1 - 0.62 * s))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=k * (1 - 0.62 * s))
                d.shape('8296a3/4c606d', (-8, 150), (-62, 236), (-40, 250), (0, 214), (40, 250), (62, 236), (8, 150), a=k * (1 - 0.62 * s))
                d.shape('141d25', (0, -186), (-30, -168, -46, -110), (-52, 20, -36, 110), (-20, 164, 0, 176), (20, 164, 36, 110), (52, 20, 46, -110), (30, -168, 0, -186), a=k * (1 - 0.62 * s))
                d.shape('8fa3b0/dfe9ed/8499a6', (0, -181), (-27, -164, -42, -108), (-47, 20, -32, 108), (-17, 158, 0, 170), (17, 158, 32, 108), (47, 20, 42, -108), (27, -164, 0, -181), a=k * (1 - 0.62 * s), k=1)
                d.line('5d7280', 2.6, (-41, -96), (0, -88, 41, -96), a=0.8 * (k * (1 - 0.62 * s)))
                d.line('5d7280', 2.6, (-41, 84), (0, 92, 40, 84), a=0.8 * (k * (1 - 0.62 * s)))
                d.line('5d7280', 2, (0, -88), (0, 86), a=0.45 * (k * (1 - 0.62 * s)))
                for (x, y) in [(-28, -78), (28, -78), (-26, 68), (26, 68)]:
                    d.oval('4a5d6a', x, y, 3.4, a=0.9 * (k * (1 - 0.62 * s)))
            d.line('cfe6f0', 4, (282.0, 858), (798.0, 858), a=k * (1 - 0.6 * s))
            d.line('cfe6f0', 4, (282.0, 844), (282.0, 872), a=k * (1 - 0.6 * s))
            d.line('cfe6f0', 4, (798.0, 844), (798.0, 872), a=k * (1 - 0.6 * s))
            k = ease(u, 12.23, 12.63)
            d.oval('ffd84a', 540, 1015, 520, 190, a=0.3 * s, k=3)
            with d.group(540, 1015 + 40 * (1 - k), r=0, s=0.6):
                hh = 573.3 * -1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k)
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * k)
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * k)
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k)
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * k)
                hh = 573.3 * 1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k)
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k)
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * k)
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * k)
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k)
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * k)
                (xd, yd) = (W[10][0], W[10][1] + 8)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * k, k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=k)
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=k)
                d.shape('8296a3/4c606d', (-8, 150), (-62, 236), (-40, 250), (0, 214), (40, 250), (62, 236), (8, 150), a=k)
                d.shape('141d25', (0, -186), (-30, -168, -46, -110), (-52, 20, -36, 110), (-20, 164, 0, 176), (20, 164, 36, 110), (52, 20, 46, -110), (30, -168, 0, -186), a=k)
                d.shape('8fa3b0/dfe9ed/8499a6', (0, -181), (-27, -164, -42, -108), (-47, 20, -32, 108), (-17, 158, 0, 170), (17, 158, 32, 108), (47, 20, 42, -108), (27, -164, 0, -181), a=k, k=1)
                d.line('5d7280', 2.6, (-41, -96), (0, -88, 41, -96), a=0.8 * k)
                d.line('5d7280', 2.6, (-41, 84), (0, 92, 40, 84), a=0.8 * k)
                d.line('5d7280', 2, (0, -88), (0, 86), a=0.45 * k)
                for (x, y) in [(-28, -78), (28, -78), (-26, 68), (26, 68)]:
                    d.oval('4a5d6a', x, y, 3.4, a=0.9 * k)
            d.line('ffd84a', 4, (196.0, 1113), (884.0, 1113), a=k * 1)
            d.line('ffd84a', 4, (196.0, 1099), (196.0, 1127), a=k * 1)
            d.line('ffd84a', 4, (884.0, 1099), (884.0, 1127), a=k * 1)
            k = ease(u, 12.35, 12.75)
            with d.group(540, 1285 + 40 * (1 - k), r=0, s=0.6):
                hh = 716.7 * -1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * (k * (1 - 0.62 * s)))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * (k * (1 - 0.62 * s)))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k * (1 - 0.62 * s))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * (k * (1 - 0.62 * s)))
                hh = 716.7 * 1
                W = [(hh * s, -46 - 20 * s + 62 * s * s, hh * s, 62 - 14 * s - 42 * s ** 4 + 4 * sin(s * 22)) for s in [i / 10 for i in range(11)]]
                for i in range(10):
                    (pa, pb) = (W[i], W[i + 1])
                    cc = 'cfdbe0' if i % 2 else 'b7c7cf'
                    d.shape(cc, (pa[0], pa[1]), (pb[0], pb[1]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape(cc, (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=k * (1 - 0.62 * s))
                    d.shape('ffd84a', (pa[0], pa[1]), (pb[0], pb[1]), (pb[2], pb[3]), (pa[2], pa[3]), a=0.5 * 0 * (k * (1 - 0.62 * s)))
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 3.4, (W[i][0], W[i][1]), (W[i][2], W[i][3]), a=0.75 * (k * (1 - 0.62 * s)))
                d.line('1c262f', [10 - 0.6 * i for i in range(11)], *[(p[0], p[1]) for p in W], a=k * (1 - 0.62 * s))
                d.line('3b4a55', 3, *[(p[2], p[3]) for p in W], a=0.6 * (k * (1 - 0.62 * s)))
                (xd, yd) = (W[10][0], W[10][1] + 8)
                d.oval('ffd84a', xd, yd, 38, a=0.55 * (k * (1 - 0.62 * s)), k=3)
                d.oval('5a3d00', xd, yd, 16.5, a=k * (1 - 0.62 * s))
                d.oval('fff3b0/ffd326/e89a00', xd, yd, 14.5, a=k * (1 - 0.62 * s))
                d.shape('8296a3/4c606d', (-8, 150), (-62, 236), (-40, 250), (0, 214), (40, 250), (62, 236), (8, 150), a=k * (1 - 0.62 * s))
                d.shape('141d25', (0, -186), (-30, -168, -46, -110), (-52, 20, -36, 110), (-20, 164, 0, 176), (20, 164, 36, 110), (52, 20, 46, -110), (30, -168, 0, -186), a=k * (1 - 0.62 * s))
                d.shape('8fa3b0/dfe9ed/8499a6', (0, -181), (-27, -164, -42, -108), (-47, 20, -32, 108), (-17, 158, 0, 170), (17, 158, 32, 108), (47, 20, 42, -108), (27, -164, 0, -181), a=k * (1 - 0.62 * s), k=1)
                d.line('5d7280', 2.6, (-41, -96), (0, -88, 41, -96), a=0.8 * (k * (1 - 0.62 * s)))
                d.line('5d7280', 2.6, (-41, 84), (0, 92, 40, 84), a=0.8 * (k * (1 - 0.62 * s)))
                d.line('5d7280', 2, (0, -88), (0, 86), a=0.45 * (k * (1 - 0.62 * s)))
                for (x, y) in [(-28, -78), (28, -78), (-26, 68), (26, 68)]:
                    d.oval('4a5d6a', x, y, 3.4, a=0.9 * (k * (1 - 0.62 * s)))
            d.line('cfe6f0', 4, (110.0, 1383), (970.0, 1383), a=k * (1 - 0.6 * s))
            d.line('cfe6f0', 4, (110.0, 1369), (110.0, 1397), a=k * (1 - 0.6 * s))
            d.line('cfe6f0', 4, (970.0, 1369), (970.0, 1397), a=k * (1 - 0.6 * s))
        if ease(u, 12.36, 12.76) * (1 - 0.6 * ease(u, 14.48, 15.18)) > 0.01:
            blit(img, text('60 cm', BV_XBOLD, 42, (6, 18, 32)), 725 + 2, 826 + 3, 0.8 * (ease(u, 12.36, 12.76) * (1 - 0.6 * ease(u, 14.48, 15.18))))
            blit(img, text('60 cm', BV_XBOLD, 42, (232, 243, 248)), 725, 826, ease(u, 12.36, 12.76) * (1 - 0.6 * ease(u, 14.48, 15.18)))
        if ease(u, 12.48, 12.88) > 0.01:
            blit(img, text('80 cm', BV_XBOLD, 50, (6, 18, 32)), 725 + 2, 1081 + 3, 0.8 * ease(u, 12.48, 12.88))
            blit(img, text('80 cm', BV_XBOLD, 50, (255, 216, 74)), 725, 1081, ease(u, 12.48, 12.88))
        if ease(u, 12.6, 13.0) * (1 - 0.6 * ease(u, 14.48, 15.18)) > 0.01:
            blit(img, text('100 cm', BV_XBOLD, 42, (6, 18, 32)), 760 + 2, 1351 + 3, 0.8 * (ease(u, 12.6, 13.0) * (1 - 0.6 * ease(u, 14.48, 15.18))))
            blit(img, text('100 cm', BV_XBOLD, 42, (232, 243, 248)), 760, 1351, ease(u, 12.6, 13.0) * (1 - 0.6 * ease(u, 14.48, 15.18)))
