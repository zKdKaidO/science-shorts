from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 12.36
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        for j in range(9):
            with d.group(151 + j * 96, 688 + 11 * sin(j + u), r=e * 1.6 * sin(4 * j + u)):
                d.oval('7ef0f1/4678b5', 0, 0, 18 + 28 * e, 30 - 21 * e)
        for h in range(2):
            for i in range(161):
                a = i * 0.11 + u
                b = a + 0.11
                x = 128 + 5 * i
                y = 913 + 203 * h
                v = 0.99 * e * h
                d.line('65ffb7' if h == 0 else 'ffe190', 7, (x, y + 61 * sin(a + v * (1.8 + sin(3.6 * a))) + 23 * sin(a * 2 + v * 4)), (x + 5, y + 61 * sin(b + v * (1.8 + sin(3.6 * b))) + 23 * sin(b * 2 + v * 4)))
    blit(img, text('H', BV_XBOLD, 41, (101, 255, 183)), 73, 905, 1)
    blit(img, text('V', BV_XBOLD, 41, (255, 225, 144)), 73, 1106, 1)
    blit(img, text('Radar · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
