from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061A2C/12516A/061B34', 0, 0, 1080, 1920)
        d.oval('58D7D5', 370, 842, 890, 828, k=3, a=0.42)
        for i in range(27):
            x = (i * 317 + 18 * sin(u + i)) % 1110
            y = (i * 173 + 110 - 27 * u) % 1930
            d.oval('ACE1DB', x, y, 2 + i % 5, k=3, a=0.29)
        d.rect('76A4B8', 0, 0, 1080, 1920, k=4, a=0.083)
        shift = ease(u, 9.48, 10.35)
        fade = ease(u, 7.38, 8.27)
        with d.group(509, 1060 - 325 * shift, r=-0.12 + 0.09 * shift, s=1.03):
            if fade < 1:
                d.rect('E3B977/AA7963', -543, -451, 1086, 902)
                for i in (-1, 1):
                    for j in (-1, 1):
                        with d.group(i * 270, j * 241):
                            d.rect('EFCF98', -145, -117, 290, 234)
                            d.rect('A94F3C/773C31', -123, -99, 246, 192)
                            for row in range(8):
                                d.line('F6A563', 6, (-121, -88 + 22 * row), (121, -88 + 22 * row), a=0.53)
                d.rect('3B4148', -90, -451, 180, 902)
                d.rect('3B4148', -543, -85, 1086, 170)
                for i in range(11):
                    d.rect('F7DEB0', -4, -406 + i * 80, 9, 31)
                    d.rect('F7DEB0', -427 + i * 80, -5, 31, 9)
                with d.group(246, -226, r=-0.42):
                    d.oval('652E23', 7, 14, 195, 92, k=3)
                    d.oval('FCE294/E2993D/AE5017', 0, 0, 168, 67)
                    for j in range(5):
                        x = -110 + 52 * j
                        d.line('91411B', 18, (x, -46), (x + 48, -20, x + 16, 33))
                        d.line('FFE7A4', 9, (x - 7, -48), (x + 32, -19, x + 12, 25))
                for j in range(3):
                    z = (u * 0.42 + j / 3) % 1
                    with d.group(200 - 263 * z, -170 + 204 * z, s=0.59 + z):
                        d.line('FFF9C7', 7, (0, 0), (-76, -15, 49, -52, -21, -84), a=sin(z * pi) * ease(u, 2.29, 2.87))
                d.oval('FFE392', 0, 232 * (1 - ease(u, 0.6, 5)), 22)
                d.oval('FFE69B', 0, 0, 90, 90, k=3, a=ease(u, 5.1, 6.4) * (0.65 + 0.28 * sin(u * 4)))
            if fade > 0.001:
                d.rect('0E4658', -561, -469, 1122, 938, a=fade)
                for j in range(13):
                    d.line('B5E7E3', 4, *[(-520 + 26 * i, 67 * j - 410 + 19 * sin(i * 0.44 + u * 1.4 + j * 0.56)) for i in range(41)], a=0.26 * fade)
        if u > 8.27:
            drive = 0.35
            lift = 0.24
            ph = u * 3.68
            with d.group(502 + 71 * sin(0.72 * u), 756 + 153 * (1 - shift) + 105 * sin(0.5 * u), s=0.63 * ease(u, 8.27, 9.14), r=0.66):
                d.oval('09253B', 19, 36, 205, 242, k=3, a=0.72)
                for side in (-1, 1):
                    with d.group(64 * side, 111, r=side * (-0.22 + 0.16 * cos(ph + 0.8)), s=side, sy=1):
                        d.shape('483930/AB8A65', (0, 0), (75, -32, 74, 96, 40, 102), (17, 103, 5, 61, 0, 0))
                        for j in range(5):
                            d.oval('423D38', 29 + j % 2 * 13, 19 + 14 * j, 10, 7)
                    with d.group(97 * side, -77, r=side * (-0.49 + 0.81 * sin(ph) * drive), s=side, sy=1):
                        d.shape('E4BC83/C7884D/604334', (-29, -28), (45, -63, 151, -11, 168, 117), (130, 120, 82, 70, 43, 56), (-8, 38, -32, 5, -29, -28))
                        d.shape('43362F/54463C/252835', (-24, -22), (50, -57, 143, 3, 162, 111), (117, 95, 87, 56, 40, 50), (-22, 19, -24, -22))
                        for j in range(8):
                            x = 9 + 18 * j
                            y = -10 + 1.67 * j * j
                            with d.group(x, y, r=0.12 * j):
                                d.oval('A39075', 0, 0, 10, 19 - j, a=0.72)
                                d.oval('4B4137', 0, 0, 8, 16 - j)
                with d.group(0, -149 - lift * 27, s=1 + 0.13 * lift):
                    d.oval('AE8863/684631', 0, -6, 47, 93)
                    d.oval('DBC598/86725B', 0, -52, 63, 69)
                    d.oval('63534A/36333A', 0, -57, 58, 64, k=2)
                    for side in (-1, 1):
                        d.oval('B59666', side * 44, -75, 15, 21)
                        d.oval('101925', side * 44, -76, 12, 16)
                        d.oval('FFFAEE', side * 42 - 3, -80, 4)
                        for j in range(3):
                            d.oval('B5926F', side * (23 + j % 2 * 8), -51 + 15 * j, 10, 7, a=0.75)
                    d.oval('E7C898/BC936A', 0, -103, 37, 20 + lift * 14)
                    d.oval('35272A', 0, -104, 29, 3 + lift * 15)
                    d.oval('DA8B79', 0, -101, 18, 7 * lift + 0.1, a=lift)
                    for side in (-1, 1):
                        d.oval('403535', side * 9, -116 - 9 * lift, 3)
                with d.group(0, 0, sy=1 - 0.12 * lift):
                    d.shape('EED095/BE8A50/806252', (0, -166), (188, -168, 177, 77, 0, 198), (-177, 77, -188, -168, 0, -166))
                    d.shape('71533A/44352B/302E32', (0, -157), (177, -163, 161, 71, 0, 189), (-161, 71, -177, -163, 0, -157))
                    for side in (-1, 1):
                        with d.group(s=side, sy=1):
                            for j in range(5):
                                with d.group(68 + 21 * sin(0.22 + j * 0.93) - 3 * j, -112 + j * 55, r=0.49 * j - 0.9, s=1 - j * 0.055):
                                    d.shape('C79963/94653E/624530', (-28, -25), (8, -34), (33, -13), (30, 21), (-6, 32), (-30, 12))
                                    d.oval('5B4534', 0, 0, 18, 20, a=0.54)
                    for j in range(5):
                        with d.group(0, -119 + 63 * j, s=0.95 + 0.17 * sin(j) - 0.06 * j):
                            d.shape('DAB375/935F37/704631', (0, -34), (48, -17), (42, 18), (0, 34), (-42, 18), (-48, -17))
                            d.shape('89603D/503C2C', (0, -25), (35, -11), (30, 14), (0, 27), (-30, 14), (-35, -11))
                            d.line('F8D79F', 3, (-28, -9), (-5, -18), (21, -10), a=0.6)
                    d.oval('F4DAAC', -51, -83, 99, 114, k=3, a=0.23)
        if 11.03 < u < 13.88:
            for j in range(4):
                a = ease(u, 11.03, 11.6) * (1 - ease(u, 13.12, 13.88))
                d.oval('FFE095/E47939/AC4724', 701 + 41 * j, 418 + 51 * sin(j) + 105 * a, 18, 14, a=a)
