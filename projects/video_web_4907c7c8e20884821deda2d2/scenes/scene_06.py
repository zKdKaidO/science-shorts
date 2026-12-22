from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0c1022/213852/101126', 0, 0, 1080, 1920)
        z = 4.52
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2f80b3', 590, 951, 804, 480, k=3, a=0.38)
        x = 100 + 360 * ease(u, z, z + 7)
        slope = 140 / (621 - x)
        a = 1 / 50625 + slope * slope / 82369
        b = -2 * (167 / 50625 + 59 * slope / 82369)
        c = 167 * 167 / 50625 + 59 * 59 / 82369 - 1
        xx0 = (-b + sqrt(b * b - 4 * a * c)) / (2 * a)
        y = 858 + slope * xx0
        xr = 621 + xx0
        d.oval('82c8ca/215468', 788, 917, 225, 287)
        d.oval('142339', 786, 917, 195, 258)
        d.oval('b7efed/4fa7b9', 621, 858, 42, 171)
        d.line('ffaf71', 34, (985, 1048), (1013, 1144), (1060, 1199))
        d.rect('fff4d6', x - 27, 604, 57, 441)
        d.oval('151524', x, 718, 20)
        for xx in [x, 1005]:
            d.rect('0b1524' if xx == x else 'fcde51', xx - 24, 853, 48, 10)
            d.rect('0b1524' if xx == x else 'fcde51', xx - 5, 834, 10, 48)
        d.line('ffdd5c', 4, (x, 858), (1005, 858))
        d.line('a3f8e5', 5, (x, 718), (621, 858), (xr, y))
        d.oval('c2ffea', xr, y, 24)
        d.oval('192535', xr, y, 16)
    blit(img, text('Điểm mù', BV_XBOLD, 42, (255, 200, 147)), 682, 1150, 1)
    blit(img, text('Sơ đồ đường tia', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
