from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    pan = ease(u, 9.45, 10.15)
    with vector_layer(img) as d:
        d.rect('061929/0A3845/10273C', 0, 0, 1080, 1920)
        d.oval('41737E', 288, 911, 763, 1088, k=3, a=0.59)
        d.rect('6C9A9F', 0, 0, 1080, 1920, k=4, a=0.16)
        for n in range(46):
            xx = (319 * n + 18 * u) % 1217 - 63
            yy = n * 151 % 1922
            d.line('87BBBD', 2, (xx, yy), (xx + 41, yy + 8, xx + 54, yy - 11, xx + 81, yy), a=0.13)
        for n in range(44):
            x = 137 * n % 1131
            y = 359 * n % 1871
            r = 16 + 26 * sin(n) * sin(n)
            d.oval('788F81/204B56/0F2E3B', x, y, r * 1.4, r, a=0.71)
        with d.group(526, 855 + 355 * pan, s=1.13):
            for n in range(46):
                side = 1 if n % 2 else -1
                dist = 17 + n * 97 % 274
                speed = 249 + 43 * sin(n)
                z = (n * 169 - u * speed + 125) % 945 - 612
                width = 118 * max(0, 1 - dist / 317)
                x = side * (dist + width * min(1, 1.26 * (1 - ease(z, -35, 210))))
                if z < 0:
                    x = side * (dist + width * (1 - ease(-z, 58, 465))) + 23 * sin(3 * u + z * 0.026) * ease(-z, 120, 290)
                d.line('ADFFFF', 4, (x, z), (x - side * 11 * sin(z * 0.014), z + 35), a=0.61)
                d.oval('C8FFFF', x, z, 4)
            for n in range(21):
                x = 74 * sin(n * 5) + 17 * sin(n + 2 * u)
                y = -141 - (47 * n + u * 52) % 249
                d.line('83B8C1', 4, (x, y), (x + 2, y + 10), a=0.82)
            visible = ease(u, 15.98, 18.46)
            for n in range(8):
                side = -1 if n % 2 else 1
                age = (u + 16 - n * 1.42) % 11.36
                x = side * (96 + 18 * sin(age * 0.5))
                y = -104 - 89 * age
                a = side * age * 1.39
                op = ease(age, 0, 0.66) * (1 - ease(age, 4.1, 5.8)) * visible
                if op > 0.001:
                    d.oval('93D9EF', x, y, 136, k=3, a=0.48 * op)
                    with d.group(x, y, r=a, s=0.4 + 0.59 * ease(age, 0, 1.4)):
                        for m in range(4):
                            d.line('E9FEFA', 8, *[((7 + i * 1.93 + 4 * m) * cos(i * 0.27), (7 + i * 1.93 + 4 * m) * sin(i * 0.27) * side) for i in range(51)], a=op * (0.33 + 0.12 * m))
                        d.oval('FFD97A' if side < 0 else '9DEBF4', 0, 0, 11, a=op)
            d.oval('011823', -1, 14, 142, 113, a=0.76)
            d.oval('E3F8F4', -8, 1, 134, 108, a=0.45)
            d.shape('C1B59B/7E796A/443C36', (-123, 24), (-115, -46), (-66, -87), (45, -94), (103, -55), (115, 23), (42, 94), (-62, 75))
            d.shape('D4C0A2/97816D', (-121, 26), (-110, -47), (-66, -87), (45, -94), (78, -38), (-41, 31))
            d.shape('584F48/262224', (82, -63), (115, 23), (42, 94), (23, 41))
            d.line('655F55', 4, (-57, -82), (0, -30), (11, -15), (46, -19))
            for m in range(31):
                d.oval('514E43', 71 * sin(m * 4.3) - 12, 46 * cos(m), 2 + m % 5, a=0.24)
        d.oval('051928', 511, 1349 - 909 * pan, 906, 389, k=3, a=0.98)
    if 12.08 < u < 16.38:
        blit(img, text('Chậm', BV_XBOLD, 46, (250, 228, 166)), 526, 998)
        blit(img, text('Nhanh', BV_XBOLD, 42, (203, 244, 255)), 237, 1048)
