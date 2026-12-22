from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160e18/603e33/1c0e1d', 0, 0, 1080, 1920)
        z = 5.44
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('eea063', 514, 926, 810, 578, k=3, a=0.28)
        with d.group(27, 20, s=0.95):
            d.rect('ffedcd/c69777', 0, 594, 1080, 687)
            d.oval('93441d/6b2c10', 485, 935, 307)
            d.oval('fac976/ce935e', 485, 935, 287)
            d.oval('f7d8ad', 485, 935, 279, a=0.9)
            v = 0
            d.oval('1d587d', 485, 935, 307, a=v)
            d.oval('ccdadc', 485, 935, 270, a=v)
            for j in range(146):
                a = 2.4 * j
                r = 258 * sqrt((j % 71 + 1) / 71)
                r = r + (291 + 11 * sin(j * 19) - r) * e
                x = 485 + r * cos(a)
                y = 935 + r * sin(a)
                with d.group(x, y, r=a + j * 0.3):
                    d.oval('6b3216', 0, 0, 18, 7)
                    d.oval('173558', 0, 0, 11, 7, a=v)
            with d.group(892, 925, r=-0.6):
                d.rect('6b7478/fff8e3/5a5251', -19, 0, 38, 381, k=1)
                d.oval('fff4de/654c41', 0, 0, 88, 121)
                d.oval('686266/ede8df/8b7871', 0, 0, 75, 106, k=1)
                d.oval('fff2d2', 31, 16, 20, 69, k=3)
    blit(img, text('Mô phỏng phóng đại', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
