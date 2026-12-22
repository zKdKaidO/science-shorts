from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('06121c/253744/080f17', 0, 0, 1080, 1920)
        z = 6.44
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(25):
            x = i * 43
            d.line('53767e', 2, (x, 1237), (x, 915), (x + 132, 762), (x + 132, 574), a=0.31)
            d.oval('8da09e', x, 1237, 7, a=0.42)
        v = ease(t, 0.16, 0.37)
        for j in range(15):
            x = 174 + j * 52
            d.oval('9b664b', x, 768, 17, a=0.36)
            if j < 4:
                d.oval('ffb470', x, 768, 17, a=ease(v, j / 4, j / 4 + 0.22))
            d.oval('557671', x, 1082, 17)
            d.oval('a2ffde', x, 1082, 17, a=ease(u, z - 1 + j * 0.16, z - 0.81 + j * 0.16))
    blit(img, text('30.000', BV_XBOLD, 58, (255, 244, 221)), 254, 660, 1)
    blit(img, text('1.875', BV_XBOLD, 62, (255, 153, 107)), 790, 663, v)
    blit(img, text('32.768', BV_XBOLD, 58, (255, 244, 221)), 254, 978, 1)
    blit(img, text('1', BV_XBOLD, 82, (181, 255, 229)), 809, 976, ease(u, z + 1.44, z + 1.74))
    blit(img, text('15 lần chia đôi', BV_XBOLD, 43, (187, 236, 204)), 540, 1182, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
