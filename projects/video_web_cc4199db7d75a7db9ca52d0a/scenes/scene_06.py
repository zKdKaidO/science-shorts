from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 4.27:
            with d.group(493, 876, s=1.25):
                d.shape('FFEDAC/D99954', (-296, -111), (-122, -225), (306, -193), (367, -116), (186, -8), (-271, -7))
                d.shape('9A551D/E59541', (182, -9), (367, -116), (363, 65), (178, 176))
                d.shape('FACC72/B76126', (-296, -111), (189, -28), (178, 176), (-304, 84))
                for i in range(87):
                    x = 448 * (i * 791 % 883 / 883)
                    y = 144 * (i * 597 % 731 / 731)
                    r = 7 + 5 * cos(i * 4)
                    d.oval('884D25/CC803A', x - 277, y - 83 + x * 0.169, r, r * 0.94)
                    d.oval('B8762A/FFD780', x - 227 + y * 0.84, -118 - y * 0.52 + x * 0.141, r, r * 0.43)
                d.oval('5982B5', 22, -118, 111 * ease(u, 1.25, 3.73) + 1, 51 * ease(u, 1.21, 3.76) + 1, a=0.61)
            if u < 1.38:
                with d.group(501, 324 + 414 * ease(u, 0.13, 1.47), s=1.45):
                    d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                    d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                    d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                    d.oval('F4FFFE', -7, -36, 5, 4)
                    d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
        else:
            with d.group(539, 720, s=0.99):
                for j in range(18):
                    a = j * 4.81
                    x = -418 + j * 89 % 791
                    y = -245 + j * 47 % 458
                    if j % 2:
                        pts = [(-439 + i * 48, y + 65 * sin(0.61 * i + a) + 19 * cos(a + 0.81 * i)) for i in range(19)]
                    else:
                        pts = [(x + 41 * sin(0.54 * i + a) + 19 * cos(0.66 * i), -302 + i * 34) for i in range(19)]
                    d.line('745333', 19, *pts, a=0.62)
                    d.line('F3CF8C', 13, *pts)
                    d.line('FFF6C9', 6, *pts)
                t = u
                for j in range(26):
                    gold = j % 3 == 1
                    stay = gold or j == 6 or j == 17
                    f = ease(t, 3.89 + j * 0.157, 11.83 + j * 0.147)
                    idx = j % 9 * 2 + 1
                    a = idx * 4.81
                    q = 3 + j * 11 % 13
                    xx = -439 + 48 * q
                    yy = -245 + idx * 47 % 458 + 65 * sin(0.61 * q + a) + 19 * cos(a + 0.81 * q)
                    src = -235 + j * 17
                    x = -627 + 1233 * f
                    y = src + 22 * sin(t + j)
                    s = ease(t, 8.13 + j * 0.17, 10.63 + j * 0.18) if stay else 0
                    x += (xx - x) * s
                    y += (yy - y) * s
                    if f > 0:
                        d.oval('FFEC6D' if gold else 'E68151', x, y, 54, k=3, a=0.57 * s)
                        with d.group(x, y, s=0.86):
                            if gold:
                                d.oval('FFF8B1/FFBD2D/C7750E', 0, 0, 27)
                                d.oval('FFFBCE', -9, -12, 7)
                            else:
                                d.oval('F5BDA7/CF7049/733526', 0, 0, 23)
                                d.oval('FFE4CA', -9, -9, 6)
    if u > 10.22:
        blit(img, text('Đồng', BV_XBOLD, 46, (253, 170, 127)), 323, 1118)
    if u > 12.14:
        blit(img, text('Vàng', BV_XBOLD, 46, (255, 221, 113)), 761, 1118)
