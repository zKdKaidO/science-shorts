from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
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
        zoom = ease(u, 3.34, 5.66)
        samples = ease(u, 10.3, 11.91)
        if zoom < 1:
            with d.group(498 - 140 * zoom, 1088 - 219 * zoom, s=2.21 - 1.13 * zoom):
                d.oval('1D192A', 0, 151, 178, 45, k=3)
                d.shape('F2F6DE/669EAB/31586B', (-116, -127), (116, -127), (96, 120), (93, 159, -92, 159, -96, 120), a=0.83, k=1)
                d.oval('CBF4F9/537887', 0, -127, 117, 36)
                d.oval('635344/36272B', 0, -127, 108, 30)
                d.shape('D9D2B3/FFEFBE/B29B70', (-100, -47), (100, -47), (89, 114), (54, 149, -82, 144, -89, 114), k=1)
                d.oval('F6E9C6/CEB987', 0, -47, 101, 29)
                for h in range(16):
                    d.oval('FFFADC', 78 * sin(h * 2.87), 59 + 49 * sin(h + 0.21 * u), 3 + h % 3, a=0.56)
                d.line('F0FFFF', 8, (-90, -94), (-75, 87), a=0.74)
                d.line('59B3C9', 8, (66, 27), (25, 31))
                d.line('59B3C9', 6, (66, 63), (43, 66))
                for i in range(27):
                    d.oval('FBF6CE', 79 * cos(i * 2.7 + 0.37 * u), 34 + 61 * sin(i * 4.37 + 0.8 * u), 5 + i % 4, k=3, a=0.94)
        if zoom > 0.001 and samples < 1:
            with d.group(511, 1062 - 659 * samples, s=1.21 * zoom * (1 - 0.87 * samples)):
                d.oval('FFF8DD/97B8BA', 0, 0, 371, 353)
                d.oval('FFE4A4/D6AD82', 0, 0, 351, 334, k=2)
                clump = 0.83 - 0.78 * ease(u, 5.55, 8.13)
                for j in range(13):
                    x = 227 * sin(j * 0.74 + 0.41 * u)
                    y = 173 * cos(j * 4.55 + 0.62 * u)
                    d.line('50A5AB', 6, *[(x - 49 + 7 * i, y + 13 * sin(0.65 * i + j + u)) for i in range(15)], a=ease(u, 5.25, 6.89))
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
        for n in range(3):
            v = ease(u, 10.9 + n * 1.21, 11.86 + n * 1.21)
            if v > 0.001:
                lumps = 1.28 - 0.61 * n
                with d.group(204 + n * 311, 1067 - 38 * v, s=1.48 * v):
                    d.oval('191D29', 6, 21, 106, 107, k=3)
                    d.oval('C3C0B3/FFFFFF/A6A6A1', 0, 0, 95)
                    d.oval('BE9D71/EEE9D2', 0, 0, 82)
                    d.oval('E6B35A/FFF2C0/D6974F', 0, 0, 76, k=2)
                    for m in range(7):
                        x = 45 * cos(2.26 * m)
                        y = 46 * sin(2.13 * m)
                        if lumps > 0.01:
                            d.oval('BE812E', x + 1, y + 5, 21 * lumps, 17 * lumps, a=0.7)
                            d.oval('FFFECE/FEE19A', x, y, 21 * lumps, 17 * lumps)
                    d.line('FFFCDB', 4, (-55, -17), (-45, -57, -4, -61, 14, -53), a=0.91)
        if u > 15:
            with d.group(103, 1309):
                col = '82E1EE'
                sz = 796 * ease(u, 14.72, 16.97)
                d.line(col, 15, (0, 0), (sz - 20, 0))
                d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                d.oval('FCF8D7', 0, 0, 11)
    if u > 14.88:
        blit(img, text('Tinh bột', BV_XBOLD, 49, (163, 238, 244)), 510, 1412)
