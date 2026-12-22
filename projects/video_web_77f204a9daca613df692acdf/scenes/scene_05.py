from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 7.42
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        d.rect('7addf1/14819e', 85, 804, 911, 382)
        d.line('c9fffe', 13, (78, 655), (78, 1184), (1003, 1184), (1003, 655))
        d.line('ffffff', 4, (81, 803), (341, 777, 791, 837, 1001, 803))
        for i in range(61):
            x = 122 + i * 79 % 748
            y = 962 + i * 37 % 161 + 12 * cos(i + u)
            with d.group(x, y, r=0.66 * sin(i * 85 + u * 0.57), s=0.88):
                d.line('fff1c7', 8, (-24, -19), (36, -7, 4, 26, 78, 0))
        for j in range(13):
            y = 1140 - (j * 191 + 109 * u) % 375
            x = 156 + 62 * j
            with d.group(x, y, s=0.56):
                d.oval('daffff', 0, 0, 48, a=0.93)
                d.oval('84dfee/27869b', 0, 0, 44)
                d.oval('ffffff', -19, -24, 13, 7, a=0.95)
                if j < 13:
                    d.oval('0d111c', 31, 31, 19, a=e)
        y = 1095 - 126 * ease(t, 0.07, 0.39) - 263 * ease(u, z + 1.55, z + 5.1)
        with d.group(541, y, s=1.41):
            d.oval('daffff', 0, 0, 48, a=0.93)
            d.oval('84dfee/27869b', 0, 0, 44)
            d.oval('ffffff', -19, -24, 13, 7, a=0.95)
        d.oval('101923', 431 + 60 * e, 998 + (y + 45 - 998) * e, 23)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
