from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        for side in [0, 1]:
            y0 = 786 + side * 339
            left = 0.135
            right = 0.39 + side * 0.495
            time = max(0.001, min(1, (u - 2.4 * side) / 11.5))
            d.rect('113239/0f2327', 96, y0 - 203, 888, 242, a=0.86)
            for i in range(22):
                d.line('efac64', 3, (113 + i * 39, y0 - 122), (134 + i * 39, y0 - 122))
            d.line('9abead', 3, (121, y0), (956, y0))
            for pulseX in [left, right]:
                d.oval('ffe477', 122 + 829 * pulseX, y0 + 14, 7, a=ease(time, pulseX, pulseX + 0.02))
            d.line('95f589', 7, *[(122 + 829 * time * i / 160, y0 - 99 * (ease(time * i / 160, left, left + 0.025) / (1 + time * i / 160 - left) ** 3 + ease(time * i / 160, right, right + 0.025) / (1 + time * i / 160 - right) ** 3)) for i in range(161)])
    blit(img, text('Gần nhau', BV_XBOLD, 36, (255, 244, 221)), 248, 620, 1)
    blit(img, text('Cách xa', BV_XBOLD, 36, (255, 244, 221)), 248, 959, 1)
    blit(img, text('Ngưỡng', BV_XBOLD, 33, (255, 191, 108)), 866, 640, ease(u, 3.7, 4.3))
    blit(img, text('Vượt ngưỡng', BV_XBOLD, 39, (212, 255, 150)), 547, 584, ease(u, 4.9, 5.3))
    blit(img, text('Tín hiệu canxi · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
