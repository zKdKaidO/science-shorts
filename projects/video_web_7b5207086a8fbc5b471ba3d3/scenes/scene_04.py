from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('24414f/173342/0d2230', 0, 0, 1080, 1920)
        d.oval('6fb9d6', 540, 330, 620, a=0.25, k=3)
        S = [(x, 522 - 34 + 64 * (cos((x - 375) / 92 * pi / 2) if abs(x - 375) < 92 else 0) + 58 * (cos((x - 700) / 84 * pi / 2) if abs(x - 700) < 84 else 0)) for x in [i * 12 for i in range(91)]]
        d.shape('f3bd97/c9806a/7a3f45', *S, (1080, 1920), (0, 1920))
        d.line('ffe1c4', 9, *S, a=0.95)
        d.line('d98f6d', 5, *[(x, y + 26) for (x, y) in S], a=0.55)
        d.shape('d58d5f/b96f55', *[(x, y + 34) for (x, y) in S], (1080, 800), (0, 800), a=0.0)
        for i in range(40):
            d.oval('ffd9a6', i * 131.7 % 1080, 690 + i * 61.3 % 190, 26 + i % 4 * 7, 18 + i % 3 * 5, a=0.2)
            d.oval('fff0cf', i * 131.7 % 1080 - 6, 685 + i * 61.3 % 190, 13, 8, a=0.14)
        for i in range(7):
            d.line('8e4048', 10, *[(j * 60, 905 + i * 150 + 9 * sin(j * 0.8 + i)) for j in range(19)], a=0.18)
        pp = 5 * 1 * max(0, sin(u * 7.2)) ** 3
        d.line('5e1c26', 118 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
        d.line('e0574f', 102 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
        d.line('a3222e', 80 + 2 * pp, *[(j * 60, 1010 + 10 * sin(j * 0.35)) for j in range(19)])
        d.line('c93a40', 40, *[(j * 60, 1010 - 8 + 10 * sin(j * 0.35)) for j in range(19)], a=0.7)
        for i in range(22):
            x = (i * 97.3 + u * (150 + i % 4 * 26) + 30 * sin(u * 7.2)) % 1160 - 40
            y = 1010 + 10 * sin(x / 60 * 0.35) + i * 37 % 62 - 31
            d.oval('ff9a8c', x, y, 13, 8, a=0.75)
            d.oval('8c1822', x + 1, y + 1, 6, 3.4, a=0.6)
        q = ease(u, 5.42, 8.58)
        e = ease(u, 5.819999999999999, 8.38)
        for i in range(16):
            d.rect('0a0f16', 0, 572 + i * 18, 1080, 1400, a=0.036 * (1 - ease(u, 8.28, 9.08)))
        kk = 1 - ease(u, 5.119999999999999, 5.619999999999999)
        f = u * 1.15 % 1
        y = 492 - 64 * f
        if kk * (1 - f * f) > 0.01:
            d.oval('ffd84a', 375, y, 90, 70, a=0.35 * (kk * (1 - f * f)), k=3)
            for i in range(3):
                d.line('14202a', 25 - 3 * i, *[(375 + j * 10.2, y - -1 * (i * 24 + 0.0016 * (j * 10.2) ** 2)) for j in range(-8, 9)], a=0.42 * (kk * (1 - f * f)) * (1 - 0.26 * i))
                d.line('ffd84a', 15 - 3 * i, *[(375 + j * 10.2, y - -1 * (i * 24 + 0.0016 * (j * 10.2) ** 2)) for j in range(-8, 9)], a=kk * (1 - f * f) * (1 - 0.26 * i))
        y = 492 - 64 * f
        if kk * (1 - f * f) > 0.01:
            d.oval('ffd84a', 700, y, 90, 70, a=0.35 * (kk * (1 - f * f)), k=3)
            for i in range(3):
                d.line('14202a', 25 - 3 * i, *[(700 + j * 10.2, y - -1 * (i * 24 + 0.0016 * (j * 10.2) ** 2)) for j in range(-8, 9)], a=0.42 * (kk * (1 - f * f)) * (1 - 0.26 * i))
                d.line('ffd84a', 15 - 3 * i, *[(700 + j * 10.2, y - -1 * (i * 24 + 0.0016 * (j * 10.2) ** 2)) for j in range(-8, 9)], a=kk * (1 - f * f) * (1 - 0.26 * i))
        y = 474 + 40 * f
        if kk * (1 - f) * 0.9 > 0.01:
            d.oval('59d5ff', 540, y, 187, 70, a=0.35 * (kk * (1 - f) * 0.9), k=3)
            for i in range(2):
                d.line('14202a', 25 - 3 * i, *[(540 + j * 21.2, y - 1 * (i * 24 + 0.0016 * (j * 21.2) ** 2)) for j in range(-8, 9)], a=0.42 * (kk * (1 - f) * 0.9) * (1 - 0.26 * i))
                d.line('59d5ff', 15 - 3 * i, *[(540 + j * 21.2, y - 1 * (i * 24 + 0.0016 * (j * 21.2) ** 2)) for j in range(-8, 9)], a=kk * (1 - f) * 0.9 * (1 - 0.26 * i))
        G = [p for p in S if 294 <= p[0] <= 786]
        if q > 0:
            n = min(21, max(2, int(21 * q) + 1))
            H = [G[i] for i in range(21)][:n]
            d.shape('a9f0ff/4fc3dd', (294, 470), (H[n - 1][0], 470), *[(H[n - 1 - i][0], H[n - 1 - i][1] + 4) for i in range(21) if i < n], a=0.88)
            H = [G[len(G) - 1 - i] for i in range(21)][:n]
            d.shape('a9f0ff/4fc3dd', (786, 470), (H[n - 1][0], 470), *[(H[n - 1 - i][0], H[n - 1 - i][1] + 4) for i in range(21) if i < n], a=0.88)
            d.line('ffffff', 5, (304, 482), (304 + 472 * q, 482), a=0.55)
            d.oval('d9fbff', 278, 486, 34 * q, 26 * q, a=0.75)
            d.oval('d9fbff', 802, 486, 34 * q, 26 * q, a=0.75)
        P = [(375 + 90 * cos(i * tau / 40) + 150 * e * e * -1, 483 + (68 if sin(i * tau / 40) > 0 else 9) * sin(i * tau / 40)) for i in range(41)]
        d.shape('f4fcff/9cc6d8', *P, a=0.85 * (1 - e))
        d.line('27404c', 12, *P, a=0.5 * (1 - e))
        d.line('ffffff', 7, *P, a=1 - e)
        d.oval('ffffff', 341 + 150 * e * e * -1, 494, 17, 7, a=0.9 * (1 - e))
        P = [(700 + 82 * cos(i * tau / 40) + 150 * e * e * 1, 483 + (62 if sin(i * tau / 40) > 0 else 9) * sin(i * tau / 40)) for i in range(41)]
        d.shape('f4fcff/9cc6d8', *P, a=0.85 * (1 - e))
        d.line('27404c', 12, *P, a=0.5 * (1 - e))
        d.line('ffffff', 7, *P, a=1 - e)
        d.oval('ffffff', 666 + 150 * e * e * 1, 494, 17, 7, a=0.9 * (1 - e))
        with d.group(540, 470, r=0, s=1):
            d.oval('000000', 0, -120, 330, 230, a=0.3 * 1, k=3)
            d.line('1a2229', 46, (0, -420), (10, -560, -60, -700), a=1)
            d.line('3d4a54', 30, (-4, -420), (6, -560, -64, -700), a=1)
            d.shape('3b444b', (-96, -430), (96, -430), (128, -330, 122, -240), (170, -190, 236, -150, 246, -70), (246, 0), (-246, 0), (-246, -70), (-236, -150, -170, -190, -122, -240), (-128, -330, -96, -430), a=1)
            d.shape('b9b4a6/f8f5ec/a9a395', (-88, -423), (88, -423), (119, -330, 113, -236), (160, -184, 227, -146, 237, -68), (237, -34), (-237, -34), (-237, -68), (-227, -146, -160, -184, -113, -236), (-119, -330, -88, -423), a=1, k=1)
            d.shape('ffffff', (-60, -410), (-40, -410), (-74, -330, -66, -236), (-100, -180, -180, -150, -196, -70), (-214, -70), (-200, -150, -120, -190, -92, -236), (-98, -330, -60, -410), a=0.55 * 1)
            d.shape('55626b/2c363e', (-243, -38), (243, -38), (243, -2), (-243, -2), a=1)
            d.shape('7fb7cf/3e7b97', (-218, -14), (218, -14), (218, 0), (-218, 0), a=1)
            for i in range(24):
                d.rect('0f2732', -214 + i * 18, -13, 3, 12, a=0.6 * 1)
            for i in range(5):
                d.line('8b8577', 5, (-64, -392 + i * 22), (64, -392 + i * 22), a=0.5 * 1)
            d.oval('4fd0ff', 0, -196, 9, a=1)
            d.oval('4fd0ff', 0, -196, 26, a=0.5 * 1, k=3)
        for i in range(18):
            s = 1 if i % 2 else -1
            t = (u * 0.8 + i / 18) % 1
            d.oval('ffffff', 540 + s * (250 + 190 * t), 476 - 190 * t + 16 * sin(i * 4 + u * 3), (5 + i % 4 * 3) * (1 - 0.4 * t), a=0.9 * (1 - t) * ease(q, 0.1, 0.4) * (1 - ease(u, 8.68, 9.280000000000001)))
        y = 500 + 448 * min(1, max(0, (u - 8.68) / 1.7))
        if ease(u, 8.629999999999999, 8.83) * (1 - ease(u, 10.33, 10.58)) > 0.01:
            d.oval('59d5ff', 540, y, 187, 70, a=0.35 * (ease(u, 8.629999999999999, 8.83) * (1 - ease(u, 10.33, 10.58))), k=3)
            for i in range(3):
                d.line('14202a', 25 - 3 * i, *[(540 + j * 21.2, y - 1 * (i * 24 + 0.0016 * (j * 21.2) ** 2)) for j in range(-8, 9)], a=0.42 * (ease(u, 8.629999999999999, 8.83) * (1 - ease(u, 10.33, 10.58))) * (1 - 0.26 * i))
                d.line('59d5ff', 15 - 3 * i, *[(540 + j * 21.2, y - 1 * (i * 24 + 0.0016 * (j * 21.2) ** 2)) for j in range(-8, 9)], a=ease(u, 8.629999999999999, 8.83) * (1 - ease(u, 10.33, 10.58)) * (1 - 0.26 * i))
        k = ease(u, 10.28, 10.48) * (1 - ease(u, 11.08, 11.68))
        d.line('ffffff', 10, *[(320 + i * 22, 952 + 4 * sin(i * 0.35)) for i in range(21)], a=0.7 * k)
        y = 948 - 452 * min(1, max(0, (u - 10.48) / 1.9))
        if 0.62 * ease(u, 10.48, 10.68) * (1 - ease(u, 12.28, 12.53)) > 0.01:
            d.oval('ffd84a', 540, y, 116, 70, a=0.35 * (0.62 * ease(u, 10.48, 10.68) * (1 - ease(u, 12.28, 12.53))), k=3)
            for i in range(2):
                d.line('14202a', 25 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.42 * (0.62 * ease(u, 10.48, 10.68) * (1 - ease(u, 12.28, 12.53))) * (1 - 0.26 * i))
                d.line('ffd84a', 15 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.62 * ease(u, 10.48, 10.68) * (1 - ease(u, 12.28, 12.53)) * (1 - 0.26 * i))
        y = 948 - 452 * min(1, max(0, (u - 12.23) / 1.9))
        if 0.62 * ease(u, 12.23, 12.43) * (1 - ease(u, 14.03, 14.28)) > 0.01:
            d.oval('ffd84a', 540, y, 116, 70, a=0.35 * (0.62 * ease(u, 12.23, 12.43) * (1 - ease(u, 14.03, 14.28))), k=3)
            for i in range(2):
                d.line('14202a', 25 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.42 * (0.62 * ease(u, 12.23, 12.43) * (1 - ease(u, 14.03, 14.28))) * (1 - 0.26 * i))
                d.line('ffd84a', 15 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.62 * ease(u, 12.23, 12.43) * (1 - ease(u, 14.03, 14.28)) * (1 - 0.26 * i))
        y = 948 - 452 * min(1, max(0, (u - 13.98) / 1.9))
        if 0.62 * ease(u, 13.98, 14.18) * (1 - ease(u, 15.78, 16.03)) > 0.01:
            d.oval('ffd84a', 540, y, 116, 70, a=0.35 * (0.62 * ease(u, 13.98, 14.18) * (1 - ease(u, 15.78, 16.03))), k=3)
            for i in range(2):
                d.line('14202a', 25 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.42 * (0.62 * ease(u, 13.98, 14.18) * (1 - ease(u, 15.78, 16.03))) * (1 - 0.26 * i))
                d.line('ffd84a', 15 - 3 * i, *[(540 + j * 13.1, y - -1 * (i * 24 + 0.0016 * (j * 13.1) ** 2)) for j in range(-8, 9)], a=0.62 * ease(u, 13.98, 14.18) * (1 - ease(u, 15.78, 16.03)) * (1 - 0.26 * i))
        k = ease(u, 11.92, 12.42)
        d.oval('ffd84a', 540, 466, 260, 30, a=0.75 * k, k=3)
