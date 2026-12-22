from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    xx = 522
    top = 826
    rise = ease(t, 0.207, 0.42)
    yy = 688 - 323 * rise
    h = top + 66 - yy
    fall = (sqrt(310 * 310 + 2 * 1710 * h) - 310) / 1710
    power = 0.39 + 0.61 * rise
    with vector_layer(img) as d:
        d.rect('09171E/15323D/1B1D24', 0, 0, 1080, 1920)
        d.oval('A76636', 921, 419, 928, 943, k=3, a=0.57)
        d.oval('325A62', 60, 1010, 688, 950, k=3, a=0.57)
        for n in range(9):
            x = 143 * n - 67
            d.rect('152932/3F2E2B', x, 0, 16, 1490, a=0.22)
            d.line('DDB588', 2, (x + 19, 0), (x + 19, 1490), a=0.1)
        for n in range(6):
            d.oval('FFD29D', 104 + 344 * n % 978, 210 + n * 74, 44 + n * 53 % 68, k=3, a=0.14)
        d.rect('845131/553326/2A1818', 0, 1474, 1080, 446)
        for n in range(12):
            y = 1485 + n * 107 % 418
            d.line('FFBF7B', 2, (0, y), (1080, y + 3), a=0.09)
        d.line('EBBB7C', 4, (0, 1475), (1080, 1475), a=0.55)
        d.oval('0D202A', 513, 424, 695, 223, k=3, a=0.57)
        with d.group(xx, top):
            d.shape('B0D5E5/426677', (-276, -25), (276, -25), (47, 315), (-47, 315), a=0.38)
            d.line('C6DEE7', 12, (-276, -25), (-47, 315), (47, 315), (276, -25), a=0.89)
            d.line('F4FEFF', 4, (-257, -13), (-37, 302), (37, 302), (257, -13))
            d.oval('B4D7E1', 0, -25, 278, 24, a=0.8)
            d.oval('2C495A', 0, -26, 261, 17)
            d.shape('763B24/381B15/22141A', (-205, 63), (205, 63), (42, 306), (-42, 306))
            for n in range(66):
                y = 69 + n * 61 % 222
                x = (n * 0.614 % 1 - 0.5) * (470 - y * 1.2)
                d.oval('A76B3D/4A251D', x, y, 5 + n % 5, 5 + n % 4, a=0.78)
            d.oval('4B2418/69361E', 0, 66, 207, 22)
            d.line('F7D8B2', 6, (-241, -12), (-182, 76))
            d.rect('B0B7B8/67757C', -176, 314, 352, 23)
        for n in range(30):
            y0 = yy + n * h / 30
            y1 = yy + (n + 1) * h / 30
            w = 28 * sqrt(310 / sqrt(310 * 310 + 3420 * (y0 - yy)))
            d.line('75BED8', w, (xx, y0), (xx, y1 + 1), a=0.78)
        for j in range(7):
            dt = (u + j * 0.1) % 0.7
            if dt < fall:
                y = yy + 310 * dt + 855 * dt * dt
                d.oval('E3FBFF', xx, y, 5, 10 + 9 * dt, a=0.88)
        for n in range(3):
            z = (u * 1.78 + n * 0.333) % 1
            d.oval('CE8B51', xx, top + 70, 1 + 152 * power * z, 2 + 20 * z, a=0.67 * (1 - z))
        for n in range(27):
            z = (u * 1.6 + n * 0.265) % 1
            s = 1 if n % 2 == 0 else -1
            y = top + 74 + power * (149 + 24 * sin(n)) * sin(z * pi)
            x = xx + s * power * 148 * z
            d.oval('D7A161/542414', x, y, 6, 5)
        for n in range(12):
            v = (u * 2.2 + n * 0.237) % 1
            x = xx + (1 if n % 2 == 0 else -1) * v * (55 + n * 7) * power
            y = top + 61 - power * 310 * v * (1 - v)
            d.oval('FFE4BE', x, y, 3 + n % 4, a=0.74 * (1 - v))
        with d.group(xx, yy):
            d.line('513126', 69, (0, 0), (83, -134, 188, 169, 331, 122), (414, 96, 430, 6, 491, -85))
            d.line('C07B49', 61, (0, 0), (83, -134, 188, 169, 331, 122), (414, 96, 430, 6, 491, -85))
            d.line('FFC48D', 14, (0, -16), (83, -150, 188, 153, 331, 106), (414, 80, 430, -10, 491, -101))
            d.line('7C4025', 7, (0, 16), (83, -118, 188, 185, 331, 138), (414, 112, 430, 22, 491, -69))
            d.oval('F4BC80', 0, 0, 33, 16)
            d.oval('38231B', 0, 1, 25, 10)
            d.shape('8E482B/EEC893/67321F', (422, 168), (452, -128), (737, -128), (862, 196), (544, 209), (422, 194), k=1)
            d.line('462E25', 13, (437, -71), (779, -71))
            d.oval('AA6033', 590, -123, 141, 25)
            d.oval('FAD699', 590, -130, 128, 14)
        d.line('FFD584', 4, (221, yy), (221, top + 54), a=0.82)
        for y in [yy, top + 54]:
            d.line('FFD584', 5, (184, y), (263, y))
        d.oval('081626', 540, 1344, 607, 211, k=3, a=0.75)
        if t > 0.454:
            s = ease(t, 0.47, 0.601)
            d.line('7EE1F8', 7, (619, yy + 72), (619, yy + 72 + 290 * s), a=s)
            d.line('7EE1F8', 8, (598, yy + 38 + 290 * s), (619, yy + 72 + 290 * s), (640, yy + 38 + 290 * s), a=s)
    if t > 0.344:
        blit(img, text('Cùng lưu lượng', BV_XBOLD, 49, (255, 221, 147)), 417, 246)
