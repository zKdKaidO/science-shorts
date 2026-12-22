from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 7.66
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        yy = 913
        a = 0.8 + 3 * pi * (t - 0.165)
        d.oval('7966bc', 540, 913, 467, 264, a=e)
        d.oval('10192c', 540, 913, 462, 258, a=e)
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
        x = 59 + 960 * ease(t, 0.61, 1)
        d.oval('70558d', x, 913, 31, a=e)
        d.oval('150e26', x, 913, 29, a=e)
        d.oval('2e2d4a', x - 6, 904, 13, k=3, a=e)
    blit(img, text('Quỹ đạo chung', BV_XBOLD, 41, (199, 187, 253)), 540, 1232, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
