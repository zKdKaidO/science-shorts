from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 6.2
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        d.rect('6ac8d5/18738b', 68, 632, 945, 611)
        for i in range(97):
            x = 204 + i * 251 % 655
            y = 826 + i * 31 % 176
            with d.group(x + e * 47 * sin(2 * u + i), y + e * 106 * cos(i * 4 + 2 * u), r=0.34 * sin(i) + e * (u + i)):
                d.line('fff4cf', 11, (-64, -28), (0, -17, 14, 30, 85, 12))
        for i in range(42):
            x = 421 + i % 6 * 41
            y = 758 + i // 6 * 43
            d.oval('101923', x + 228 * sin(i * 39 + u) * e, y + e * 98 * sin(i * 34 + u), 25 - 12 * e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
