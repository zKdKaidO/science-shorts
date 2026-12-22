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
        d.rect('112030/182B3E/482621', 0, 0, 1080, 1920)
        d.oval('D3873F', 230, 598, 856, 938, k=3, a=0.37)
        for j in range(9):
            d.rect('BDA272', -20, 497 + j * 184, 1190, 3, a=0.16)
        for j in range(33):
            x = j * 457 % 1213 - 179
            y = j * 233 % 2040
            d.line('F4CC8C', 2, (x, y), (x + 91, y + 7, x + 196, y - 16, x + 390, y - 4), a=0.09)
        d.rect('E9A278', 0, 0, 1080, 1920, k=4, a=0.1)
        panup = ease(u, 10.78, 11.97)
        heat = 1.25 - 0.94 * ease(u, 10.59, 12.77) + 0.34 * ease(u, 13.27, 15.25)
        lift = ease(u, 15.97, 18.28)
        with d.group(199, 788 - 178 * panup, s=0.93 - 0.23 * panup):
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
        with d.group(514, 1193 - 206 * panup, s=1.07):
            d.oval('071021', 0, 199, 449, 198, k=3)
            d.oval('A4B8C3/4F636D/0B2234', 0, 181, 371, 86)
            d.oval('1F3543/0B161C', 0, 156, 338, 68)
            for i in range(21):
                x = -283 + 28 * i
                h = (114 + 15 * sin(i * 2.61 + u * 17)) * heat
                y = 178 - 33 * (x / 312) * (x / 312)
                d.oval('4892F4', x, y - 68, 42, h, k=3, a=0.52)
                d.shape('72DAFF/0062E5/263DD5', (x - 15, y), (x + 9, y - 0.44 * h, x - 6, y - h), (x + 32, y - 32, x + 15, y))
                d.oval('DAFEFF', x, y - 12, 9, 21, k=3)
            with d.group(0, -126):
                d.oval('0D141E', 7, 148, 583, 219, k=3)
                with d.group(349, 0, r=-0.34):
                    d.rect('ACB0A9/545555', 0, -21, 390, 58)
                    d.rect('402B2A/1E1B1D', 83, -44, 415, 85)
                d.shape('684030/D97642/763423', (-403, 0), (407, 0), (377, 151), (321, 271, -308, 277, -366, 140), k=1)
                d.oval('F9DAB8/848580/FFFFDB', 0, 0, 408, 180)
                d.oval('0D1720/1D2630/525C62', 0, 1, 392, 165)
                d.oval('78482F/42281D', 0, 28, 338, 111)
                spin = 0.98 * max(0, min(u - 12.41, 3.64))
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
        if u > 11.89:
            with d.group(0, -182 * panup, s=1):
                with d.group(509 + 27 * sin(u * 0.91) + 178 * cos(4 * u) * (1 - ease(u, 15.3, 16.72)), 1050 - 463 * lift, s=1.11):
                    for i in range(7):
                        x = 23 * i - 70
                        n = (33 if i % 2 else 23) * sin(i + u * 2.7)
                        z = 93 + lift * (340 + 72 * sin(i * 17))
                        for (w, col) in [(23, 'AB5D1F'), (18, 'FFCF6D'), (8, 'FFF2C8')]:
                            d.line(col, w, (x + 11, -6), (x + 59 + n, 77, x - 62 + n, z * 0.6, x + 10 + n, z))
                    with d.group(-72, 29, r=0.21):
                        for a in (-1, 1):
                            with d.group(0, 18 * a, r=-0.74 + 0.068 * a):
                                d.shape('FCBA68/813C22/42262A', (0, -9), (1085, -21), (1085, 21), (0, 9))
                                d.line('FFE0AC', 4, (0, -5), (980, -9), a=0.62)
        d.oval('132233', 522, 422 + 921 * panup, 914, 398, k=3, a=0.86)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_08_0f684380db3b.jpg', u, 0.0, 3.66, credit='Nguồn · T.Tseng')
