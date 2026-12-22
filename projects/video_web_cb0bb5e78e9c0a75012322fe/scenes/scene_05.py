from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('06121c/253744/080f17', 0, 0, 1080, 1920)
        z = 4.94
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(25):
            x = i * 43
            d.line('53767e', 2, (x, 1237), (x, 915), (x + 132, 762), (x + 132, 574), a=0.31)
            d.oval('8da09e', x, 1237, 7, a=0.42)
        for j in range(4):
            n = [8, 4, 2, 1][j]
            for i in range(8):
                if i < n:
                    x = 540 + (i - (n - 1) / 2) * (108 * [1, 2, 4, 8][j])
                    y = 663 + 170 * j
                    a = ease(t, 0.23 * j, 0.23 * j + 0.095)
                    if j > 0:
                        for h in [-1, 1]:
                            d.line('e3be76', 4, (x + 27 * h * [1, 2, 4, 8][j], y - 139), (x, y - 31), a=a)
                    d.oval('172733', x, y, 42)
                    d.oval('ffac3b', x, y, 68, k=3, a=a)
                    d.oval('fff7b3/e39a2d', x, y, 33, a=a)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
