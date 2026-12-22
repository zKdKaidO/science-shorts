from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    pan = ease(u, 7.45, 8.95)
    slide = ease(u, 12.2, 13.7)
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
        if slide < 1:
            by = 1025 - pan * 208
            with d.group(-1420 * slide, by):
                d.oval('3CA2C3', 535, -22, 949, 522, k=3, a=0.8)
                for n in range(17):
                    h = n * 73 % 629 - 347
                    x = (n * 267 + u * 115 + max(u - 3.5, 0) * 195) % 1560 - 275
                    d.line('B6F5FF', 4, (x, h), (x + 92, h - 38, x + 120, h + 37, x + 224, h - 12), a=0.43)
                f = ease(u, 0.36, 3.1)
                d.oval('FFC064', 557, -4, 290 + 154 * f, 356, k=3, a=0.84 * f)
                for n in range(47):
                    a = (u * 0.06 + max(0, u - 3.83) * 0.29 + n * 0.917) % 1
                    x = 486 + a * (312 + 402 * ease(u, 4.2, 6.7))
                    h = 216 * cos(n * 41) + a * 44 * sin(a * 7 + n)
                    d.oval('FFE684/D37724', x, h, 6 + n % 7, a=f * (1 - a * a))
                with d.group(325, 6, r=-0.16 + 0.13 * sin(u * 0.91)):
                    d.shape('B86637/713519/361812', (90, -291), (231, -210), (248, -104), (187, -57), (239, 76), (107, 225), (-150, 277), (-226, 158), (-207, -69), (-138, -242))
                    d.shape('D48751/82401F', (-133, -228), (69, -265), (205, -190), (43, -146), (-4, -4), (-175, 88))
                    d.line('361914', 23, (121, -249), (40, -133), (78, -1), (-32, 90), (-61, 177))
                    d.line('F6995E', 6, (137, -246), (60, -128), (92, 4), (-15, 94))
                    d.line('391710', 15, (72, -9), (138, -44), (202, -34))
                    for n in range(41):
                        x = sin(n * 73) * (113 + n % 49)
                        y = cos(n * 8.13) * 175
                        d.oval('4D2418/180E13', x, y, 4 + n % 9, 6 + n % 7, a=0.55)
        if slide > 0:
            with d.group(470 + 1301 * (1 - slide), 931, s=1.35):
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
            lift = ease(u, 13.71, 14.95) * (1 - ease(u, 15.69, 17))
            with d.group(490 + 1321 * (1 - slide), 578 + 236 * lift):
                d.oval('7CD3F2', 0, 0, 45, 15, k=3, a=0.41)
                d.shape('DBFDFF/5F989C/AFDADE', (-33, -286), (33, -286), (28, -60), (9, 0), (-9, 0), (-28, -60), k=1)
                d.oval('3B555F/152932', 0, -285, 61, 76)
                d.rect('42626E/153640', -59, -254, 118, 29)
                d.line('F0FFFF', 5, (-22, -207), (-19, -91))
                j = ease(u, 15.16, 16.15)
                d.shape('9C4B27/522113', (-9, -4), (9, -4), (23, -49 - 122 * j), (-23, -49 - 122 * j), a=j)
                for n in range(5):
                    d.line('205A68', 5, (10, -82 - n * 28), (26, -82 - n * 28))
                d.oval('BA612F/321617', 0, 9, 12, 16, a=j)
