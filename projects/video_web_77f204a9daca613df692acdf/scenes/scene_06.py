from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 1.7
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        d.rect('7bd2e6/117e9e', 71, 854, 703, 365)
        d.line('affbf8', 15, (68, 728), (68, 1223), (773, 1223), (773, 862), (1014, 959))
        d.rect('45728f/082230', 794, 974, 227, 241)
        v = ease(u, z, z + 3.78)
        for i in range(47):
            x = 117 + i * 67 % 604
            y = 994 + i * 61 % 198 + 12 * cos(i + u)
            d.line('fef2d5', 8, (x, y), (x - 64, y - 31, x + 31, y - 36, x + 29, y + 10))
        for j in range(48):
            x = 132 + j * 61 % 585
            x = x + (838 + j * 73 % 158 - x) * v
            y = 783 + j * 67 % 61 + max(0, (v - 0.81) * (1180 + j * 3)) + 6 * sin(j + u * 2)
            with d.group(x, y, s=0.54):
                d.oval('daffff', 0, 0, 48, a=0.93)
                d.oval('84dfee/27869b', 0, 0, 44)
                d.oval('ffffff', -19, -24, 13, 7, a=0.95)
                d.oval('10131b', 23, 24, 22)
        for j in range(12):
            d.oval('c9ffff', 132 + j * 52, 1162 - (121 * j + 89 * u) % 298, 13, 14, a=0.71)
        d.line('f6dfa3', 36, (89 + 707 * v, 656), (127 + 709 * v, 861))
    blit(img, text('Xơ giấy', BV_XBOLD, 56, (255, 241, 207)), 400, 711, f)
    blit(img, text('Mực', BV_XBOLD, 42, (249, 223, 187)), 923, 717, f)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
