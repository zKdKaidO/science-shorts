from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('040c21/133753/071429', 0, 0, 1080, 1920)
        d.oval('158ace', 516, 900, 820, 560, k=3, a=0.35)
        for j in range(45):
            d.oval('bddbfa', (417 * j + 64 * t) % 1080, j * 379 % 1864, 1 + j % 3, a=0.32 + 0.19 * cos(j + u))
        e = ease(u, 6, 7.9)
        h = ease(t, 0.61, 0.84)
        for j in range(2):
            with d.group(302 + 470 * j, 1080):
                d.shape('f8e8b0/73584d', (-197, -214), (-11, -422), (128, -275), (163, -314), (199, -210), a=1 - 0.86 * e)
                d.rect('a88556/684236', -197, -206, 398, 366)
                d.rect('49d0ff', -180, -212, 220 + 64 * j, 18, a=1 - 0.89 * h)
                for i in range(28):
                    d.oval('6fdfee', i * 77 % 344 - 170, -162 + i * 37 % 128, 6 + 3 * j, a=0.74 * (1 - h))
                d.rect('78dfff/106ba8', -196, -10 + 65 * j, 396, 169 - 65 * j)
                d.line('ffdc79', 4, (-196, -10), (199, -10), a=h)
    blit(img, text('Tháng A', BV_XBOLD, 40, (255, 244, 221)), 304, 604, 1)
    blit(img, text('Tháng B', BV_XBOLD, 40, (255, 244, 221)), 770, 604, 1)
    blit(img, text('Nước ngầm', BV_XBOLD, 39, (8, 53, 92)), 300, 1156, h)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
