from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 11.68, 13.58)
        for i in range(39):
            x = 143 + i * 37 % 810
            y = 705 + (288 * u + i * 41) % 182
            d.line('7ce7ff', 3, (x, y), (x - 7, y + 24), a=0.67)
        d.line('597fa2', 8, (174, 966), (906, 966))
        d.line('ffd575', 8, (174, 966), (174 + 732 * ease(t, 0, 0.39), 966))
        for x in [174, 906]:
            d.oval('fff9cb', x, 966, 14)
        d.oval('2bc7e1', 540, 1190, 520, 152, k=3, a=0.4 * e)
    blit(img, text('Mưa gần mức bình thường', BV_XBOLD, 45, (154, 236, 255)), 540, 623, ease(t, 0.29, 0.49))
    blit(img, text('8/2002', BV_XBOLD, 46, (255, 244, 221)), 198, 1038, 1)
    blit(img, text('10/2008', BV_XBOLD, 46, (255, 244, 221)), 859, 1038, 1)
    blit(img, text('−109 tỷ m³', BV_XBOLD, 95, (255, 218, 121)), 540, 1147, e)
    blit(img, text('Ước tính', BV_XBOLD, 40, (255, 249, 217)), 540, 843, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
