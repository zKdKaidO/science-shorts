from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 3.04
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        v = ease(t, 0.12, 0.55) * (1 - ease(t, 0.84, 0.99))
        d.rect('495890/ffb372', 0, 598, 1080, 643)
        d.oval('ffe989', 855, 812 + 203 * v, 94)
        d.shape('3a2631/201f37', (0, 853), (244, 792), (520, 944), (878, 858), (1080, 1020), (1080, 1266), (0, 1266))
        d.oval('090c19', 328, 1111, 180, 129)
        for j in range(43):
            a = j * 2.4 + 0.71 * u
            r = 42 + 206 * (j * 17 % 43) / 43
            x = 323 + v * (216 + 1.58 * r * cos(a))
            y = 1106 - v * (285 + 132 * sin(a) + 48 * cos(j))
            with d.group(x, y, s=0.18 + j % 7 * 0.059):
                for h in [-1, 1]:
                    a = 31 * sin(17 * u + j * 7)
                    d.shape('101020', (0, 0), (h * 34, -35, h * 68, a), (h * 41, a - 8, h * 32, a + 27), (h * 17, 6, h * 8, 25), (0, 10))
                    d.shape('0c0d16', (0, 5), (h * 9, -24), (h * 12, 11))
                d.oval('10121a', 0, 5, 10, 20)
    blit(img, text('Minh họa · hang Bracken', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
