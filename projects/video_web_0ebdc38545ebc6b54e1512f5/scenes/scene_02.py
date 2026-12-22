from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 4.72, 6.619999999999999)
        d.shape('dbaa6f/633f35', (0, 878), (401, 793, 640, 941, 1080, 802), (1080, 1292), (0, 1292))
        d.shape('50bfe1/154577', (0, 1110), (450, 1120, 620, 1188, 1080, 1055), (1080, 1292), (0, 1292))
        for j in range(55):
            d.oval('ffd398', j * 97 % 1080, 934 + j * 41 % 320, 8 + j % 9, 7, a=0.26)
        for j in range(5):
            x = 107 + 217 * j
            y = 851 + 18 * sin(j)
            d.rect('202637', x - 35, y, 70, 340)
            d.rect('89e5ff/005390', x - 35, 1090 + 42 * sin(j), 70, 113 - 42 * sin(j))
            d.rect('7b5742/f6cb82/967455', x - 58, y - 62, 116, 71, k=1)
            d.oval('ffe8a3', x, y - 62, 58, 17)
            d.oval('192934', x, y - 62, 43, 11)
        yy = 776 + 343 * e
        d.line('ffda79', 6, (541, 647), (541, yy))
        d.oval('ffdc63', 541, yy, 16)
        d.oval('fbeebb', 541, yy, 76, k=3, a=e)
    blit(img, text('Tây bắc Ấn Độ', BV_XBOLD, 42, (255, 244, 221)), 275, 682, 1)
    blit(img, text('?', BV_XBOLD, 53, (255, 220, 114)), 108, 1001, ease(t, 0.58, 0.85))
    blit(img, text('?', BV_XBOLD, 53, (255, 220, 114)), 325, 1001, ease(t, 0.58, 0.85))
    blit(img, text('?', BV_XBOLD, 53, (255, 220, 114)), 759, 1001, ease(t, 0.58, 0.85))
    blit(img, text('?', BV_XBOLD, 53, (255, 220, 114)), 975, 1001, ease(t, 0.58, 0.85))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
