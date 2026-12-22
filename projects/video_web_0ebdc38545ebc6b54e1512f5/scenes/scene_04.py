from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 9.14, 11.040000000000001)
        x1 = 273
        gap = 534
        yy = 840 + 37 * sin(t * 2.4)
        d.oval('082037', 540, 2350, 1580, 1340)
        d.oval('68dcff/164677/0d2443', 540, 2470, 1690, 1450)
        d.oval('285b7b/0e284e', 540, 2478, 1690, 1450)
        for j in range(5):
            d.line('6ed4ee', 2, (-80, 1180 + 45 * j), (540, 962 + 45 * j, 1160, 1180 + 45 * j), a=0.33)
        x2 = x1 + gap
        d.line('ffd35d', 6, (x1, yy), (x2, yy))
        d.oval('fff7b1', x1 + gap * (u * 0.84 % 1), yy, 11)
        for xx in [x1, x2]:
            with d.group(xx, yy, s=0.91):
                d.oval('60c7fd', 0, 0, 185, 145, k=3, a=0.24)
                d.shape('92ceee/263963', (-107, -12), (-60, -64), (78, -64), (108, -12))
                d.rect('eef9ff/978878', -107, -12, 215, 63)
                d.rect('0c2650/28669b', -98, -6, 198, 42)
                for l in range(10):
                    d.line('8fb9ee', 2, (-95 + 21 * l, -5), (-95 + 21 * l, 36))
                d.line('d1e9fa', 1, (-95, 15), (97, 15))
                d.rect('deb15c/976229', -111, -12, 17, 62)
                d.oval('fefccc', 106, 13, 9, 12)
        d.oval('46e6ff', 540, 1135, 330, 111, k=3, a=0.8)
        d.shape('81e7ff/0d7cd5', (318, 1136), (420, 1060, 528, 1115, 595, 1084), (690, 1054, 715, 1112, 798, 1120), (636, 1166, 512, 1185, 318, 1136))
        for x in [x1, x2]:
            for i in range(9):
                v = (i + u * 0.8) % 9 / 9
                d.oval('7adeff', x + (540 - x) * v, yy + 65 + (1080 - yy) * v, 6, a=0.8)
        d.oval('a8fbff', 540, 1130, 250, 75, k=3, a=0.9 * (1 - e))
    blit(img, text('Khối lượng nước', BV_XBOLD, 43, (134, 238, 255)), 540, 1189, 1)
    blit(img, text('GRACE', BV_XBOLD, 54, (255, 243, 198)), 540, 686, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
