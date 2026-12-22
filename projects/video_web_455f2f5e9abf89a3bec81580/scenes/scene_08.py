from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    pan = ease(u, 8.47, 9.21)
    split = ease(u, 5.08, 6.68)
    cups = ease(u, 11.97, 13.42)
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
        if cups < 1:
            with d.group(-1270 * cups, 305 * pan):
                xx = 497
                yy = 509 - 208 * ease(u, 1.05, 3.36)
                top = 832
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
                for m in range(10):
                    z = (m * 0.1 + u * 1.04) % 1
                    y = yy + (895 - yy) * z ** 1.46
                    radius = 23 - 12 * z + 6 * sin(41 * z - 9 * u) * split
                    d.oval('BEF5FD/60B9DF', xx, y, radius, 20 + 8 * z)
                    d.oval('F1FFFD', xx - 4, y - 7, 4, 7)
                end = 897 - split * (282 + 16 * sin(u * 8))
                d.shape('DDFCFC/6AC0D7/C2EFF8', (xx - 25, yy), (xx + 25, yy), (xx + 12, end), (xx - 12, end), k=1)
                d.line('E4FFFF', 5, (xx - 12, yy), (xx - 7, end))
                d.oval('FFA95E', xx, 903, 96 + 9 * sin(u * 17), 20, k=3, a=0.83)
                for n in range(17):
                    f = (u * 0.79 + n * 0.33) % 1
                    x = xx + sin(23 * n) * (15 + f * 99)
                    y = 905 + 128 * f
                    r = 7 + n % 5
                    d.oval('E8FCFF', x, y, r, a=split * (1 - f * f))
                    d.oval('714231', x + 1, y + 1, r - 3, a=split * (1 - f * f))
                    d.oval('FFFFFF', x - 2, y - 2, 2, a=split * (1 - f * f))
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
        if cups > 0:
            for side in [-1, 1]:
                x = 507 + side * (219 + 852 * (1 - cups))
                y = 1274 + side * 41
                with d.group(x, y, s=0.793):
                    d.oval('0A1520', 6, 164, 292, 47, k=3, a=0.9)
                    d.oval('F3E4CB/AC9280/6A5946', 0, 138, 276, 54)
                    d.oval('AB8973/FFF0D9', 0, 131, 253, 42)
                    d.oval('D0B494', 0, 131, 184, 28)
                    d.line('E3D4B3', 29, (166, -40), (299, -120, 322, 53, 168, 71))
                    d.shape('DCC7A9/FFFAEA/B6A183', (-199, -87), (199, -87), (190, 53, 128, 118, 68, 130), (-68, 130), (-128, 118, -190, 53, -199, -87), k=1)
                    d.oval('FFFDE6', 0, -87, 199, 54)
                    d.oval('BAA890', 0, -87, 182, 47)
                    d.oval('BD7540/622A1A/291718', 0, -80, 175, 41)
                    d.oval('391B12/783E26', 1, -83, 160, 32, a=0.61)
                    d.line('EEA05C', 5, (-128, -91), (-97, -109, -70, -109, -30, -110))
                    d.line('FFFFFA', 9, (-161, -16), (-153, 19, -157, 24, -112, 69), a=0.68)
                    for n in range(3):
                        b = (u * 0.38 + n * 0.31) % 1
                        h = -140 - 402 * b
                        xx = 75 * (n - 1) + 27 * sin(6 * b + n)
                        d.line('FFF6E0', 10 + 13 * b, (xx, h), (xx - 48, h - 70, xx + 71, h - 73, xx + 3, h - 183), a=sin(b * pi) * 0.41)
        if u > 16.74:
            d.oval('FDB865', 525, 754, 170, k=3, a=0.22 * ease(u, 16.75, 17.55))
    if u > 16.74:
        blit(img, text('?', BV_XBOLD, 121, (255, 223, 160)), 525, 757 + 9 * sin(u * 3))
