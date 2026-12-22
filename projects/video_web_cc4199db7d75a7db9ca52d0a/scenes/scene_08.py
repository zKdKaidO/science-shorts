from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 11.73:
            with d.group(308, 715, r=-0.12, s=0.78):
                d.rect('122D24', -322, -244, 646, 501)
                d.rect('42866A/196150/134139', -322, -246, 646, 488)
                for j in range(27):
                    x = -276 + j * 21
                    y = 64 - 48 * (j % 4)
                    d.line('8EB671', 3, (x, 210), (x, y), (x + 31, y - 34), (x + 31, -196), a=0.74)
                    d.oval('DBCC9D', x + 31, -196, 5)
                for j in range(4):
                    x = 296 * (1 if j % 2 else -1)
                    y = 217 * (1 if j < 2 else -1)
                    d.oval('D9CC8A', x, y, 13)
                    d.oval('152129', x, y, 8)
                for j in range(6):
                    x = -237 + j % 3 * 164
                    y = -142 + 157 * (j // 3)
                    with d.group(x, y):
                        for i in range(9):
                            d.rect('CBCCBA', i * 12, -13, 7, 114)
                        d.rect('11201F', -13, 3, 141, 94)
                        d.rect('394144/1A1E2B', -15, -3, 136, 91)
                        d.oval('707782', 2, 12, 5)
                        d.line('727A75', 5, (32, 23), (95, 23))
                        d.line('727A75', 4, (32, 32), (71, 32))
                for i in range(8):
                    x = 225 + 44 * (i % 2)
                    y = -148 + 73 * (i // 2)
                    d.oval('173234', x, y + 17, 21, 21)
                    d.rect('7E9094/283637', x - 21, y - 7, 42, 28, k=1)
                    d.oval('F6F0D6/A8ADA6', x, y - 7, 21, 16)
                    d.line('666563', 3, (x - 11, y - 16), (x + 12, y + 2))
                for j in range(26):
                    d.rect('E89A38/FFE589/B66C22', -265 + 21 * j, 182, 16, 61)
                    d.rect('FFEDAF', -263 + 21 * j, 184, 3, 58)
            with d.group(803, 779, s=1.05):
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
            with d.group(470, 1078, s=0.74):
                d.oval('773516', 0, 34, 91, 19, k=3, a=0.87)
                d.shape('FFEE8C/FFBA1F/813211', (-67, 13), (-78, -21, -43, -49, -18, -47), (3, -65, 40, -48, 53, -26), (89, 3, 63, 39, 40, 39), (-24, 60, -57, 34, -67, 13))
                d.shape('BD6715', (-62, 13), (-31, -18), (-5, -6), (42, -23), (49, -17), (10, 14), (-14, 1), (-56, 24))
                d.oval('FFE48C', 29, 17, 21, 10)
                d.oval('FFC33F', -35, 18, 19, 11)
                d.oval('FFE687', -35, -19, 20, 14)
                d.oval('FFFED5', -41, -25, 10, 7)
                d.oval('FFF5AC', -6, -38, 12, 6)
                d.line('FFE38A', 4, (6, -13), (26, -39, 51, -24))
            d.oval('FFDC5C', 257, 902, 271, 93, k=3, a=0.28 + 0.27 * sin(3.11 * u))
        else:
            t = ease(u, 12.68, 15.29)
            with d.group(540, 807 - 462 * t, s=1 - 0.42 * t):
                d.rect('122D24', -322, -244, 646, 501)
                d.rect('42866A/196150/134139', -322, -246, 646, 488)
                for j in range(27):
                    x = -276 + j * 21
                    y = 64 - 48 * (j % 4)
                    d.line('8EB671', 3, (x, 210), (x, y), (x + 31, y - 34), (x + 31, -196), a=0.74)
                    d.oval('DBCC9D', x + 31, -196, 5)
                for j in range(4):
                    x = 296 * (1 if j % 2 else -1)
                    y = 217 * (1 if j < 2 else -1)
                    d.oval('D9CC8A', x, y, 13)
                    d.oval('152129', x, y, 8)
                for j in range(6):
                    x = -237 + j % 3 * 164
                    y = -142 + 157 * (j // 3)
                    with d.group(x, y):
                        for i in range(9):
                            d.rect('CBCCBA', i * 12, -13, 7, 114)
                        d.rect('11201F', -13, 3, 141, 94)
                        d.rect('394144/1A1E2B', -15, -3, 136, 91)
                        d.oval('707782', 2, 12, 5)
                        d.line('727A75', 5, (32, 23), (95, 23))
                        d.line('727A75', 4, (32, 32), (71, 32))
                for i in range(8):
                    x = 225 + 44 * (i % 2)
                    y = -148 + 73 * (i // 2)
                    d.oval('173234', x, y + 17, 21, 21)
                    d.rect('7E9094/283637', x - 21, y - 7, 42, 28, k=1)
                    d.oval('F6F0D6/A8ADA6', x, y - 7, 21, 16)
                    d.line('666563', 3, (x - 11, y - 16), (x + 12, y + 2))
                for j in range(26):
                    d.rect('E89A38/FFE589/B66C22', -265 + 21 * j, 182, 16, 61)
                    d.rect('FFEDAF', -263 + 21 * j, 184, 3, 58)
            with d.group(539, 870, s=0.71 * ease(u, 13.92, 15.33) + 0.001):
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
            for j in range(7):
                f = ease(u, 14.51 + 0.31 * j, 16.51 + 0.35 * j)
                x = 422 + j * 39
                y = 481 + f * (263 + 152 * sin(j * 3.82))
                if t > 0.84:
                    with d.group(x, y, s=0.74):
                        gold = True
                        if gold:
                            d.oval('FFF8B1/FFBD2D/C7750E', 0, 0, 27)
                            d.oval('FFFBCE', -9, -12, 7)
                        else:
                            d.oval('F5BDA7/CF7049/733526', 0, 0, 23)
                            d.oval('FFE4CA', -9, -9, 6)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_08_ca583afd7ec2.jpg', u, 0.16000000000000003, 2.85, credit='Nguồn · Andy / Andrew Fogg from near')
