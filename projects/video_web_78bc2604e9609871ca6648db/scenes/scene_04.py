from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('112030/182B3E/482621', 0, 0, 1080, 1920)
        d.oval('D3873F', 230, 598, 856, 938, k=3, a=0.37)
        for j in range(9):
            d.rect('BDA272', -20, 497 + j * 184, 1190, 3, a=0.16)
        for j in range(33):
            x = j * 457 % 1213 - 179
            y = j * 233 % 2040
            d.line('F4CC8C', 2, (x, y), (x + 91, y + 7, x + 196, y - 16, x + 390, y - 4), a=0.09)
        d.rect('E9A278', 0, 0, 1080, 1920, k=4, a=0.1)
        zoom = ease(u, 2.8, 4.2) * (1 - ease(u, 15.43, 17.59))
        with d.group(487, 1074, r=0.08 * sin(0.44 * u), s=1 + 0.48 * zoom):
            d.oval('050F1D', -38, 17, 446, 483, k=3, a=0.91)
            d.shape('5F6D7B/FFF5DE/A49E95', (194, 137), (671, 456), (648, 566), (147, 203), k=1)
            d.oval('D9E3EA/687483/FFFFF3', 0, 0, 359, 317, k=1)
            d.oval('455562/B3B6AC/CEDAE0', -3, 0, 339, 295, k=2)
            d.oval('FFF1B3/EBC07C/BF7438', 0, 0, 320, 273, k=2)
            if u < 4.22:
                with d.group(14, -346 + 363 * ease(u, 0.07, 3.03), r=0.66 * u, s=0.7 * (1 - ease(u, 2.61, 4.28))):
                    d.shape('FFE599/E4A44E', (-148, -53), (132, -23), (139, 90), (-152, 52))
                    d.shape('FFE9AE/FFE081', (-148, -53), (75, -127), (172, -83), (132, -23))
                    d.shape('C78335/994C1D', (132, -23), (172, -83), (175, 40), (139, 90))
                    d.line('F3B858', 9, (70, -116), (159, -72))
                    for j in range(53):
                        x = -130 + j * 173 % 244
                        d.oval('B57534', x, 13 + 37 * sin(j * 1.85) + 0.14 * x, 1 + j % 6, 1 + j % 4, a=0.43)
            if u > 2.72:
                clump = ease(u, 12.32, 16.76)
                with d.group(s=ease(u, 2.73, 3.98)):
                    for i in range(17):
                        x = 198 * cos(i * 1.887) * (0.58 + 0.42 * sin(i * 2.81 + 0.25 * u))
                        y = 145 * sin(i * 2.08) * (0.68 + 0.32 * sin(i * 7.7 + 0.32 * u))
                        d.oval('FFEB82/FFB636/D2812C', x, y, 17 + 8 * sin(i * 31), k=2)
                        d.oval('FFF3B3', x - 7, y - 6, 5, 4, a=0.87)
                    for i in range(27):
                        site = i % 3
                        j = i // 3
                        xx = -159 + 159 * site + 36 * sin(u * 1.6 + i * 51)
                        yy = -129 + 32 * j + 21 * sin(i * 3.8 + u * 1.32)
                        x = xx * (1 - clump) + (site * 156 - 158 + 41 * cos(i * 1.36)) * clump
                        y = yy * (1 - clump) + (-113 + 86 * site + 36 * sin(i * 3.37)) * clump
                        with d.group(x, y, r=0.76 * i + u * 0.48):
                            d.line('AA5929', 17, (-24, -14), (-15, -58, 17, 22, -11, 16), (-28, 6, 12, -20, 28, 22))
                            d.line('FFF3C3', 11, (-24, -17), (-15, -61, 17, 19, -11, 13), (-28, 3, 12, -23, 28, 19))
            for j in range(3):
                with d.group(-153 + 153 * j, -98 + 83 * j, s=ease(u, 15.34, 18.11) + 0.001):
                    d.oval('C4984A', 0, 7, 76, 66, k=3, a=0.5)
                    for i in range(8):
                        d.oval('FFEFBB/E1B361', 35 * cos(i * 2.155), 33 * sin(i * 2.81), 24, 19, a=0.84)
        d.oval('142235', 512, 402, 968, 306, k=3, a=0.93)
