from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 6.16:
            t = ease(u, 2.74, 4.41)
            with d.group(526 - 264 * t, 1113, s=1.91 - 0.93 * t):
                d.oval('020B15', 21, 161, 179, 42, k=3)
                d.shape('87C6D4/326378', (-77, -198), (-75, -106), (-132, -64, -137, -36, -137, 119), (-136, 185, 135, 185, 137, 119), (137, -39, 133, -63, 76, -106), (77, -198), a=0.76)
                d.shape('FFF5BA/E6C876/CE9147', (-119, -51), (-129, -17, -129, 56, -124, 123), (-119, 169, 117, 170, 124, 123), (129, 50, 129, -22, 119, -51))
                d.oval('FFF7CA/F2DA91', 0, -49, 119, 24)
                for j in range(21):
                    d.oval('FFF3CF', 90 * sin(j * 13), -51 + 12 * cos(j), 4 + j % 7, 5)
                d.line('CDFAFF', 13, (-55, -168), (-55, -94), (-114, -48, -106, 13, -106, 99), a=0.62)
                d.oval('D2F3F9', 0, -197, 88, 21)
                d.oval('245267', 0, -197, 75, 15)
                d.line('E1F7EF', 6, (121, -23), (122, 123))
            if t > 0.01:
                with d.group(659, 1149, s=t):
                    d.oval('FFF8C4/CB8B49', 0, 0, 297)
                    for j in range(6):
                        a = j * 2.399
                        x = 160 * cos(a + 0.09 * u)
                        y = 162 * sin(a + 0.09 * u)
                        d.line('8D512E', 16, *[(x + 47 * sin(0.31 * i) + 24 * cos(0.61 * i), y + 49 * cos(0.31 * i) + 21 * cos(0.71 * i)) for i in range(27)])
        elif u < 9.71:
            t = ease(u, 6.34, 8.96)
            for j in range(7):
                d.line('FFE4AC', 14, *[(541 + (0.6 + 6 * t) * (i - 60) + 23 * cos(j + i * 0.3), 772 + 98 * j + 51 * sin(j * 2 + i * 0.16) + 29 * cos(i * 0.5) * (1 - t)) for i in range(121)])
        elif u < 12.37:
            with d.group(491, 1086, s=1.06 + 0.32 * ease(u, 10.11, 12.24)):
                d.shape('FFEDAC/D99954', (-296, -111), (-122, -225), (306, -193), (367, -116), (186, -8), (-271, -7))
                d.shape('9A551D/E59541', (182, -9), (367, -116), (363, 65), (178, 176))
                d.shape('FACC72/B76126', (-296, -111), (189, -28), (178, 176), (-304, 84))
                for i in range(87):
                    x = 448 * (i * 791 % 883 / 883)
                    y = 144 * (i * 597 % 731 / 731)
                    r = 7 + 5 * cos(i * 4)
                    d.oval('884D25/CC803A', x - 277, y - 83 + x * 0.169, r, r * 0.94)
                    d.oval('B8762A/FFD780', x - 227 + y * 0.84, -118 - y * 0.52 + x * 0.141, r, r * 0.43)
        else:
            with d.group(543, 1104, s=0.98 + 0.18 * ease(u, 12.51, 17.1)):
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
                for j in range(15):
                    t = (u * 0.37 + 0.31 * j) % 1
                    x = -417 + 816 * t
                    y = 209 * sin(4 * t + j * 5)
                    d.oval('8DE0F4', x, y, 12, 9, a=0.95 * ease(u, 14.23, 15.72))
