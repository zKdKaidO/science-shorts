from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        with d.group(0, 642):
            d.rect('1F5970/0C3044', 119, -258, 842, 518)
            for j in range(6):
                x = 122 + 167 * j
                col = 'F69862' if j % 2 else '75DCEC'
                d.rect(col, x - 10, -272, 20, 546)
                for i in range(12):
                    d.rect('163952', x - 6, -239 + 43 * i, 12, 23)
            for j in range(5):
                x = 205 + 167 * j
                for i in range(8):
                    sgn = 1 if i % 2 else -1
                    y = -212 + i * 60 + 6 * sin(j + u)
                    g = ease(u, 4.54, 6.08) if sgn > 0 else ease(u, 7.18, 8.77)
                    if j % 2 == 0:
                        dx = sgn * 174 * g
                        if j == 0 and sgn < 0 or (j == 4 and sgn > 0):
                            dx = sgn * 242 * g
                    else:
                        dx = -sgn * 48
                    with d.group(x + dx + sgn * 22, y):
                        sz = 18
                        d.oval('11213C', 0, 5, sz + 4)
                        d.oval('FFD780/D77443' if sgn > 0 else 'A1F8FE/2799C6', 0, 0, sz)
                        d.line('0B2543', 6, (-sz * 0.6, 0), (sz * 0.6, 0))
                        if sgn > 0:
                            d.line('0B2543', 6, (0, -sz * 0.6), (0, sz * 0.6))
            for k in range(3):
                x = 372 + 167 * k
                for j in range(3):
                    y = 295 + (j * 49 + u * 94) % 149
                    d.oval('A4E4FC' if k == 1 else 'F2CB84', x, y, 10, 16, a=ease(u, 14.75, 17))
    if u > 15.29:
        for k in range(3):
            blit(img, text('Ít muối' if k == 1 else 'Đậm', BV_XBOLD, 40, (239, 242, 248)), 372 + k * 167, 1127)
