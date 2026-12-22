from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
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
        cups = ease(u, 15.12, 16.22)
        if cups < 1:
            with d.group(534, 718 - 1072 * cups):
                for row in range(3):
                    t = ease(u, 0.22 + row * 1.14, 1.19 + row * 1.14)
                    for j in range(4):
                        x = -306 + 201 * j
                        y = 203 - 199 * row
                        lumps = min(1.4, max(0, 0.55 + 0.72 * row - 0.65 * j))
                        if t > 0.001:
                            with d.group(x, y, s=0.93 * t):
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
                if u > 5.74:
                    s = ease(u, 5.74, 8.98)
                    x = -105 + 196 * ease(u, 6.34, 7.34)
                    y = 202 - 401 * ease(u, 7.15, 8.95)
                    d.line('FFD65D', 9, *[(x + 100 * cos(tau * i / 64), y + 100 * sin(tau * i / 64)) for i in range(65)], a=1 - ease(u, 10.38, 11.91))
                    d.line('FF854D', 9, (-311, 304), (-28 * s - 170, 237, 187, -168, 278, -305), a=ease(u, 8.61, 10.1))
                with d.group(-397, 356):
                    col = '74E9E4'
                    sz = 764
                    d.line(col, 15, (0, 0), (sz - 20, 0))
                    d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                    d.oval('FCF8D7', 0, 0, 11)
                with d.group(-424, 287, r=-pi / 2):
                    col = 'FFBB6E'
                    sz = 599
                    d.line(col, 15, (0, 0), (sz - 20, 0))
                    d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                    d.oval('FCF8D7', 0, 0, 11)
        slide = ease(u, 16.14, 17.08)
        if slide > 0.001:
            for side in (-1, 1):
                with d.group(521 + side * (219 + 561 * (1 - slide)), 732, s=1.59):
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
    if 3.4 < u < 15.12:
        blit(img, text('Nhiệt độ', BV_XBOLD, 42, (255, 215, 139)), 171, 328)
        blit(img, text('Tinh bột', BV_XBOLD, 44, (163, 237, 244)), 531, 1134)
