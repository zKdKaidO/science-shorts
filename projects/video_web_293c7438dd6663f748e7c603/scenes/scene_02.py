from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 11.68
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        yy = 805
        progress = t
        a = pi * 3 * t
        points = [(0.16, 142), (0.5, 58), (0.83, 142)]
        d.rect('062136', 80, 1002, 920, 244, a=0.87)
        for j in range(4):
            d.line('95aeb8', 2, (96, 1033 + j * 54), (986, 1033 + j * 54), a=0.23)
        for i in range(179):
            a = i / 180
            b = (i + 1) / 180
            x = 90 + i * 5
            y = 1068
            yy = 1068
            slope = 22
            for (v, h) in points:
                y = y + h * max(0, 1 - abs(v - a) * slope)
                yy = yy + h * max(0, 1 - abs(v - b) * slope)
            if a <= progress:
                d.line('89ffec', 6, (x, y), (x + 5, yy))
        d.line('ffda8d', 3, (90 + 895 * progress, 1004), (90 + 895 * progress, 1235))
        yy = 805
        a = pi * 3 * t
        if e < 0.93:
            with d.group(540 * e, 805 * e, s=1 - e):
                x1 = 540 - 153 * cos(a)
                x2 = 540 + 257 * cos(a)
                if sin(a) < 0:
                    with d.group(x2, yy, s=66 / 100):
                        d.oval('fc5830', 0, 0, 204, k=3, a=0.39)
                        d.oval('ff9b44/ff5428/ae2417', 0, 0, 100, k=2)
                        d.oval('ffa04b', -21, -19, 79, k=3, a=0.64)
                        for i in range(17):
                            a = 2.41 * i + 0.23 * u
                            d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
                    with d.group(x1, yy, s=112 / 100):
                        d.oval('ffad47', 0, 0, 204, k=3, a=0.39)
                        d.oval('ffffce/ffca63/f47b25', 0, 0, 100, k=2)
                        d.oval('ffffea', -21, -19, 79, k=3, a=0.64)
                        for i in range(17):
                            a = 2.41 * i + 0.23 * u
                            d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
                else:
                    with d.group(x1, yy, s=112 / 100):
                        d.oval('ffad47', 0, 0, 204, k=3, a=0.39)
                        d.oval('ffffce/ffca63/f47b25', 0, 0, 100, k=2)
                        d.oval('ffffea', -21, -19, 79, k=3, a=0.64)
                        for i in range(17):
                            a = 2.41 * i + 0.23 * u
                            d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
                    with d.group(x2, yy, s=66 / 100):
                        d.oval('fc5830', 0, 0, 204, k=3, a=0.39)
                        d.oval('ff9b44/ff5428/ae2417', 0, 0, 100, k=2)
                        d.oval('ffa04b', -21, -19, 79, k=3, a=0.64)
                        for i in range(17):
                            a = 2.41 * i + 0.23 * u
                            d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
        else:
            with d.group(540, 805, s=39 / 100):
                d.oval('ffad47', 0, 0, 204, k=3, a=0.39)
                d.oval('ffffce/ffca63/f47b25', 0, 0, 100, k=2)
                d.oval('ffffea', -21, -19, 79, k=3, a=0.64)
                for i in range(17):
                    a = 2.41 * i + 0.23 * u
                    d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
    blit(img, text('Kepler-16', BV_XBOLD, 46, (255, 220, 137)), 541, 627, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
