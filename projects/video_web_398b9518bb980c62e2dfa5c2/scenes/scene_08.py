from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061A2C/12516A/061B34', 0, 0, 1080, 1920)
        d.oval('58D7D5', 370, 842, 890, 828, k=3, a=0.42)
        for i in range(27):
            x = (i * 317 + 18 * sin(u + i)) % 1110
            y = (i * 173 + 110 - 27 * u) % 1930
            d.oval('ACE1DB', x, y, 2 + i % 5, k=3, a=0.29)
        d.rect('76A4B8', 0, 0, 1080, 1920, k=4, a=0.083)
        shift = ease(u, 10.22, 11.35)
        with d.group(508, 1033 - 322 * shift, r=-0.12 + 0.11 * shift, s=1.09):
            d.rect('F1E3BC/DBB477', -424, -345, 848, 690)
            d.rect('80CBC7/4E9EAA', -408, -328, 816, 656)
            for i in range(9):
                d.line('EFE7CD', 2, (-399, -307 + 76 * i), (400, -307 + 76 * i), a=0.38)
                d.line('EFE7CD', 2, (-384 + 96 * i, -317), (-384 + 96 * i, 320), a=0.38)
            d.shape('F0DBA7/DDA960', (-408, -328), (-86, -328), (-144, -216, -303, -128, -242, -30), (-171, 34, -57, -61, 40, 118), (-20, 196, -195, 143, -188, 267), (-292, 284), (-288, 328), (-408, 328))
            d.shape('E4B773/FFDE9F', (408, 328), (298, 328), (224, 191, 173, 215, 248, 146), (283, 68, 339, 137, 408, -9))
            for j in range(4):
                d.oval('FBE6AE', 48 + j * 57, -110 - 23 * sin(j), 23 - j * 3, 14 - j * 2)
            d.rect('997E51', -424, -345, 848, 690, k=4, a=0.15)
            mark = ease(u, 9.11, 10.22)
            d.oval('E64839', -100, 52, 22 * mark + 0.01, a=mark)
            d.oval('FFD080', -100, 52, 91, k=3, a=0.61 * mark)
            with d.group(163, -59 - 414 * (1 - ease(u, 0.41, 1.99)), r=0.1):
                d.oval('293338', 10, 19, 201, k=3)
                d.oval('FCDE8E/876B41/FAC970', 0, 0, 169)
                d.oval('102436/244558', 0, 0, 149)
                for i in range(32):
                    with d.group(r=i * tau / 32):
                        d.line('F4EBD0', 4, (0, -141), (0, -116 - i % 4 * 4))
                with d.group(r=-1.61 + 1.57 * ease(u, 3.16, 4.73) + 0.39 * sin(u * 6.48) * (1 - ease(u, 3.39, 6.22))):
                    d.shape('FA985A/B32F28', (0, -129), (28, 1), (-28, 1))
                    d.shape('FFF2CC/BDD5D5', (0, 129), (28, 0), (-28, 0))
                    d.oval('E8BE6F', 0, 0, 14)
        d.rect('093143', 0, 0, 1080, 1920, a=ease(u, 10.38, 11.27))
        if shift > 0.001:
            with d.group(511, 700, s=(0.72 + 0.26 * ease(u, 15.26, 18.66)) * shift):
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
                ph = u * 4.85
                drive = 0.21 + 0.76 * ease(u, 15.22, 16.83)
                lift = drive * (0.7 + 0.29 * sin(ph))
                with d.group(0, 28, r=0.16 * sin(u * 1.81), s=1.19):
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
