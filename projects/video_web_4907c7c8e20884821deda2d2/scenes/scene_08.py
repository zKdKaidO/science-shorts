from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 3.62
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        for j in range(2):
            with d.group(661, 772 + j * 369, s=0.63):
                d.rect('fffef3/eee8dc', -620, -192, 882, 390)
                if j == 0:
                    d.oval('151821', -399, 0, 32)
                d.rect('151821', -7, -49, 14, 98)
                d.rect('151821', -49, -7, 98, 14)
                d.line('151821', 9, (-550, 0), (175, 0), a=e)
    blit(img, text('Tờ giấy', BV_XBOLD, 41, (255, 244, 221)), 155, 773, 1)
    blit(img, text('Có thể thấy', BV_XBOLD, 35, (173, 255, 237)), 149, 1141, 1)
    blit(img, text('Minh họa cảm nhận', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
