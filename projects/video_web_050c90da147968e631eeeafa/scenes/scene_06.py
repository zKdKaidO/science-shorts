from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 6.82
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        v = ease(t, 0.24, 0.45)
        a = 0.13 + 0.394 * e
        g = ease(u, z + 1.74, z + 2.17)
        h = 1102 - 82 * v * (1 - g)
        d.line('f3faff', 15, (58, 1102), (207, 1102, 388, h, 540, h), (724, h, 849, 1102, 1022, 1102))
        d.line('7693a1', 7, (58, 1110), (207, 1110, 388, h + 8, 540, h + 8), (724, h + 8, 849, 1110, 1022, 1110))
        y = h - 243 * g
        d.line('f5d17a', 22, (540, y - 9), (540 - 442 * cos(a), y - 9 - 442 * sin(a)))
        d.line('b8ff72', 20, (524, y - 11), (658, y - 11))
        d.line('7ccbc4', 4, (145, y), (539, y))
        for i in range(19):
            r = a * i / 19
            d.oval('f5f9bf', 540 - 236 * cos(r), y - 236 * sin(r), 4)
    blit(img, text('≈ 30°', BV_XBOLD, 70, (253, 221, 128)), 785, 786, e)
    blit(img, text('Dây nhôm', BV_XBOLD, 40, (255, 244, 221)), 817, 1184, 1)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
