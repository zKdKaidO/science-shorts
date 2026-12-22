from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        if u < 8.75:
            for i in range(2):
                col = ['4BDBB5', 'FF9374'][i]
                lit = ease(u, 1.53, 3.4) * (1 - i * 0.29)
                x = 355 + i * 370
                with d.group(x, 542, s=1.16):
                    d.line('F2C9B0', 14, (0, -172), (0, -77))
                    d.oval('FFCEB0/915B61', 0, -76, 39, 57)
                    d.oval('583857', 0, -74, 21, 28)
                    d.rect('CC957D', -26, -32, 52, 42)
                    d.shape('F7CDC1/985E75', (-47, 3), (-21, -31, 21, -31, 47, 3), (53, 64), (-53, 64))
                    d.shape(col, (-48, 58), (46, 58), (19, 201), (-19, 201))
                    for j in range(12):
                        d.line('120E29', 3, (-41 + 2 * j, 75 + 10 * j), (41 - 2 * j, 75 + 10 * j), a=0.69)
                    d.oval(col, 0, 99, 122, 180, k=3, a=lit)
                d.rect('55FF86', x - 62, 832, 124, 245, a=lit * 0.78)
                d.oval('5DFFA5', x, 870, 149, 292, k=3, a=lit)
        else:
            x = 498 + 142 * sin((u - 14.78) * 1.25) * ease(u, 14.78, 16.19)
            d.line('DBD6DC', 5, (96, 289), (96, 1004), (983, 1004))
            for i in range(2):
                cen = 493 + 116 * i
                col = ['58E8C3', 'FF9572'][i]
                curve = [(101 + 10 * j, 1001 - 547 / (1 + ((101 + 10 * j - cen) / (166 + 16 * i)) ** 2) ** 2) for j in range(88)]
                d.shape(col, *curve, (971, 1002), (101, 1002), a=0.28)
                d.line(col, 10, *curve)
                d.oval(col, x, 1001 - 547 / (1 + ((x - cen) / (166 + 16 * i)) ** 2) ** 2, 18)
            d.line('B6FFA4', 5, (x, 315), (x, 1001))
    for i in range(2):
        blit(img, text(['M', 'L'][i], BV_XBOLD, 53, [(100, 238, 198), (255, 163, 126)][i]), 355 + 370 * i if u < 8.75 else 445 + 203 * i, 252 if u < 8.75 else 371)
    if u >= 8.75:
        blit(img, text('Bước sóng', BV_XBOLD, 41, (231, 230, 222)), 813, 1068)
