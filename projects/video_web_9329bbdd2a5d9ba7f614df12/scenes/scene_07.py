from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 1.3
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        v = ease(u, z, z + 5.2)
        n = 4
        d.oval('e7e7d4', 540, 748, 142)
        d.oval('1b2d40', 540, 748, 131)
        for j in range(12):
            d.oval('83e1ee', 540 + 115 * cos(tau * j / 12), 748 + 115 * sin(tau * j / 12), 6)
        d.line('ffe46a', 9, (540, 748), (540 + 96 * sin(tau * v), 748 - 96 * cos(tau * v)))
        d.oval('fffde7', 540, 748, 12)
        for j in range(4):
            x = 540 + 211 * (j - (n - 1) / 2)
            with d.group(x, 1059, sy=0.91):
                d.rect('fff4d8', -91, -162, 182, 324)
                d.rect('527181', -82, -153, 164, 306)
                h = min(1, max(0, 3.6 * v - j))
                if h > 0.001:
                    d.rect('6cf4ff/109bd4', -82, 153 - 306 * h, 164, 306 * h)
                for l in range(1, 5):
                    d.line('f6feff', 3, (-82, 153 - l * 61), (82, 153 - l * 61), a=0.73)
    blit(img, text('60 s', BV_XBOLD, 56, (255, 221, 99)), 255, 748, ease(v, 0.91, 1))
    blit(img, text('1.800 m³', BV_XBOLD, 53, (255, 221, 99)), 854, 748, ease(v, 0.91, 1))
    blit(img, text('Thời gian mô hình', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
