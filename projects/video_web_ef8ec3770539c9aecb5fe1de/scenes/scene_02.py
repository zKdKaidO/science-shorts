from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    p = ease(u, 0, 2.25)
    f = ease(u, 2.06, 2.54)
    pan = ease(u, 4.03, 5.36)
    with vector_layer(img) as d:
        d.rect('030B18/11192A/090E19', 0, 0, 1080, 1920)
        d.oval('274568', 81, 700, 788, 979, k=3, a=0.58)
        for n in range(88):
            x = (n * 391 + 71) % 1085
            y = (n * 83 + 291) % 1841
            d.oval('C5DBF2', x, y, 1 + n % 3, a=0.31 + 0.22 * sin(x + 0.3 * u))
        with d.group(-1290 * pan, 0):
            d.oval('9B9DA5/453F47/242536', 557, 2347, 1375, 1468, k=1)
            d.oval('B0ABA1', -12, 962, 825, 166, k=3, a=0.38)
            d.rect('282B3B', 0, 1064, 1080, 856, k=4, a=0.64)
            for n in range(22):
                x = (n * 187 + 51) % 1096
                y = 968 + n * 107 % 203 + 38 * cos(n)
                r = 29 + 18 * cos(74 * n)
                d.oval('918B85/33313C', x, y, r * 1.52, r * 0.46, a=0.65)
                d.oval('3C3941/787A88', x, y, r * 1.21, r * 0.36)
            if u < 2.15:
                b = min(1, u / 2.12)
                with d.group(81 + 426 * b, 142 + 705 * b, r=b * 2.2):
                    d.shape('E8DAC9/847E7A/323340', (-52, -38), (9, -74), (71, -25), (53, 34), (5, 61), (-46, 38))
                    d.shape('504A50', (-37, 5), (71, -25), (53, 34), (5, 61))
                    d.shape('BFB7A9', (-52, -38), (9, -74), (27, -26))
                    d.oval('4A4446', 5, -24, 21, 13)
            d.oval('ECE9D9', 508, 891, 3 + 137 * f, 3 + 35 * f, a=f)
            d.oval('1C1A23', 508, 889, 2 + 113 * f, 1 + 24 * f, a=f)
            d.oval('FFF4CC', 508, 850, 321, 277, a=f * (1 - ease(u, 2.41, 3.2)), k=3)
            for n in range(85):
                a = (u - 2.1 - n % 7 * 0.041) / (0.93 + 1.72 * (n % 13) / 13)
                if 0 < a < 1:
                    x = 506 + (1 if n % 2 else -1) * (188 + n * 17 % 443) * a
                    y = 881 + (x - 508) ** 2 * 0.00046 - (466 + n * 27 % 1329) * a * (1 - a)
                    d.oval('E9DDC8/6E6B6B', x, y, 3 + n % 6, 3 + n % 8)
            d.oval('141B2A', 527, 1344, 695, 212, k=3, a=0.91)
        with d.group(519 + 1755 * (1 - pan), 808 + 184 * ease(u, 5.75, 6.72)):
            d.rect('242734/434551/212434', -938, -1190, 1876, 2380)
            d.oval('A5A4A1', -338, -404, 753, k=3, a=0.62)
            d.rect('A5A0A3', -938, -1190, 1876, 2380, k=4, a=0.52)
            for n in range(78):
                x = (n * 391 + 43) % 1362 - 681
                y = (n * 277 + 139) % 1784 - 892
                r = 7 + 23 * (0.5 + 0.5 * sin(5 * n)) ** 4
                if x * x + y * y > 12400:
                    d.oval('9A9EAA/343542', x, y, r * 1.26, r * 1.19, a=0.76)
                    d.oval('1B1E2A/8E8F93', x - 1, y + 2, r, r * 0.92, a=0.97)
            d.oval('E6DCCD', 0, 0, 404, 383, k=3, a=0.84)
            for n in range(82):
                a = n * 2.4
                co = cos(a)
                si = sin(a)
                h = 142 + 290 * (0.53 + 0.47 * sin(23 * n)) ** 1.88
                w = 7 + 12 * (0.5 + 0.5 * cos(7 * n))
                d.shape('F3EBDD', (co * 78 + si * w, si * 78 - co * w), (co * h + 12 * cos(h), si * h - 12 * sin(h)), (co * 78 - si * w, si * 78 + co * w), a=0.12 + 0.16 * (0.5 + 0.5 * sin(n * 487)))
            d.oval('FFF5D8', 0, 0, 200, k=3)
            d.oval('EBE7DA/7D8088/424055', 0, 0, 103, 100, k=1)
            d.oval('282938/75757A/EBE3D4', 0, 0, 90, 88, k=1)
            d.oval('131823/353747', -14, 1, 73, 81)
            d.oval('1B1C28', -5, 0, 61, 59, k=3)
            for n in range(48):
                a = tau * n / 48
                h = 95 + 5 * sin(n * 14)
                d.oval('F5EADB/7D787D', cos(a) * h, sin(a) * h, 4 + 3 * cos(n * 7), a=0.76)
            r = 135 + 239 * ease(u, 6.48, 8.83)
            for side in [-1, 1]:
                x = side * r
                d.line('FFDB7A', 8, (x, -82), (x, 83))
                d.oval('FFE492', x, 0, 12)
                d.line('FFDB7A', 4, (x, 0), (x - side * (r - 104), 0))
        if pan > 0.12:
            d.oval('081424', 505, 1350 - 907 * ease(u, 5.88, 6.67), 766, 346, k=3, a=0.83 * pan)
