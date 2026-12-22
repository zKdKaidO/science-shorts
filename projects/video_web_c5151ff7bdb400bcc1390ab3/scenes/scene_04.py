from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 5.36
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        d.oval('215468', 290, 881, 168)
        d.oval('215468', 790, 881, 168)
        d.oval('fff3a9/56b874', 287, 887, 72)
        for i in range(47):
            r = 143 * sqrt((i + 1) / 47)
            d.oval('ffec8a/4fc676', 789 + r * cos(2.4 * i), 882 + r * sin(2.4 * i), 11, a=e)
        for j in range(2):
            d.rect('64d989', 143 + j * 500, 1117, 291, 39, a=1 if not j else e)
    blit(img, text('Tổng tín hiệu gần nhau', BV_XBOLD, 40, (205, 252, 191)), 540, 1197, f)
    blit(img, text('Radar · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
