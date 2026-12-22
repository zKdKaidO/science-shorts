from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        f = ease(u, 2.21, 3.33)
        zoom = ease(u, 8.06, 11.22)
        for m in range(20):
            with d.group(527 - 170 * f + 75 * zoom, 1041 + 7 * (19 - m) - 355 * zoom, s=1.26 - 0.42 * f + 1.82 * zoom, r=-0.11 + 0.011 * sin(m)):
                d.rect('85B87C/1E5940', -321, -210, 642, 465)
                d.rect('E5AD44', -204, 243, 389, 8)
        with d.group(527 - 170 * f + 75 * zoom, 1041 - 355 * zoom, s=1.26 - 0.42 * f + 1.82 * zoom, r=-0.11):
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
            d.oval('FFDA65', -196 + 379 * ease(u, 8.7, 11.71), 211, 127, 76, k=3, a=0.85 * zoom)
        with d.group(1387 - 553 * f + 657 * zoom, 1152 + 114 * ease(u, 2.56, 3.49), s=1.24):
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
