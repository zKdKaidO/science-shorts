from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 13.56
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        v = 1 - ease(t, 0.22, 0.87)
        opacity = 1 - f
        with d.group(540, 914, s=0.935):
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
        d.oval('1e4436', 540, 914, 291, a=f * 0.94)
        for j in range(4):
            d.line('96a362', 4, (373 + 37 * j, 708), (326 + 44 * j, 923, 533 + 34 * j, 856, 563 + 30 * j, 1103), a=0.68 * f)
        d.line('9fceeb', 10, (745, 739), (648, 867, 746, 971, 716, 1112), a=0.7 * f)
        d.shape('cab580', (453, 960), (473, 873, 580, 821, 623, 960), a=f)
        d.oval('102d34', 540, 943, 39, 30, a=f)
        d.oval('fff49e', 540, 928, 131, k=3, a=f)
        d.oval('fda348', 540, 928, 26, a=f)
    blit(img, text('Hang Bracken', BV_XBOLD, 47, (255, 239, 158)), 540, 1041, f)
    blit(img, text('7 giờ sáng', BV_XBOLD, 53, (255, 223, 174)), 540, 777, f)
    blit(img, text('Radar · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
