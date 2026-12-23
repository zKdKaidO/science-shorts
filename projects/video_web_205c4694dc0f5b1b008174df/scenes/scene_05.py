from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('091524/122f44/081725', 0, 0, 1080, 1920)
        d.oval('186077', 540, 920, 830, 827, k=3, a=0.73)
        for b in range(6):
            d.line('a1e9ed', 2, (0, 750 + 180 * b), (1080, 620 + 180 * b), a=0.055)
        d.shape('b5ffff', (0, 70), (0, 550), (910, 0), (285, 0), a=0.026)
        d.shape('b5ffff', (810, 1920), (1080, 1920), (1080, 1350), a=0.038)
        enter = ease(t, 0.22, 0.372)
        rub = ease(t, 0.36, 0.42) - ease(t, 0.482, 0.52)
        rise = ease(t, 0.47, 0.69)
        xx = 1260 - 767 * enter + 117 * sin(22 * u) * rub * 0.65 + 108 * rise
        yy = 1026 + 27 * cos(22 * u) * rub - 138 * rise
        d.oval('d7815b/773b36', 430, 1784, 478, 438)
        d.oval('321927/140e24', 440, 1699, 503, 409)
        for j in range(18):
            x = 48 + j * 47
            a = (j - 9) / 10
            y = 1292 + 181 * a * a
            joint = rise * (1 - ease(t, 0.702 + 0.008 * j, 0.78 + 0.008 * j))
            d.line('6a4038' if j % 2 else 'a06247', 9, (x - 28, y + 247), (x + 47, y + 178, x - 66, y + 73, x, y), (x + 10, y - 53, x + 102 * joint + a * 55, y - 74 - 154 * joint, x + 138 * joint + a * 96, y - 31 - 218 * joint))
        with d.group(xx, yy, r=0.16):
            d.line('e3ecdc', 4, (0, 256), (93, 357, 271, 425, 188, 654))
            d.shape('ef5a50', (-14, 220), (16, 224), (34, 266), (-22, 267))
            d.shape('ffae72/f14b47/9e1848', (-9, 238), (-343, 4, -235, -283, 0, -263), (224, -258, 307, 3, 14, 237))
            d.oval('ffbf90', -50, -102, 155, 157, k=3)
            d.line('fff0db', 21, (-149, -58), (-141, -171, -64, -196))
            d.oval('fff6d2', -40, -202, 13)
            d.line('ff9984', 10, (191, -99), (226, 28, 129, 135, 95, 156))
            for j in range(6):
                a = j / 5
                x = (a - 0.5) * 213
                y = 184 - abs(x) * 0.78
                d.line('ffebc0', 6, (x - 12, y), (x + 12, y), a=rise)
