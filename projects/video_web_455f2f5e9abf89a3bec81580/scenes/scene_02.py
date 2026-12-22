from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    slide = ease(t, 0.354, 0.636)
    top = 773
    xx = 493 + 1279 * (1 - slide)
    yy = 641 - 253 * ease(t, 0.655, 0.894)
    lift = 31 * sin(pi * ease(t, 0.07, 0.234))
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
        with d.group(521 - 1033 * slide, 1467):
            d.oval('1C0C0A', 0, 14, 348, 36, k=3)
            d.shape('6792A3/B9CBD4/5B7076', (-215, -593), (-162, -642), (162, -642), (215, -593), (215, -3), (-215, -3), a=0.35, k=1)
            d.rect('461E13/2B110B', -192, -438, 384, 415)
            for n in range(105):
                x = n * 241 % 335 - 169
                y = -51 - n * 67 % 368
                with d.group(x, y, r=sin(n * 37.14) * 2):
                    d.oval('A1663F/4E291C/251212', 0, 0, 25, 17)
                    d.line('311110', 4, (-17, 0), (-12, -11, 12, 11, 17, 0))
            d.line('C0E6F8', 8, (-214, -603), (-214, 0), (214, 0), (214, -603))
            d.rect('DEEFF3', -183, -543, 21, 489, a=0.24)
            d.rect('E3B277/AC6740/62331C', -193, -694 - lift, 386, 68)
            d.oval('FFD6A0', 0, -694 - lift, 192, 22)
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
        if t > 0.68:
            b = ease(t, 0.68, 0.84)
            d.line('F9C671', 6, (216, yy), (354, yy), (xx - 47, yy), a=b)
            d.line('F9C671', 6, (216, top + 63), (xx - 208, top + 63), a=b)
            d.line('F9C671', 7, (249, yy + 4), (249, top + 61), a=b)
            for (h, sign) in [(yy, 1), (top + 63, -1)]:
                d.line('F9C671', 8, (233, h + sign * 29), (249, h + sign * 4), (265, h + sign * 29), a=b)
        d.oval('101521', 539, 1343, 632, 225, a=slide * 0.55, k=3)
