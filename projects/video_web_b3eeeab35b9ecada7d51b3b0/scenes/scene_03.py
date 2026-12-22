from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    E = [(86 * sin(-pi / 2 + pi * i / 24), 20 - 150 * cos(-pi / 2 + pi * i / 24)) for i in range(25)] + [(86 * sin(pi / 2 + pi * i / 24), 20 - 84 * cos(pi / 2 + pi * i / 24)) for i in range(1, 24)]
    F = [(x, -y) for (x, y) in E]
    SH = 'fbf1de/ecd3ab/b08654'
    a1 = ease(u, 0.4, 2.6)
    a2 = ease(u, 5.4, 6.6)
    ar = a1 * (1 - a2)
    b = ease(u, 6.2, 7.2)
    with vector_layer(img) as d:
        if u < 13.2:
            d.rect('4d321e/2b1b10', 0, 0, 1080, 1920)
            d.shape('ffe0a6', (0, 0), (420, 0), (1080, 1350), (1080, 1920), (760, 1920), (0, 380), a=0.09)
            d.shape('ffe0a6', (0, 0), (220, 0), (1080, 1700), (1080, 1920), (0, 200), a=0.06)
            if b < 1:
                with d.group(540, 1180, s=2.4 + 1.25 * a1 - 0.95 * a2):
                    d.rect('d9b37f/b98d59/7a5835', -420, 104, 840, 320, a=1 - b)
                    for j in range(8):
                        d.line('9c7046', 1.4, (-420, 116 + j * 26), (-140, 118 + j * 26, 140, 117 + j * 26, 420, 114 + j * 26), a=0.45 * (1 - b))
                    d.rect('4b4740/2c2925', -420, -420, 840, 524, a=0.92 * ar * (1 - b))
                    for r in range(6):
                        for c in range(7):
                            d.rect('6a645a/48443d', -440 + c * 140 + r % 2 * 70, -416 + r * 87, 132, 80, a=0.4 * ar * (1 - b))
                    d.oval('24140a', 34, 106, 112, 14, a=0.55 * (1 - b), k=3)
                    ea = (1 - b) * (1 - 0.6 * ar)
                    d.shape(SH, *E, a=ea, k=1)
                    d.oval('ffffff', -36, -38, 20, 42, a=0.32 * ea, k=3)
                    d.oval('5e3f24', 46, 24, 58, 100, a=0.22 * ea, k=3)
                    d.line('8a6440', 1.2, *E + [E[0]], a=0.6 * ea)
                    d.rect('bdb5a7/7e766a', -88, 20, 28, 84, a=ar * (1 - b), k=1)
                    d.rect('a49c8f/625b51', 60, 20, 28, 84, a=ar * (1 - b), k=1)
                    d.line('2c2925', 1, (-88, 62), (-60, 62), a=ar * (1 - b))
                    d.line('2c2925', 1, (60, 62), (88, 62), a=ar * (1 - b))
                    for j in range(11):
                        p0 = -pi / 2 + pi * j / 11 + 0.014
                        p1 = -pi / 2 + pi * (j + 1) / 11 - 0.014
                        pm = (p0 + p1) / 2
                        Q = [(86 * sin(p0), 20 - 150 * cos(p0)), (86 * sin(pm), 20 - 150 * cos(pm)), (86 * sin(p1), 20 - 150 * cos(p1)), (60 * sin(p1), 20 - 105 * cos(p1)), (60 * sin(p0), 20 - 105 * cos(p0))]
                        d.shape(['cdc5b6/958c7e', 'bdb5a7/887f72'][j % 2], *Q, a=ar * (1 - b), k=1)
                        d.shape('1c1814', *Q, a=ar * (1 - b) * 0.34 * j / 10)
                        d.line('fff0d0', 1, Q[0], Q[1], Q[2], a=ar * (1 - b) * 0.5 * (1 - j / 10))
                    d.line('f2d7a6', 1.6, *E[:25], a=(0.35 + 0.65 * a1) * (1 - 0.5 * a2) * (1 - b))
            if b > 0:
                px = 70 - 330 * ease(u, 6.2, 13.2)
                d.rect('d9b37f/b98d59/7a5835', 0, 1500, 1080, 420, a=b)
                for j in range(9):
                    d.line('9c7046', 2, (0, 1540 + j * 42), (360, 1546 + j * 42, 720, 1534 + j * 42, 1080, 1542 + j * 42), a=0.4 * b)
                d.shape('8c7a63/6a5a47', (-40, 1090), (1120, 1060), (1120, 1360), (-40, 1370), a=0.95 * b)
                for i in range(9):
                    d.oval('4f4234', px + 190 * i, 1160, 70, 46, a=0.5 * b, k=3)
                for i in range(8):
                    with d.group(px + 95 + 190 * i, 1302, s=0.88):
                        d.shape('e3cba3/c6a578/876240', *F, a=b, k=1)
                        d.line('7a5a3a', 1.2, *F + [F[0]], a=0.5 * b)
                for i in range(8):
                    d.oval('a08d76/7a6955', px + 95 + 190 * i, 1430, 90, 62, a=b)
                for i in range(8):
                    with d.group(px + 190 * i, 1326, s=0.95):
                        d.shape(SH, *F, a=b, k=1)
                        d.oval('ffffff', -34, -50, 18, 34, a=0.3 * b, k=3)
                        d.oval('5e3f24', 44, -10, 54, 90, a=0.2 * b, k=3)
                        d.line('8a6440', 1.2, *F + [F[0]], a=0.55 * b)
                for i in range(8):
                    d.oval('c4b097/9c886e/715f4b', px + 190 * i, 1462, 96, 72, a=b)
                d.rect('b9a58b/8d7a60', 0, 1462, 1080, 70, a=b)
                for i in range(8):
                    d.line('6d5c48', 3, (px + 95 + 190 * i, 1426), (px + 95 + 190 * i, 1532), a=0.5 * b)
                d.oval('1e1209', 540, 1538, 640, 18, a=0.5 * b, k=3)
                ov = ease(u, 7.2, 8.0) * (1 - ease(u, 10.0, 11.0))
                d.line('f2d7a6', 3, *[(px + 380 + 0.95 * 1.08 * 86 * sin(pi / 2 + pi * k / 24), 1326 + 0.95 * (-20 + 1.08 * 84 * cos(pi / 2 + pi * k / 24))) for k in range(25)], a=ov * b)
                d.rect('120a05', 0, 0, 1080, 1920, a=0.22 * ease(u, 10.6, 13.0))
        else:
            d.rect('2e1f13/170e08', 0, 0, 1080, 1920)
            d.shape('ffd99a', (0, 0), (300, 0), (540, 900), (540, 1920), (0, 1920), a=0.06)
            p = min(1, max(0, (u - 13.4) / 4.9))
            yp = 994 - 230 * (1 - p)
            d.rect('3a2a1c/24180e', 40, 1309, 460, 420)
            d.rect('9aa0a6/4d535a', 62, 640, 20, 670, k=1)
            d.rect('9aa0a6/4d535a', 458, 640, 20, 670, k=1)
            d.rect('aab0b6/5f666d', 50, 624, 440, 30)
            d.rect('b9bec3/6b7279', 262, 654, 16, yp - 36 - 654, k=1)
            d.rect('c4c9ce/8a9198/5a6068', 90, yp - 36, 360, 36)
            d.line('e6ebef', 2, (92, yp - 35), (448, yp - 35), a=0.7)
            d.rect('c4c9ce/8a9198/5a6068', 90, 1275, 360, 34)
            d.line('e6ebef', 2, (92, 1276), (448, 1276), a=0.6)
            d.oval('0c0703', 270, 1278, 96, 10, a=0.6, k=3)
            with d.group(270, 1150, s=1.2):
                d.shape(SH, *E, k=1)
                d.oval('ffffff', -36, -38, 20, 42, a=0.32, k=3)
                d.oval('5e3f24', 46, 24, 58, 100, a=0.22, k=3)
                d.line('8a6440', 1.2, *E + [E[0]], a=0.6)
            d.oval('1a120c', 270, yp + 6, 80, 14, a=0.35 * p, k=3)
            for k in range(6):
                tk = 13.4 + k * 0.98
                if u > tk:
                    d.line('f2d7a6', 3, (480, 994 - 230 * (1 - (tk - 13.4) / 4.9)), (508, 994 - 230 * (1 - (tk - 13.4) / 4.9)), a=0.8)
            if p > 0.96:
                d.oval('fff1c8', 270, 994, 26, 5, a=0.6 * (p - 0.96) / 0.04, k=3)
            d.rect('6f4d30/3e2818', 560, 1275, 520, 645)
            for j in range(8):
                d.line('5a3c24', 2, (560, 1320 + j * 70), (760, 1326 + j * 70, 900, 1314 + j * 70, 1080, 1322 + j * 70), a=0.6)
            d.line('a37a50', 3, (560, 1276), (1080, 1276), a=0.8)
            tr = 15.22
            ti = 15.98
            f = min(1, max(0, (u - tr) / (ti - tr)))
            y0 = 770
            yf = 1144
            yc = y0 + (yf - y0) * f * f
            d.oval('0c0703', 810, 1280, 50 + 60 * f, 8 + 4 * f, a=0.15 + 0.5 * f, k=3)
            for k in range(1, 4):
                if u > tr + (ti - tr) * k / 4:
                    with d.group(810, y0 + (yf - y0) * (k / 4) * (k / 4), s=1.2):
                        d.line('f2d7a6', 1.5, *E + [E[0]], a=0.35)
            if 0 < f < 1:
                for k in range(3):
                    d.line('f2d7a6', 2, (770 + 40 * k, yc - 170), (770 + 40 * k, yc - 170 - 140 * f), a=0.5)
            g = ease(u, tr, tr + 0.18)
            for sg in (-1, 1):
                d.line('7d848b', 6, (810 + sg * (115 + 34 * g), y0 - 20), (810 + sg * (115 + 34 * g), 620), a=1 - 0.6 * g)
                d.rect('9aa0a6/5d6369', 810 + sg * (115 + 34 * g) - 8, y0 - 22, 16, 44, a=1 - 0.6 * g)
            with d.group(810, yc, s=1.2):
                d.shape(SH, *E, k=1)
                d.oval('ffffff', -36, -38, 20, 42, a=0.32, k=3)
                d.oval('5e3f24', 46, 24, 58, 100, a=0.22, k=3)
                d.line('8a6440', 1.2, *E + [E[0]], a=0.6)
            if u >= ti:
                d.line('fff1c8', 2, (760, 1275), (860, 1275), a=0.6)
            d.line('f2d7a6', 3, (540, 640), (540, 1700), a=0.7)
