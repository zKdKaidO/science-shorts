from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160e18/603e33/1c0e1d', 0, 0, 1080, 1920)
        z = 5.04
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('eea063', 514, 926, 810, 578, k=3, a=0.28)
        with d.group(27, 20, s=0.95):
            d.rect('65baac/175268', 0, 925, 1080, 347)
            for j in range(9):
                x = 93 + j * 112 + (4 - j) * 47 * e
                y = 927 + sin(4 * j + u) * 14 - 21 * (j % 2) * e
                d.oval('8ccfcb', x, 926, 84, 45)
                with d.group(x, y, r=0.63 * cos(j * 32) - 0.4 * e):
                    d.oval('ffb151/9e4817/31161d', 0, 0, 65, 23)
                    d.oval('ffe3b6', -14, -10, 29, 6, k=3)
            for j in range(5):
                x = 221 + (u * 92 + j * 137) % 681
                d.line('aff8dd', 8, (x - 61, 1052), (x, 1052))
                d.shape('aff8dd', (x + 12, 1052), (x - 8, 1039), (x - 8, 1065))
    blit(img, text('Mặt nước', BV_XBOLD, 45, (147, 238, 222)), 540, 754.3499999999999, 1)
    blit(img, text('Dòng nước', BV_XBOLD, 47, (207, 255, 227)), 540, 1121.05, e)
    blit(img, text('Mô phỏng phóng đại', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
