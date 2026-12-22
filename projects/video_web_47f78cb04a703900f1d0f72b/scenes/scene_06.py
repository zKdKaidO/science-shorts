from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160e18/603e33/1c0e1d', 0, 0, 1080, 1920)
        z = 8.48
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('eea063', 514, 926, 810, 578, k=3, a=0.28)
        with d.group(27, 20, s=0.95):
            d.rect('f7dabe/cf9c6f', 0, 635, 1080, 605)
            for h in range(2):
                x = 286 + 509 * h
                d.oval('ffedae/d8a06a', x, 938, 228)
                for j in range(76):
                    a = j * 2.4
                    r = 194 * sqrt((j + 1) / 76)
                    r = r + (210 - r) * f * (1 - h)
                    with d.group(x + r * cos(a), 938 + r * sin(a), r=a + 3 * j):
                        d.oval('b26427/471912', 0, 0, 12 + 12 * h * e, 12 - 5 * h * e)
                        d.oval('f9c181', -4, -3, 4, 2)
    blit(img, text('Hạt tròn', BV_XBOLD, 44, (82, 38, 21)), 298.7, 667.9, 1)
    blit(img, text('Hạt dài', BV_XBOLD, 44, (82, 38, 21)), 783.1999999999999, 667.9, e)
    blit(img, text('Mô phỏng phóng đại', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
