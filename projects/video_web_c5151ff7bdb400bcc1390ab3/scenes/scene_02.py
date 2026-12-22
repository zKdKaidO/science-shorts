from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 3.26
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        for h in range(2):
            v = ease(t, 0.08, 0.54) if h == 0 else 1 - ease(t, 0.53, 0.95)
            opacity = 1 if h == 0 else 1
            with d.group(298 + h * 484, 951, s=0.716):
                d.oval('3f897f', 0, 0, 318)
                d.oval('06202a', 0, 0, 314)
                for j in range(3):
                    d.oval('286866', 0, 0, 97 * (j + 1))
                    d.oval('082936', 0, 0, 97 * (j + 1) - 2)
                for i in range(12):
                    a = tau * i / 12
                    d.line('53a681', 2, (0, 0), (311 * cos(a), 311 * sin(a)), a=0.31)
                with d.group(0, 0, r=u * 1.3):
                    d.shape('58f493', (0, 0), (310, 0), (292, -96), a=0.13)
                    d.line('85ffb0', 4, (0, 0), (310, 0))
                for i in range(98):
                    a = i * 2.4 + 0.27 * u
                    r = (29 + 218 * v) * (1 + 0.15 * sin(i * 2.61))
                    d.oval('79f487' if i % 4 else 'f8e75b', r * cos(a), r * sin(a), 9 + i % 10, 5 + i % 13, a=opacity * 0.87)
                d.oval('fffbdd', 0, 0, 11)
    blit(img, text('9/7/2020', BV_XBOLD, 43, (254, 225, 151)), 297, 639, 1)
    blit(img, text('10/7/2020', BV_XBOLD, 43, (143, 233, 255)), 785, 639, 1)
    blit(img, text('Radar · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
