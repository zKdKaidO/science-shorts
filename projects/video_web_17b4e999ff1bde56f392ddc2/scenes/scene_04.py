from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0e0916/331b29/0c0e1b', 0, 0, 1080, 1920)
        z = 12.9
        e = ease(u, z, z + 0.78)
        f = ease(t, 0.63, 0.9)
        d.oval('d75a1c', 520, 1104, 744, 438, k=3, a=0.35)
        for j in range(22):
            d.oval('ffb660', j * 287 % 1080, 1290 - (j * 83 + 43 * u) % 753, 3 + j % 7, k=3, a=0.29)
        with d.group(540, 916, s=1.98):
            d.shape('fff9a3/ffb226/b95313', (-112, 35), (-178, -75, -53, -183, 78, -102), (181, -50, 116, 84, 0, 123), (-61, 73, -95, 71, -112, 35))
            d.shape('ffc137/ab4607', (0, 123), (-26, 66, -70, -9, -58, -69), (-34, -47, 32, 26, 0, 123), a=0.73)
            d.line('fff5bf', 12, (-101, -26), (-88, -79, -35, -100, -13, -96), a=0.81)
            d.line('973014', 4, (15, 108), (97, 25, 103, -23, 81, -73), a=0.56)
            d.oval('ffd68f', 2, 109, 23, 14)
            h = 1
            d.oval('fff8df/f6c761', 0, -7, 112, 96, a=h)
            for i in range(12):
                a = tau * i / 12
                d.oval('82daff/247aaa', 69 * cos(a), 54 * sin(a) - 5, 9, a=h * (1 - e))
                dist = 36 * ease(t, 0.04, 0.44)
                with d.group(0, -7, r=a):
                    d.line('ba2b17', 4, (30, 0), (43 + dist, 0), a=1 - e)
                    d.shape('ba2b17', (51 + dist, 0), (39 + dist, -6), (39 + dist, 6), a=1 - e)
            d.line('692321', 7, (33, -32), (32, -74), (55, -87), (47, -118), a=e)
            for j in range(17):
                v = (u * 0.79 + j / 17) % 1
                d.oval('fff7cc', 46 + 26 * v * sin(j * 4), -96 - 91 * v, 8 + 22 * v, k=3, a=e * (1 - v))
            if e > 0.01:
                with d.group(0, -5, s=e):
                    for i in range(13):
                        a = i * 2.42
                        xx = (48 + i * 6) * cos(a)
                        yy = (55 + 4 * i) * sin(a)
                        d.oval('fffcea/ffe6ae/b67036', xx, yy, 72 + 13 * sin(i * 98), 65)
                        d.oval('fffff7', xx - 14, yy - 22, 43, 24, k=3, a=0.95)
    blit(img, text('≈ 180 °C', BV_XBOLD, 56, (255, 220, 149)), 211, 1200, ease(t, 0.45, 0.63))
    blit(img, text('Mô phỏng chậm', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
