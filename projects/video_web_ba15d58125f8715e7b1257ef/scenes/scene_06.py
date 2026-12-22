from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    hot = ease(t, 0.05, 0.267)
    cond = ease(t, 0.383, 0.532)
    pan = ease(t, 0.537, 0.68)
    slip = ease(t, 0.544, 0.704)
    run = ease(t, 0.697, 0.777)
    drip = ease(t, 0.78, 0.835)
    with vector_layer(img) as d:
        d.rect('091C33/26516A/0B1D34', 0, 0, 1080, 1920)
        d.oval('FFD88D', 34, 237, 670, 730, a=hot * 0.62, k=3)
        with d.group(0, 308 * pan):
            for j in range(3):
                b = 120 + j * 190
                d.line('FFD389', 13, (0, b), (255, b + 161), a=hot * 0.63 * (1 - pan))
                d.shape('FFF7C1', (258, b + 161), (197, b + 150), (220, b + 110), a=hot * (1 - pan))
            d.rect('1B2934/466376/0C131D', 254, 243, 100, 604, k=1)
            for j in range(5):
                z = 337 + j * 107
                a = ease(t, 0.189 + 0.038 * j, 0.477 + 0.033 * j)
                d.oval('3C535F/1F2638/151720', 355, z, 73 - 27 * a, 56)
                d.oval('F39356', 351, z, 94, 68, a=hot * 0.44, k=3)
                for n in range(3):
                    q = ease(t, 0.15 + j * 0.017 + n * 0.03, 0.328 + j * 0.022 + n * 0.045)
                    x = 376 + q * 361
                    y = z + 24 * sin(n + j + 2.3 * q)
                    d.oval('74D6F8', x, y, 18, k=3, a=0.38 * (1 - q))
                    d.oval('ABF5FF', x, y, 5 + n % 3, a=1 - q)
            d.rect('40647A/CAF7FF/236886', 752, 231, 42, 640, k=1)
            d.line('C4F8FF', 6, (752, 223), (752, 860))
            d.line('47657D', 32, (795, 857), (598, 923), (598, 968))
            d.line('A2C9DD', 6, (795, 867), (604, 929), (604, 968))
            d.oval('03182E', 598, 967, 14, 4)
            for n in range(8):
                a = ease(t, 0.31 + n * 0.017, 0.452 + n * 0.016)
                b = ease(t, 0.479 + n * 0.009, 0.567 + n * 0.005)
                y = (287 + n * 61) * (1 - b) + 655 * b
                r = 8 + n % 3 * 3
                d.oval('55BEEC/168CBF', 748 - r, y, r, r * 1.22, a=a * (1 - slip))
                d.oval('E8FFFF', 743 - r, y - 2, 4, a=a * (1 - slip))
            x = 726 - 126 * run
            y = 655 + 205 * slip + 97 * run + 235 * drip * drip
            r = 19 * ease(t, 0.489, 0.574) + 6
            if 0.502 < t < 0.835:
                d.oval('BFFAFF/45A9DC/0B6A9A', x, y, r * (1 - 0.54 * run), r * 1.4)
                d.oval('EDFFFF', x - 5, y - 10, 5)
            with d.group(598, 1197):
                d.oval('091C29', 0, 11, 142, 24, k=3, a=0.85)
                d.shape('91B9DB/497184', (-138, -185), (-110, 0), (110, 0), (138, -185), a=0.41)
                d.line('DDF9FF', 9, (-138, -185), (-110, 0), (110, 0), (138, -185))
                d.oval('87CFED', 0, -185, 141, 16, a=0.68)
                d.oval('2B566B', 0, -185, 130, 11)
                d.line('F5FDFF', 10, (-106, -153), (-87, -35), a=0.67)
                for n in range(2):
                    a = ease(t, 0.835 + n * 0.043, 0.98 + n * 0.011)
                    d.oval('ADE9FF', 0, -5, 3 + 95 * a, 2 + 13 * a, a=0.86 * (1 - a))
                d.oval('54C3E9', 0, -7, 80 * ease(t, 0.836, 0.919) + 1, 9, a=ease(t, 0.835, 0.89))
        d.oval('0B1C35', 530, 402, 658, 210, a=0.88 * pan, k=3)
    if 0.14 < t < 0.532:
        blit(img, text('Gel nóng', BV_XBOLD, 40, (255, 205, 124)), 325, 939)
        blit(img, text('Kính mát', BV_XBOLD, 40, (155, 239, 255)), 845, 907)
