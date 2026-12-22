from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 10.62, 12.52)
        for j in range(8):
            x = (j * 132 + 45 * u) % 1380 - 145
            d.oval('ddf5ff', x, 737 + 67 * (j % 4), 96, 18, k=3, a=0.32 * (1 - e))
        with d.group(540 - 390 * e, 931 - 206 * e, s=1.45 - 1.24 * e):
            d.shape('a2edff/43cef2', (0, -167), (154, -102), (0, -42), (-154, -102))
            d.shape('36bee6/155290', (-154, -102), (0, -42), (0, 148), (-154, 87))
            d.shape('2586db/133464', (154, -102), (0, -42), (0, 148), (154, 87))
            d.line('bdffff', 3, (-154, -102), (0, -42), (154, -102))
            d.line('91edfb', 3, (0, -42), (0, 148))
        d.line('ffda79', 5, (249, 798), (249, 1053), a=1 - e)
        for i in range(108):
            h = ease(u, 10.62 + 1 + 0.014 * i, 10.62 + 1 + 0.014 * i + 0.59)
            if h > 0.001:
                with d.group(150 + (i + 1) % 11 * 78, 725 + (i + 1) // 11 * 53, s=0.21 * h):
                    d.shape('a2edff/43cef2', (0, -167), (154, -102), (0, -42), (-154, -102))
                    d.shape('36bee6/155290', (-154, -102), (0, -42), (0, 148), (-154, 87))
                    d.shape('2586db/133464', (154, -102), (0, -42), (0, 148), (154, 87))
                    d.line('bdffff', 3, (-154, -102), (0, -42), (154, -102))
                    d.line('91edfb', 3, (0, -42), (0, 148))
    blit(img, text('1 km', BV_XBOLD, 52, (255, 218, 121)), 147, 916, 1 - e)
    blit(img, text('109 khối', BV_XBOLD, 58, (255, 218, 121)), 540, 613, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
