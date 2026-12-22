from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 5.98
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        d.rect('7ad4cc/205050/0a293b', 0, 1097, 1080, 102)
        d.line('edfffe', 6, (0, 1097), (1080, 1097))
        for i in range(10):
            d.line('d4fffa', 5, (i * 143, 1113), (i * 143 - 64, 1184), a=0.22)
        for i in range(16):
            a = ease(u, z + i * 0.27, z + 0.72 + i * 0.27)
            x = 928 - i * 52
            y = 889 - a * (80 + 15 * (16 - i))
            if i > 0:
                d.line('89b246', 79, (x0, y0), (x, y))
            x0 = x
            y0 = y
            d.oval('c4db67/477f49', x, y, 52, 71)
            d.line('f2d082', 11, (x, y + 54), (x + 39 * a, y + 197 - 48 * a))
            d.line('eafb88', 14, (x + 37 * a - 12, y + 201 - 48 * a), (x + 37 * a + 29, y + 201 - 96 * a))
            d.oval('c8ff4d', x, 1097, 51, 23, k=3, a=1 - a)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
