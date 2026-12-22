from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    pan = ease(u, 9.64, 10.22)
    with vector_layer(img) as d:
        d.rect('061929/0A3845/10273C', 0, 0, 1080, 1920)
        d.oval('41737E', 288, 911, 763, 1088, k=3, a=0.59)
        d.rect('6C9A9F', 0, 0, 1080, 1920, k=4, a=0.16)
        for n in range(46):
            xx = (319 * n + 18 * u) % 1217 - 63
            yy = n * 151 % 1922
            d.line('87BBBD', 2, (xx, yy), (xx + 41, yy + 8, xx + 54, yy - 11, xx + 81, yy), a=0.13)
        with d.group(398, 1247 - 308 * pan, r=0.32, s=1.14 - 0.22 * pan):
            for n in range(32):
                x = n * 233 % 736 - 368
                y = (87 * n - 149 * u) % 957 - 648
                side = 1 if x >= 0 else -1
                x = x + side * 134 * max(0, 1 - abs(x) / 335) * (1 - ease(abs(y), 70, 325))
                d.line('AAEAF3', 4, (x, y), (x, y + 71), a=0.8 * (1 - ease(u, 5.44, 7.94)))
            visible = ease(u, 10.19, 14.18)
            for n in range(8):
                side = -1 if n % 2 else 1
                age = (u + 16 - n * 1.42) % 11.36
                x = side * (96 + 18 * sin(age * 0.5))
                y = -104 - 89 * age
                a = side * age * 1.39
                op = ease(age, 0, 0.66) * (1 - ease(age, 7.2, 9.58)) * visible
                if op > 0.001:
                    d.oval('93D9EF', x, y, 136, k=3, a=0.48 * op)
                    with d.group(x, y, r=a, s=0.4 + 0.59 * ease(age, 0, 1.4)):
                        for m in range(4):
                            d.line('E9FEFA', 8, *[((7 + i * 1.93 + 4 * m) * cos(i * 0.27), (7 + i * 1.93 + 4 * m) * sin(i * 0.27) * side) for i in range(51)], a=op * (0.33 + 0.12 * m))
                        d.oval('FFD97A' if side < 0 else '9DEBF4', 0, 0, 11, a=op)
            d.oval('8AB1C8', 0, 1, 162, 122, k=3, a=0.75)
            d.shape('A3CED4/2D5672/072537', (-131, 60), (-95, -26), (-48, -44), (-11, -113), (80, -59), (113, -3), (103, 51), (41, 93), (-51, 79))
            d.shape('ECFFFF/8BB2C2', (-128, 55), (-93, -19), (-49, -42), (-9, -111), (12, -71), (77, -53), (81, 16), (44, 52), (-18, 66))
            d.shape('799CAD/204363', (-9, -111), (17, -69), (80, -57), (80, 13), (106, 59), (48, 52))
            d.shape('F6FFFF/ADCBD2', (-9, -111), (-66, 12), (-94, 4), (-48, -45))
            d.oval('D5ECEB/689BAF', -7, -60, 36, 23)
            d.oval('31566F/A9BEC6', -8, -57, 23, 12)
            for n in range(13):
                d.line('F9FFFF', 3, (-41 + n * 6, -29 + 4 * sin(n)), (-108 + 13 * n, 42 + 7 * cos(n)), a=0.61)
        d.oval('091927', 510, 438 + 902 * pan, 914, 411, k=3, a=0.94)
