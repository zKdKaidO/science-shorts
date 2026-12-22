from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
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
        move = ease(u, 1.2, 3.42)
        scatter = ease(u, 7.45, 9.54)
        with d.group(245, 840 - 33 * move, s=0.85 + 0.36 * move):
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
        with d.group(528, 1266 + 21 * sin(2 * u), r=0.04 * sin(u), s=1.18):
            d.oval('0D141E', 7, 148, 583, 219, k=3)
            with d.group(349, 0, r=-0.34):
                d.rect('ACB0A9/545555', 0, -21, 390, 58)
                d.rect('402B2A/1E1B1D', 83, -44, 415, 85)
            d.shape('684030/D97642/763423', (-403, 0), (407, 0), (377, 151), (321, 271, -308, 277, -366, 140), k=1)
            d.oval('F9DAB8/848580/FFFFDB', 0, 0, 408, 180)
            d.oval('0D1720/1D2630/525C62', 0, 1, 392, 165)
            d.oval('78482F/42281D', 0, 28, 338, 111)
            spin = 1.42 * max(0, u - 8.97) + 0.23 * u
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
            if u < 2.31:
                off = ease(u, 1.29, 2.21)
                px = 209 + 552 * off
                py = -355 - 121 * off
                with d.group(px, py, r=-0.52, s=0.86):
                    d.shape('A5B1B7/3A556B/18273F', (-143, -46), (-141, -213), (-126, -304, 150, -292, 165, -210), (163, -23), k=1)
                    d.rect('413934', 103, -189, 192, 41)
                    d.oval('BFC4B3/6A8294/F7EBDD', 10, -19, 170, 66)
                    d.oval('172636/6E6A5D', 10, -18, 153, 48)
                for i in range(18):
                    progress = ease(u, 0.83 + 0.029 * i, 1.32 + 0.023 * i)
                    if progress < 0.999:
                        w = i * 79 % 199 - 99
                        sx = px + w - 27 - 161 * progress
                        sy = py - 14 - w * 0.41 + (359 + 0.41 * w) * progress
                        d.line('8FD2ED', 9, (sx + 22, sy + 2), (sx - 53, sy + 91 * (1 - progress), w - 18, -88 * (1 - progress), w - 13, 16), a=0.55)
                        d.line('AC6529' if i % 2 else 'FFDE79', 11, (sx, sy), (sx - 79, sy + 72 * (1 - progress), w + 48 * sin(i + u * 11), -135 * (1 - progress), w, 21), (w - 44, 18, w - 67, 33))
            if u < 6.85:
                opacity = 1 - ease(u, 6.42, 6.85)
                d.shape('D2EDF3/768EA3/445462', (-401, 12), (-331, 232, 335, 232, 404, 12), (361, 206, 218, 302, 0, 290), (-249, 293, -361, 202, -401, 12), a=opacity)
                for row in range(3):
                    for j in range(17):
                        x = -291 + 36 * j + 6 * (row % 2)
                        d.oval('132436', x, 199 + 29 * row - 0.00083 * x * x, 9, 8, a=opacity)
                for j in range(13):
                    v = (u * 1.56 + 0.36 * j) % 1
                    d.oval('ADDAE4', -198 + 34 * j, 282 + 156 * v, 4, 11, a=(1 - v) * opacity)
        if 6.39 < u < 10.3:
            with d.group(708, 806, r=-0.25, s=0.01 + ease(u, 6.39, 6.97) * (1 - ease(u, 9.89, 10.3))):
                d.rect('573421/B1754B', 197, -22, 320, 55)
                d.rect('CEE8EC/5A6A7F', -255, -9, 492, 55)
                d.rect('E1EEF2/829CAE', -250, -35, 485, 58)
                for i in range(13):
                    d.oval('334051', -228 + 36 * i, -4, 12, 9)
                    d.line('FFFFFF', 3, (-242 + 36 * i, -4), (-230 + 36 * i, -26, -216 + 36 * i, -4))
            with d.group(713 + 72 * sin(9 * u), 702 - 18 * sin(9 * u), r=-0.23, s=ease(u, 6.39, 7.41) * (1 - ease(u, 9.61, 10.3))):
                d.shape('FFE599/E4A44E', (-148, -53), (132, -23), (139, 90), (-152, 52))
                d.shape('FFE9AE/FFE081', (-148, -53), (75, -127), (172, -83), (132, -23))
                d.shape('C78335/994C1D', (132, -23), (172, -83), (175, 40), (139, 90))
                d.line('F3B858', 9, (70, -116), (159, -72))
                for j in range(53):
                    x = -130 + j * 173 % 244
                    d.oval('B57534', x, 13 + 37 * sin(j * 1.85) + 0.14 * x, 1 + j % 6, 1 + j % 4, a=0.43)
            for j in range(63):
                z = (u - 7.43 - j * 0.028) * 1.14
                if 0 < z < 1:
                    x = 716 + 163 * sin(j * 3.73) - 190 * z
                    y = 843 + 405 * z * z
                    d.line('FFEDB8', 7, (x, y), (x + 16 * cos(j), y + 18 * sin(j)))
        if u > 9.21:
            with d.group(547 + 201 * cos(u * 6), 1259 + 65 * sin(u * 6), r=-0.5 * (1 - ease(u, 9.21, 9.54))):
                for a in (-1, 1):
                    with d.group(0, 18 * a, r=-0.74 + 0.068 * a):
                        d.shape('FCBA68/813C22/42262A', (0, -9), (1085, -21), (1085, 21), (0, 9))
                        d.line('FFE0AC', 4, (0, -5), (980, -9), a=0.62)
