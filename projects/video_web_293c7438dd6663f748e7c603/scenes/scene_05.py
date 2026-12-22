from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 11.2
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        d.rect('46665e/205048', 79, 625, 922, 620)
        for j in range(3):
            d.oval('f1d5ad', 540, 984, 447 - 30 * j, 207 - 26 * j)
            d.oval('b15236' if j < 2 else '356451', 540, 984, 442 - 30 * j, 202 - 26 * j)
        a = 3 * t * tau
        for j in range(2):
            x = 540 + 243 * sin(10 * t) * ease(t, 0.39, 0.68) if j else 540 + 411 * sin(a)
            y = 714 if j else 987 - 170 * cos(a)
            d.oval('040f24', x, y + 12, 53, 12, k=3, a=0.8)
            d.oval('fdd2a1', x, y - 79, 22)
            d.line('ffb771' if j else '86efff', 36, (x, y - 55), (x, y - 29))
            for h in [-1, 1]:
                d.line('f5daae', 11, (x, y - 29), (x + h * (24 + 8 * sin(27 * u)), y))
                d.line('f5daae', 10, (x, y - 49), (x + h * 37, y - 81 + 14 * sin(24 * u)))
        d.line('fff687', 4, (540, 723), (540, 889))
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
