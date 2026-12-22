from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061A2C/12516A/061B34', 0, 0, 1080, 1920)
        d.oval('58D7D5', 370, 842, 890, 828, k=3, a=0.42)
        for i in range(27):
            x = (i * 317 + 18 * sin(u + i)) % 1110
            y = (i * 173 + 110 - 27 * u) % 1930
            d.oval('ACE1DB', x, y, 2 + i % 5, k=3, a=0.29)
        d.rect('76A4B8', 0, 0, 1080, 1920, k=4, a=0.083)
        split = ease(u, 6.5, 8.14)
        shift = ease(u, 10.53, 11.5)
        for team in (-1, 1):
            if team < 0 or split > 0.01:
                with d.group(514 + team * 251 * split, 718 + 351 * shift, s=(0.71 - 0.26 * split) * (1 if team < 0 else split)):
                    for i in range(4):
                        with d.group(r=i * pi / 2):
                            d.rect('9DBFCE/415E73', -478, -483, 956, 34)
                            for j in range(4):
                                d.line('F1BA7D', 4, (-466, -480 + 7 * j), (464, -480 + 7 * j))
                            for side in (-1, 1):
                                d.rect('293C55', side * 429 - 22, -486, 44, 39)
                                d.oval('BFD1CE', side * 429, -466, 9)
                    d.oval('031423', 12, 52, 454, 435, a=0.6)
                    d.oval('C8F6F3/498294/92C9D2', 0, 0, 451)
                    d.oval('17374B', 0, 0, 438)
                    d.oval('76BEBF/115A76/082E4A', 0, 0, 424, k=2)
                    d.oval('348A9D/2A8296/14657D', -10, -11, 382, k=2)
                    for i in range(18):
                        with d.group(0, 0, r=i * 2.4 + u * 0.036):
                            y = 112 + i * 13 + 6 * sin(u * 0.84 + i)
                            d.line('CCFFFF', 3 + i % 6, (-93, y), (-62, y + 17, 0, y - 4, 42, y + 11), (80, y + 22, 121, y - 1), a=0.14)
                    for i in range(4):
                        with d.group(0, 0, r=i * 1.57 + 0.31):
                            d.line('DCFFFF', 7, *[(431 * cos(0.012 * j), 431 * sin(0.012 * j)) for j in range(58)], a=0.59)
                    lift = 0.1
                    drive = 0.29
                    ph = u * 2.68 + team
                    with d.group(-42 + 49 * sin(0.81 * u), 44 * cos(u * 0.75), s=0.74, r=0.09 * sin(u)):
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
                    first = team < 0 and (u < 5.2 or u > 7.42)
                    if u > 2.38:
                        col = 'FFDE77' if first else 'FF978A'
                        sz = 242 if first else 331
                        with d.group(-122, -715, r=0.36 if first else 0.93, s=0.79):
                            d.line(col, 15, (0, 0), (sz - 20, 0))
                            d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                            d.oval('FCF8D7', 0, 0, 11)
                    start = 9.24 if team < 0 else 14.32
                    for i in range(4):
                        a = ease(u, start + i * 0.19, start + 0.77 + i * 0.19)
                        b = 1 - ease(u, start + 3.04 + i * 0.11, start + 3.64 + i * 0.11)
                        if a * b > 0.001:
                            d.oval('FFF8B1/FF9E3D/AF4618', -119 + 79 * i + 18 * sin(i + u), -351 + 133 * a + 24 * sin(i + u), 34 * b, 31 * b, a=a)
    if u > 7.6:
        y = 1025 + 340 * ease(u, 10.53, 11.5)
        blit(img, text('Nhóm A', BV_XBOLD, 45, (230, 250, 249)), 262, y)
        blit(img, text('Nhóm B', BV_XBOLD, 45, (230, 250, 249)), 764, y)
