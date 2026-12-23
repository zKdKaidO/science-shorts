from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('163d4c/0d2937/071822', 0, 0, 1080, 1920)
        d.oval('4aa6c0', 540, 960, 720, a=0.3, k=3)
        a = 1 - ease(u, 4.02, 4.72)
        if a > 0:
            d.shape('0c3a48', (170, 760), (910, 760), (960, 960, 910, 1190), (170, 1190), (120, 960, 170, 760), a=a)
            d.shape('7fd0df/3f9db3/23758c', (180, 770), (900, 770), (946, 960, 900, 1180), (180, 1180), (134, 960, 180, 770), a=0.92 * a)
            d.line('e6fcff', 6, (200, 790), (880, 790), a=0.8 * a)
            e = ease(u, 0.8, 3.42)
            for i in range(9):
                d.line('eafcff', 5, *[(200 + j * 34, 820 + i * 40 + (1 - e) * 46 * sin(j * 0.8 + i * 2.4) + 10 * sin(j * 0.5 + i + u)) for j in range(21)], a=0.75 * a)
        q = ease(u, 7.2, 10.02)
        a = ease(u, 4.22, 4.819999999999999) * (1 - ease(q, 0.35, 0.8))
        if a > 0.01:
            with d.group(540, 980, r=-0.55 + 0.12 * sin(u * 0.9), s=1.12):
                d.line('5b6b75', 15, (-440, 0), (-160, 0), a=a)
                d.line('d5e0e6', 7, (-440, -3), (-160, -3), a=a)
                d.line('5b6b75', 9, *[(-440 - 34 * sin(i * pi / 14), -26 + 26 * cos(i * pi / 14)) for i in range(29)], a=a)
                for i in range(64):
                    x = -160 + i * 8.6
                    R = 112 * sqrt(max(0, 1 - ((i - 32) / 36) ** 4))
                    for j in range(6):
                        g = j * pi / 3 + i * 0.62 + u * 1.6
                        y = R * sin(g)
                        c = 'f4f8fa' if cos(g) > 0.3 else 'a9c0cb' if cos(g) > -0.3 else '6d8996'
                        d.line(c, 2.6, (x, 0), (x + 9 * cos(g), y), a=a)
                d.line('8495a0', 10, (-160, 0), (394, 0), a=a)
                d.line('eef4f7', 3, (-160, -3), (394, -3), a=a)
        b = ease(q, 0.3, 0.85)
        v = ease(u, 13.22, 14.92)
        z = ease(u, 15.84, 16.64)
        if b > 0 and z < 1:
            for w in range(3):
                yy = 980 + (w - 1) * (210 * v + 1) + 18 * sin(u + w)
                aa = b * (1 - z) * (1 if w == 1 else v)
                if aa > 0.01:
                    P = [(90 + i * 15, yy + (70 - 20 * v) * sin(i * 0.105 + w * 1.9 + u * 0.35)) for i in range(61)]
                    for i in range(60):
                        (x, y) = P[i]
                        t = atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])
                        for s in (-1, 1):
                            g = t + s * (1.45 + 0.22 * sin(i * 2.1 + u * 1.7 + 0))
                            h = (76 - 22 * ease(u, 10.02, 11.219999999999999)) * (1 - 0.25 * v) * (0.82 + 0.18 * sin(i * 3.7))
                            d.line('59d5ff', 4, (x, y), (x + h * 0.55 * cos(g), y + h * 0.55 * sin(g), x + h * cos(g + s * 0.15), y + h * sin(g + s * 0.15)), a=aa)
                            d.oval('1c6f96', x + h * cos(g + s * 0.15), y + h * sin(g + s * 0.15), 3.6, a=aa)
                    d.line('1c6f96', 14, *P, a=aa)
                    d.line('59d5ff', 9, *P, a=aa)
                    d.line('ffffff', 2.5, *[(x - 1, y - 2) for (x, y) in P], a=0.6 * aa)
            if v > 0:
                for w in range(4):
                    xx = 225 + w * 210
                    dy = 1100 * (1 - v)
                    P = [(xx + 44 * sin(i * 0.16 + w * 2 + u * 0.3), 690 + i * 14.5 + dy) for i in range(41)]
                    for i in range(40):
                        (x, y) = P[i]
                        t = atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])
                        for s in (-1, 1):
                            g = t + s * (1.45 + 0.22 * sin(i * 2.1 + u * 1.7 + 0))
                            h = 46 * (0.82 + 0.18 * sin(i * 3.7))
                            d.line('ffb45c', 4, (x, y), (x + h * 0.55 * cos(g), y + h * 0.55 * sin(g), x + h * cos(g + s * 0.15), y + h * sin(g + s * 0.15)), a=v * (1 - z))
                            d.oval('a35a16', x + h * cos(g + s * 0.15), y + h * sin(g + s * 0.15), 3.6, a=v * (1 - z))
                    d.line('a35a16', 14, *P, a=v * (1 - z))
                    d.line('ffb45c', 9, *P, a=v * (1 - z))
                    d.line('ffffff', 2.5, *[(x - 1, y - 2) for (x, y) in P], a=0.6 * (v * (1 - z)))
        if z > 0:
            g = ease(u, 18.18, 19.38) * (0.86 + 0.14 * sin(u * 3))
            W = 275 + 95 * g
            H = 210 - 52 * g
            g = ease(u, 18.18, 19.38) * (0.86 + 0.14 * sin(u * 3))
            W = 275 + 95 * g
            H = 215 - 55 * g
            d.shape('062029', (540 - W, 980 - H), (540, 980 - H + 34 * g, 540 + W, 980 - H), (540 + W + 26, 980, 540 + W, 980 + H), (540, 980 + H - 34 * g, 540 - W, 980 + H), (540 - W - 26, 980, 540 - W, 980 - H), a=z)
            d.shape('9be4ef/4fb0c5/2a8098', (550 - W, 990 - H), (540, 990 - H + 34 * g, 530 + W, 990 - H), (530 + W + 24, 980, 530 + W, 970 + H), (540, 970 + H - 34 * g, 550 - W, 970 + H), (550 - W - 24, 980, 550 - W, 990 - H), a=0.93 * z)
            for w in range(6):
                yy = 980 + (w - 2.5) * (H * 0.3)
                d.line('e2fbff', 6, *[(560 - W + i * (2 * W - 40) / 40, yy + (12 - 6 * g) * sin(i * 0.7 + w * 1.7)) for i in range(41)], a=0.75 * z)
            for w in range(9):
                xx = 540 + (w - 4) * W * 0.225
                d.line('ffb45c', 6, *[(xx + (12 - 5 * g) * sin(i * 0.8 + w), 1002 - H + i * (2 * H - 44) / 24 + 0) for i in range(25)], a=0.85 * z)
            for s in (-1, 1):
                x = 540 + s * (W + 44 + 8 * g)
                d.line('ffffff', 12, (x, 980), (x + s * 50 * g, 980), a=0.9 * g * z)
                d.shape('ffffff', (x + s * 46 * g, 952), (x + s * 46 * g, 1008), (x + s * (46 * g + 36), 980), a=0.9 * g * z)
