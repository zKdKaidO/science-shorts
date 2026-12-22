from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 14.24, 16.14)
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
        v = ease(t, 0.5, 0.68)
        if v < 0.999:
            d.rect('112b46/23577a', 0, 552, 1080, 728, a=1 - v)
            d.rect('8d633c/373c4d', 0, 910, 1080, 324, a=1 - v)
            d.rect('152037', 740, 914, 106, 326, a=1 - v)
            d.rect('5fbbe6/165b86', 740, 1115, 106, 120, a=1 - v)
            d.rect('e9bf8a/a6713f', 701, 841, 185, 88, a=1 - v)
            d.oval('f6cc92', 794, 841, 94, 29, a=1 - v)
            d.oval('19253a', 794, 841, 71, 19, a=1 - v)
            d.line('ffda79', 6, (794, 731), (794, 731 + 388 * ease(t, 0.25, 0.5)), a=1 - v)
        if e < 0.998:
            with d.group(332 + 208 * v, 1044 - 183 * e, s=1 - e):
                d.shape('a2edff/43cef2', (0, -167), (154, -102), (0, -42), (-154, -102))
                d.shape('36bee6/155290', (-154, -102), (0, -42), (0, 148), (-154, 87))
                d.shape('2586db/133464', (154, -102), (0, -42), (0, 148), (154, 87))
                d.line('bdffff', 3, (-154, -102), (0, -42), (154, -102))
                d.line('91edfb', 3, (0, -42), (0, 148))
        d.oval('ffdb80', 540, yy, 425, 18, k=3, a=e)
    blit(img, text('Đo khoảng cách', BV_XBOLD, 53, (255, 218, 121)), 540, 697, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
