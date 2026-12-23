from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('091524/122f44/081725', 0, 0, 1080, 1920)
        d.oval('186077', 540, 920, 830, 827, k=3, a=0.73)
        for b in range(6):
            d.line('a1e9ed', 2, (0, 750 + 180 * b), (1080, 620 + 180 * b), a=0.055)
        d.shape('b5ffff', (0, 70), (0, 550), (910, 0), (285, 0), a=0.026)
        d.shape('b5ffff', (810, 1920), (1080, 1920), (1080, 1350), a=0.038)
        shift = ease(t, 0, 0.366) - 0.51 * ease(t, 0.73, 0.97)
        gap = 6 + 74 * ease(t, 0.25, 0.389) - 66 * ease(t, 0.541, 0.652)
        charged = ease(t, 0.108, 0.462)
        for b in range(2):
            y = 885 + 451 * b
            c = 'ffb969' if b else '6df2f1'
            with d.group(510, y):
                d.rect('23445b/28657a', -403, 0, 806, 78)
                d.line('82dcf0', 6, (-404, 0), (404, 0))
                with d.group(-144 + 284 * shift, -gap):
                    edge = [(-247, -173), (247, -173)] + [(250 - k * 25, -(k % 2) * (32 if b else 6)) for k in range(21)]
                    d.shape('608c9e/214056/285771', *edge)
                    d.line(c, 6, *edge[2:])
                    d.oval(c, 0, -87, 69, 63, a=0.2)
                    d.line(c, 7, (-112, -89), (62, -89))
                    d.shape(c, (59, -108), (96, -89), (59, -70))
                    for j in range(9):
                        if not b or j % 3 == 1:
                            x = -200 + 50 * j
                            d.oval(c, x, -14, 12, a=charged)
                            d.oval('fff6ab', x, 15 + gap, 12, a=charged)
                            d.line('ffeac6', 3, (x, 1), (x, gap + 2), a=charged * 0.69)
                with d.group(-510, 108):
                    value = 0.5 + 0.018 * b + charged * (0.39 if not b else 0.07)
                    d.rect('071627', 164, 0, 722, 38)
                    d.rect('264555', 168, 4, 713, 30)
                    d.rect('ff9956/ffe493' if b else '2daecb/81fff7', 168, 4, 702 * value, 30, k=1)
                    for j in range(11):
                        d.rect('ceeaf3', 168 + j * 70, 39, 3, 13 if j % 5 else 22, a=0.65)
                    d.line('fffceb', 5, (168 + 702 * value, -5), (168 + 702 * value, 40))
    if 0.43 < t < 0.9:
        blit(img, text('Nhẵn', BV_XBOLD, 41, (129, 254, 247)), 191, 742)
        blit(img, text('Nhám', BV_XBOLD, 41, (255, 191, 108)), 191, 1193)
