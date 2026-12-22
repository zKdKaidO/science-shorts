from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 8
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        s = 1
        with d.group(728, 914, s=s):
            d.rect('070f1b', -614, -180, 882, 399, a=0.54)
            d.rect('fffef3/eae3d6', -620, -192, 882, 390)
            d.oval('111214', -399, 0, 33)
            d.rect('111214', -7, -49, 14, 98)
            d.rect('111214', -49, -7, 98, 14)
            d.rect('f1eadf', -78, -81, 168, 175, a=1 - e)
            x = -524 + 697 * e
        d.line('317777', 4, (329, 982), (329, 1016), (728, 1016), (728, 982), a=e)
    blit(img, text('Khoảng nửa gang tay', BV_XBOLD, 36, (25, 62, 78)), 530, 1062, e)
    blit(img, text('Thử trên giấy', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
