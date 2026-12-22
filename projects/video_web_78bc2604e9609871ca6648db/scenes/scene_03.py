from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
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
        drop = ease(u, 14.78, 16.44)
        rise = ease(u, 9.4, 10.25)
        with d.group(507, 1093 - 336 * rise, s=0.99):
            with d.group(-208 - 571 * drop, -127, s=0.622):
                d.oval('16384A/58939B/FFF1D5', 0, 0, 366, 234)
                d.oval('FBF3DE/D9C1A0', 0, -12, 333, 209)
                spin = 0.123 * u
                for j in range(29):
                    phase = j * 6.98 + spin
                    rad = 86 + 8 * j
                    yy = 35 + 16 * sin(j * 7.41)
                    for m in range(2):
                        d.line('BD7132' if m == 0 else 'FFDC78', 18 if m == 0 else 10, *[((rad + 25 * sin(i * 0.56 + j + spin)) * cos(i * 0.127 + phase), yy + (0.304 * rad + 15 * sin(i * 0.34 + j)) * sin(i * 0.127 + phase) - 5 * m) for i in range(39)])
                for i in range(26):
                    d.oval('4C2E24', 252 * cos(i * 1.98 + spin), 18 + sin(5.92 * i + spin) * 76, 3 + i % 5, 3 + i % 6)
                for i in range(6):
                    z = (u * 0.38 + i / 6) % 1
                    x = 226 * cos(i * 74)
                    d.line('FFF7D1', 13, (x, -41 - 184 * z), (x + 55 * sin(u * 3 + i), -120 - 177 * z, x - 35, -156 - 176 * z, x + 17 * sin(u + i), -242 - 170 * z), a=0.21 * sin(z * pi))
            with d.group(246 - 104 * drop, -165 + 152 * drop, r=0.18 - 0.46 * ease(u, 5.2, 7.02), s=0.96 + 0.24 * drop):
                d.shape('FFE599/E4A44E', (-148, -53), (132, -23), (139, 90), (-152, 52))
                d.shape('FFE9AE/FFE081', (-148, -53), (75, -127), (172, -83), (132, -23))
                d.shape('C78335/994C1D', (132, -23), (172, -83), (175, 40), (139, 90))
                d.line('F3B858', 9, (70, -116), (159, -72))
                for j in range(53):
                    x = -130 + j * 173 % 244
                    d.oval('B57534', x, 13 + 37 * sin(j * 1.85) + 0.14 * x, 1 + j % 6, 1 + j % 4, a=0.43)
            with d.group(142 + 524 * drop, 209, r=-0.06 * u):
                d.oval('614C42/8B6549', 0, 0, 142, 122)
                d.oval('41302E', 0, 0, 127, 107)
                for i in range(50):
                    d.oval('947C5D/3C3533/15181F', 91 * cos(i * 2.39) * (1 + 0.22 * sin(i)), 76 * sin(i * 2.41), 13 + i % 8, k=2)
            with d.group(-229, 201 - 191 * drop, s=0.79 + 0.31 * drop):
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
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_03_d478b3a5fadb.jpg', u, 0.0, 4.92, credit='Nguồn · Luca Nebuloni from Milan, It')
