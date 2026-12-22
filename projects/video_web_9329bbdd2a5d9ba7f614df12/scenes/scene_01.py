from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 7.2
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        v = 0
        n = 3
        d.rect('1b96b6/056891', 0, 614, 1080, 262)
        for i in range(20):
            x = 38 + (u * 107 + i * 269) % 1008
            y = 639 + 59 * (i % 4)
            d.line('9adfdc', 5, (x, y), (x + 63, y), a=0.65)
        for x in [244, 833]:
            d.rect('bbbcae/565c62', x - 51, 614, 102, 262, k=1)
        d.rect('dbb28e/614437', 0, 696, 1080, 103)
        d.oval('e7e7d4', 540, 748, 142)
        d.oval('1b2d40', 540, 748, 131)
        for j in range(12):
            d.oval('83e1ee', 540 + 115 * cos(tau * j / 12), 748 + 115 * sin(tau * j / 12), 6)
        d.line('ffe46a', 9, (540, 748), (540 + 96 * sin(tau * v), 748 - 96 * cos(tau * v)))
        d.oval('fffde7', 540, 748, 12)
        for j in range(3):
            x = 540 + 211 * (j - (n - 1) / 2)
            with d.group(x, 1047, sy=0.8):
                d.rect('fff4d8', -91, -162, 182, 324)
                d.rect('527181', -82, -153, 164, 306)
                h = min(1, max(0, 3.6 * v - j))
                if h > 0.001:
                    d.rect('6cf4ff/109bd4', -82, 153 - 306 * h, 164, 306 * h)
                for l in range(1, 5):
                    d.line('f6feff', 3, (-82, 153 - l * 61), (82, 153 - l * 61), a=0.73)
    blit(img, text('1 phút?', BV_XBOLD, 36, (255, 243, 161)), 540, 801, 1)
    blit(img, text('Thời gian mô hình', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
