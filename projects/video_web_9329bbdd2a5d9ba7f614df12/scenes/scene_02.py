from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 6.3
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        d.rect('fff6da/b4d8dc', 174, 684, 733, 362)
        d.rect('75f6fa/0d80c9', 202, 713, 678, 303)
        for j in range(4):
            y = 770 + 61 * j
            d.line('fff6dd', 7, (211, y), (870, y))
        for j in range(25):
            d.line('fff4b3', 2, (203 + j * 27, 714), (203 + j * 27, 1016), a=e)
        d.line('ffe67d', 5, (179, 655), (901, 655))
        d.line('ffe67d', 5, (132, 687), (132, 1043))
    blit(img, text('25 m', BV_XBOLD, 46, (255, 244, 221)), 542, 606, 1)
    blit(img, text('10 m', BV_XBOLD, 32, (255, 244, 221)), 91, 868, 1)
    blit(img, text('Sâu 2 m', BV_XBOLD, 44, (255, 244, 221)), 320, 1132, 1)
    blit(img, text('500 m³', BV_XBOLD, 72, (255, 222, 101)), 731, 1129, e)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
