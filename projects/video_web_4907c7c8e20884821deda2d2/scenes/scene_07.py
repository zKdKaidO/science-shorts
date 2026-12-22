from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 2.4
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        s = 0.75 + 0.36 * ease(t, 0.39, 0.78)
        with d.group(728, 914, s=s):
            d.rect('070f1b', -614, -180, 882, 399, a=0.54)
            d.rect('fffef3/eae3d6', -620, -192, 882, 390)
            d.oval('111214', -399, 0, 33)
            d.rect('111214', -7, -49, 14, 98)
            d.rect('111214', -49, -7, 98, 14)
            d.line('161519', 8, (-524, 0), (-524 + 697 * e, 0), a=min(1, e * 12))
            x = -524 + 697 * e
            if e > 0.001 and e < 0.995:
                with d.group(x, 0, r=0.62):
                    d.rect('df8410/ffee82/b04613', -19, -250, 38, 207, k=1)
                    d.shape('efcc94', (-19, -44), (19, -44), (0, 0))
                    d.shape('141214', (-6, -14), (6, -14), (0, 0))
    blit(img, text('Thử trên giấy', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
