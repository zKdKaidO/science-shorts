from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    shift = ease(u, 9.31, 10.13)
    cool = ease(u, 1.19, 10.88)
    sweep = ease(u, 11.83, 12.9)
    with vector_layer(img) as d:
        d.rect('030B18/11192A/090E19', 0, 0, 1080, 1920)
        d.oval('274568', 81, 700, 788, 979, k=3, a=0.58)
        for n in range(88):
            x = (n * 391 + 71) % 1085
            y = (n * 83 + 291) % 1841
            d.oval('C5DBF2', x, y, 1 + n % 3, a=0.31 + 0.22 * sin(x + 0.3 * u))
        for side in [-1, 1]:
            with d.group(519 + side * 217 - 1138 * sweep, 1089 + 227 * shift):
                d.rect('122439/482E32/B96839', -193, -385, 386, 432)
                for row in range(9):
                    for col in range(7):
                        x = -158 + 48.6 * col + 24.3 * (row % 2)
                        y = -25 - row * 42.1
                        if side < 0 or (col + 2 * (row % 2)) % 3 != 1:
                            cold = cool * ease(-y, 66, 350)
                            if side < 0:
                                cold = cold * 0.37
                            d.oval('FFD196/BB683B/5F403B', x, y, 24.3)
                            d.oval('BFE2FA/5294DE/1E3868', x, y, 24.3, a=cold)
                            d.oval('FFF7DA', x - 8, y - 8, 11, 6, a=0.38)
                            if col == 3 or (side < 0 and col % 2 == 1):
                                t = (0.48 * u - 0.08 * row) % 1
                                if side < 0 or row < 4:
                                    d.oval('FFF09E', x, y, 20, k=3, a=sin(pi * t) * ease(u, 5.54, 7.43))
                for n in range(7):
                    t = (u * 0.43 + 0.14 * n) % 1
                    x = -152 + n * 50
                    y = -406 - t * 242
                    d.line('FFC785', 5, (x, y), (x - 45, y - 25, x + 40, y - 54, x, y - 86), a=0.92 * sin(pi * t) * (1 - 0.55 * cool))
                    d.shape('FFE4B2', (x, y - 97), (x - 10, y - 79), (x + 12, y - 83), a=0.92 * sin(pi * t) * (1 - 0.55 * cool))
                d.line('FFC17C', 6, (-193, 33), (193, 33))
        if sweep > 0:
            with d.group(519 + 1115 * (1 - sweep), 1039, s=0.55 + 0.48 * ease(u, 13.48, 17.81)):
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
                for n in range(17):
                    a = n * 2.41
                    m = 45 + 213 * ease(u, 12.68, 16.56)
                    d.line('F9E6BA', 3, (17 * cos(a), 17 * sin(a)), (m * cos(a), m * sin(a)), a=0.46 * (1 - ease(u, 15.41, 16.98)))
                d.oval('F9E6BA', 0, 0, 42, k=3, a=0.85)
    if u > 2.43 and u < 9.31:
        blit(img, text('Chặt', BV_XBOLD, 47, (251, 206, 162)), 302, 326 + 372 * shift)
        blit(img, text('Tơi', BV_XBOLD, 47, (177, 221, 252)), 736, 326 + 372 * shift)
