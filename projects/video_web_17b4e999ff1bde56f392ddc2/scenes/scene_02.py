from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0e0916/331b29/0c0e1b', 0, 0, 1080, 1920)
        z = 5.54
        e = ease(u, z, z + 0.78)
        f = ease(t, 0.63, 0.9)
        d.oval('d75a1c', 520, 1104, 744, 438, k=3, a=0.35)
        for j in range(22):
            d.oval('ffb660', j * 287 % 1080, 1290 - (j * 83 + 43 * u) % 753, 3 + j % 7, k=3, a=0.29)
        d.rect('10181d/344957', 151, 621, 311, 158)
        d.shape('95a9b6/222633', (462, 671), (535, 636), (535, 760), (462, 731))
        d.oval('80ddff', 533, 698, 11, 54)
        d.oval('ff5149', 208, 670, 19, a=0.62 + 0.35 * sin(9 * u))
        with d.group(903, 702, r=0.72):
            d.rect('251926', -22, 0, 44, 140)
            d.oval('f9cba0/755962', 0, -26, 49, 78)
            for i in range(6):
                d.rect('482c31', -39, -68 + i * 16, 78, 6)
        with d.group(681, 717, s=0.62):
            d.shape('fff9a3/ffb226/b95313', (-112, 35), (-178, -75, -53, -183, 78, -102), (181, -50, 116, 84, 0, 123), (-61, 73, -95, 71, -112, 35))
            d.shape('ffc137/ab4607', (0, 123), (-26, 66, -70, -9, -58, -69), (-34, -47, 32, 26, 0, 123), a=0.73)
            d.line('fff5bf', 12, (-101, -26), (-88, -79, -35, -100, -13, -96), a=0.81)
            d.line('973014', 4, (15, 108), (97, 25, 103, -23, 81, -73), a=0.56)
            d.oval('ffd68f', 2, 109, 23, 14)
        for i in range(3):
            y = 909 + i * 127
            d.line('826d73', 5, (341, y), (942, y))
            x = 485 + 178 * i
            h = ease(t, 0.72 + i * 0.1, 0.76 + i * 0.1)
            d.line('ffcf61', 6, (x, y - 42), (x, y + 42), a=h)
            d.oval('fff4c2', x, y, 14, a=h)
        d.line('ff7657', 4, (339 + 607 * ease(t, 0.55, 1), 840), (339 + 607 * ease(t, 0.55, 1), 1220))
    blit(img, text('Vỏ rách', BV_XBOLD, 44, (255, 244, 221)), 190, 909, 1)
    blit(img, text('Tiếng nổ', BV_XBOLD, 44, (255, 244, 221)), 190, 1036, 1)
    blit(img, text('Rời chảo', BV_XBOLD, 44, (255, 244, 221)), 190, 1163, 1)
    blit(img, text('Mô phỏng chậm', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
