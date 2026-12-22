from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 6.26
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        eye = e * (1 - ease(t, 0.49, 0.59))
        for j in range(2):
            x = 354 + j * 381
            a = 1 if j == 0 else eye
            d.line('ecb271', 13, (x - 111, 646), (x, 571, x + 111, 646))
            d.oval('f4ecdf', x, 681, 98, 4 + 45 * a)
            d.oval('4c9e9d', x + 10, 681, 38, 42 * a + 1, a=a)
            d.oval('132035', x + 10, 681, 22, 26 * a + 1, a=a)
            d.oval('ffffff', x + 24, 668, 7, a=a)
            d.line('fcba76', 8, (x - 99, 676), (x, 706, x + 99, 676), a=1 - a)
        s = 0.94 - 0.15 * sin(pi * ease(t, 0.06, 0.27))
        with d.group(733, 1008, s=s):
            d.rect('070f1b', -614, -180, 882, 399, a=0.54)
            d.rect('fffef3/eae3d6', -620, -192, 882, 390)
            d.oval('111214', -399, 0, 33)
            d.rect('111214', -7, -49, 14, 98)
            d.rect('111214', -49, -7, 98, 14)
        d.line('8be7cd', 3, (352, 743), (352, 785), (689, 785), (731, 807))
    blit(img, text('Trái', BV_XBOLD, 37, (163, 251, 216)), 354, 564, 1)
    blit(img, text('Phải', BV_XBOLD, 37, (255, 202, 124)), 734, 564, 1)
    blit(img, text('Thử trên giấy', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
