from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    zoom = ease(u, 4.51, 6.38)
    slide = ease(u, 10.45, 11.04)
    light = ease(u, 7.9, 8.98) * (1 - ease(u, 12.45, 15.44))
    yy = 1023 - 345 * slide
    half = 368 * 222 / 6400
    rad = 257 + (half - 257) * zoom
    wide = 368 * ease(u, 5.94, 7.93)
    with vector_layer(img) as d:
        d.rect('030B18/11192A/090E19', 0, 0, 1080, 1920)
        d.oval('274568', 81, 700, 788, 979, k=3, a=0.58)
        for n in range(88):
            x = (n * 391 + 71) % 1085
            y = (n * 83 + 291) % 1841
            d.oval('C5DBF2', x, y, 1 + n % 3, a=0.31 + 0.22 * sin(x + 0.3 * u))
        d.rect('746F74/474859/191D30', 0, 0, 1080, 1920, a=0.91 * light)
        d.rect('C7C2C5', 0, 0, 1080, 1920, k=4, a=0.35 * light)
        if zoom < 1:
            with d.group(519, yy, s=rad / 101):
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
        if zoom > 0.59:
            with d.group(519, yy, s=ease(zoom, 0.59, 1)):
                for n in range(27):
                    a = tau * n / 27
                    dist = 215 + 11 * sin(n * 28)
                    d.oval('156EE7', cos(a) * dist, sin(a) * dist, 159 + 28 * sin(n * 13), 136 + 24 * sin(n * 12), k=3, a=0.67)
                d.oval('007AFE/1467D6', 0, 0, 292, 278, k=3, a=0.96)
                d.oval('3EDAFF', -28, 18, 264, 257, k=3, a=0.75)
                for n in range(23):
                    a = tau * n / 23
                    d.oval('90DFFF', cos(a) * (131 + 74 * sin(22 * n)), sin(a) * (131 + 74 * sin(22 * n)), 32 + 21 * sin(n), k=3, a=0.23)
                d.oval('F7F1D1', 0, 0, 12.8)
                d.oval('0F2443/849DBE', 0, 0, 10)
        if light > 0:
            d.rect('7B7984/474855/191D30', 0, 0, 1080, 1920, a=light)
            d.rect('D9CECE', 0, 0, 1080, 1920, k=4, a=0.45 * light)
            for n in range(61):
                x = n * 327 % 1080
                y = n * 237 % 1900
                r = 17 + 12 * cos(n)
                d.oval('AAA9AD/464559', x, y, r, a=0.47 * light)
                d.oval('292832/83818C', x, y + 2, 0.88 * r, a=0.78 * light)
            d.oval('FEF0C9', 519, yy, 77, k=3, a=light)
            d.oval('0E1C2B', 519, yy, half, a=light)
        d.oval('080F1E', 519, 443 + 898 * slide, 904, 457, k=3, a=0.81)
        if u > 1.45:
            for side in [-1, 1]:
                x = 519 + side * rad
                h = 71 - 51 * zoom
                d.line('112036', 15, (x, yy - h), (x, yy + h), a=ease(u, 1.45, 2.71))
                d.line('112036', 10, (x, yy), (x - side * rad * ease(u, 2.45, 3.68), yy))
                d.line('FFE3A2', 6, (x, yy - h), (x, yy + h), a=ease(u, 1.45, 2.71))
                d.line('FFE3A2', 4, (x, yy), (x - side * rad * ease(u, 2.45, 3.68), yy))
                if wide > 0:
                    x = 519 + side * wide
                    d.line('CCF8FF', 7, (x, yy - 58), (x, yy + 58), a=1 - light)
                    d.line('CCF8FF', 4, (x, yy), (519 + side * 26, yy), a=1 - light)
        if zoom > 0.97:
            d.line('FFE1A0', 4, (519, yy - 23), (441, yy - 119), (320, yy - 119))
            d.rect('0F1D30', 146, yy - 212, 306, 91, a=0.87)
        if u > 7.07 and u < 8.51 or u > 13.57:
            d.rect('0A243B', 343, yy + 181, 352, 100, a=0.93)
        if u > 2.85 and u < 4.75:
            d.rect('0A243B', 361, 1361, 316, 102, a=0.95)
    if u > 2.85 and u < 4.75:
        blit(img, text('222 m', BV_XBOLD, 56, (255, 231, 175)), 519, 1411)
    if zoom > 0.97:
        blit(img, text('222 m', BV_XBOLD, 50, (255, 231, 175)), 299, yy - 167)
    if u > 7.07 and u < 8.51 or u > 13.57:
        blit(img, text('≈ 6,4 km', BV_XBOLD, 53, (177, 235, 255)), 519, yy + 230)
