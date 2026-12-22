from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    thin = ease(u, 7.1, 7.96)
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
        d.rect('775137/462314', 0, 1125, 1080, 48)
        d.line('D49856', 4, (0, 1128), (1080, 1128))
        d.line('FFF1DB', 2, (522, 279), (522, 1021), a=0.18)
        for side in [-1, 1]:
            x = 521 + side * 227
            yy = 542 if side < 0 else 331
            hi = 724 - yy
            r = 17 - 11 * thin
            with d.group(x, 0):
                d.oval('3F98C6', 0, 738, 204, 541, k=3, a=0.44)
                d.oval('13151A', 0, 1124, 141, 25)
                d.shape('C8F7FF/244253', (-130, 896), (130, 896), (96, 1123), (-96, 1123), a=0.39)
                d.line('C4E4ED', 6, (-130, 895), (-99, 1122), (99, 1122), (130, 895))
                fill = ease(u, 1.8, 5.7) * (1 - ease(u, 6.7, 7.49)) + ease(u, 7.52, 10.76)
                h = 1111 - 147 * fill
                w = 89 + 23 * fill
                d.shape('CD7842/7F3E21', (-w, h), (w, h), (90, 1116), (-90, 1116))
                if side > 0:
                    d.shape('78371B/26140E', (-w, h), (w, h), (90, 1116), (-90, 1116), a=1 - 0.88 * thin)
                d.oval('FFB770/9E4F25', 0, h, w, 9)
                d.line('FEF9EE', 6, (-113, 926), (-93, 1068), a=0.81)
                d.oval('C3DDDF', 0, 897, 131, 12, a=0.55)
                for b in range(3):
                    y = 881 + ((u * (1.54 - thin * 0.79) + b * 0.3333) % 1) ** 1.5 * (h - 891)
                    d.oval('FFAE62/6A2E19', 0, y, 9 - 3 * thin, 15 - 5 * thin)
                with d.group(0, 691, s=0.58):
                    xx = 0
                    top = 0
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
                d.shape('AFF8FF/519CC8/BAEEFA', (-r, yy), (r, yy), (0.68 * r, hi + yy), (-0.68 * r, hi + yy), k=1)
                for n in range(4):
                    y = yy + ((n * 0.25 + u * 0.83) % 1) ** 1.5 * (hi - 19)
                    d.line('EDFFFF', 3, (-r * 0.33, y), (-r * 0.32, y + 17))
                with d.group(0, yy, s=0.66):
                    d.line('C6723D', 75, (0, 0), (60, -87, 145, 65, 340, 15))
                    d.line('FFC892', 18, (0, -21), (60, -108, 145, 44, 340, -6))
                    d.oval('FFD996', 0, 0, 38, 17)
                    d.oval('3F2017', 0, 3, 27, 11)
                d.oval('CA804D', 0, 727, 57 + 9 * sin(u * 6), 12, k=3)
        if u > 10.55:
            with d.group(525, 538, s=0.05 + 0.95 * ease(u, 10.55, 11.12)):
                d.oval('FCE2A0/A87540', 0, 0, 98)
                d.oval('0B2733', 0, 0, 87)
                for n in range(12):
                    d.line('FED28B', 5, (65 * sin(n * tau / 12), 65 * cos(n * tau / 12)), (78 * sin(n * tau / 12), 78 * cos(n * tau / 12)))
                a = (u - 11.11) * 0.827
                d.line('FFF9D2', 8, (0, 0), (57 * sin(a), -57 * cos(a)))
                d.oval('FBD28B', 0, 0, 9)
    blit(img, text('Vòi thấp', BV_XBOLD, 45, (248, 222, 174)), 294, 236)
    blit(img, text('Vòi cao', BV_XBOLD, 45, (248, 222, 174)), 748, 236)
