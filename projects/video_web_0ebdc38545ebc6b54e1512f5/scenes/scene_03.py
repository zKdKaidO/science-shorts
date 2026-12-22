from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 7.12, 9.02)
        for j in range(2):
            x = 137 + 449 * j
            d.rect('99cde0/5cb5d1', x, 682, 330, 453, a=0.17)
            d.rect('72e3ff/1a5898', x, 760 + 163 * e, 330, 370 - 163 * e, a=0.87)
            if j == 1:
                for i in range(24):
                    xx = x + 41 + i % 4 * 81 + 4 * sin(i)
                    yy = 1099 - i // 4 * 65
                    d.oval('fce3a6/987348/49352e', xx, yy, 38, 31)
            d.line('e1faff', 6, (x, 685), (x, 1135), (x + 330, 1135), (x + 330, 685))
            for y in [760, 923]:
                d.line('ffda79', 5, (x - 22, y), (x + 350, y))
            d.rect('162d4a', x, 1181, 330, 40)
            if e > 0.01:
                d.rect('6cedff/3a90df', x, 1181, 330 * e * (1 - 0.59 * j), 40)
    blit(img, text('Không sỏi', BV_XBOLD, 42, (255, 244, 221)), 300, 620, 1)
    blit(img, text('Có sỏi', BV_XBOLD, 42, (255, 244, 221)), 750, 620, 1)
    blit(img, text('Đã rút', BV_XBOLD, 32, (255, 244, 187)), 540, 1200, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
