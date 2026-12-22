from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 8.2
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        v = ease(t, 0.28, 0.54)
        if v < 0.999:
            d.oval('9785dd', 540, 909, 473, 227)
            d.oval('10182a', 540, 909, 468, 222)
            d.oval('ecba77', 540 - 462 * cos(tau * ease(t, 0, 0.39)), 909 - 222 * sin(tau * ease(t, 0, 0.39)), 34)
            with d.group(540, 909, s=0.41):
                with d.group(-179, 0, s=111 / 100):
                    d.oval('ffad47', 0, 0, 204, k=3, a=0.39)
                    d.oval('ffffce/ffca63/f47b25', 0, 0, 100, k=2)
                    d.oval('ffffea', -21, -19, 79, k=3, a=0.64)
                    for i in range(17):
                        a = 2.41 * i + 0.23 * u
                        d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
                with d.group(229, 0, s=71 / 100):
                    d.oval('fc5830', 0, 0, 204, k=3, a=0.39)
                    d.oval('ff9b44/ff5428/ae2417', 0, 0, 100, k=2)
                    d.oval('ffa04b', -21, -19, 79, k=3, a=0.64)
                    for i in range(17):
                        a = 2.41 * i + 0.23 * u
                        d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
        if v > 0.001:
            d.rect('191433/af506a/fd9d56', 0, 547, 1080, 761, a=v)
            y = 736 + 457 * ease(t, 0.44, 1)
            with d.group(375, y, s=131 / 100):
                d.oval('ffad47', 0, 0, 204, k=3, a=0.39)
                d.oval('ffffce/ffca63/f47b25', 0, 0, 100, k=2)
                d.oval('ffffea', -21, -19, 79, k=3, a=0.64)
                for i in range(17):
                    a = 2.41 * i + 0.23 * u
                    d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
            with d.group(730, y + 57, s=85 / 100):
                d.oval('fc5830', 0, 0, 204, k=3, a=0.39)
                d.oval('ff9b44/ff5428/ae2417', 0, 0, 100, k=2)
                d.oval('ffa04b', -21, -19, 79, k=3, a=0.64)
                for i in range(17):
                    a = 2.41 * i + 0.23 * u
                    d.oval('9c360f', (14 + 4 * i) * cos(a), (14 + 4 * i) * sin(a), 6 + i % 4, 4, a=0.18)
            d.shape('372143/100e22', (0, 1030), (160, 1087), (350, 1051), (473, 1100), (727, 1062), (913, 1112), (1080, 995), (1080, 1310), (0, 1310))
    blit(img, text('229 ngày', BV_XBOLD, 53, (255, 241, 207)), 540, 1208, 1 - v)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
