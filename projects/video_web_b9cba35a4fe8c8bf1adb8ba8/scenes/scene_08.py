from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        mars = ease(u, 2.52, 2.76) * (1 - ease(u, 7.88, 8.18))
        rise = ease(u, 9.26, 15.7)
        drift = -164 * u + 362 * rise
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        base = 1132 + 721 * rise + 430 * ease(u, 8.16, 9.08)
        for j in range(3):
            y = base + 131 * j
            d.shape(('6185A0/295174', '425F78/183850', '243E55/102238')[j], (-10, y + 68), *[(54 * i, y + 102 * sin(i * 0.46 + j * 3.4) + 27 * sin(0.8 + 3 * i)) for i in range(22)], (1145, y + 1122), (-10, y + 1122))
        for j in range(36):
            x = 131 * j % 1103
            y = base + 260 + 78 * sin(j)
            h = 58 + j * 37 % 128
            for i in range(3):
                z = y + i * h * 0.28
                d.shape('25475A/12283B', (x, z - h * 0.62), (x - h * 0.29, z + 0.13 * h), (x + h * 0.29, z + 0.13 * h))
        d.rect('311E37/B14429/E49C55', 0, 0, 1080, 1920, a=mars)
        if u < 2.76:
            d.shape('BBCFCE/688695/2F4F62', (-30, 1196), (440, 1104, 730, 1242, 1110, 1178), (1110, 1970), (-30, 1970), a=1 - mars)
            for i in range(25):
                x = 173 * i % 1070
                y = 1441 + i * 239 % 517
                d.oval('E1E2D6', x, y, 28 + i % 37, 5, a=0.4 * (1 - mars))
            d.oval('425A67', 503, 1321, 197, 33, k=3, a=0.9 * (1 - mars))
        if mars > 0.48:
            d.oval('FFCF8A', 237, 783, 185, 184, k=3, a=mars)
            for i in range(3):
                d.shape('C46944/7D322D' if i < 2 else '7C4032/4B262B', (-30, 1450), *[(j * 57, 1348 + 110 * i + 51 * sin(j * 0.74 + i * 2) + 18 * sin(2 * j)) for j in range(21)], (1161, 1939), (-30, 1939), a=mars)
            with d.group(522, 821 + 169 * (u - 3.12) / 4.96, s=1.79):
                if u > 6.08:
                    for side in (-1, 1):
                        with d.group(52 * side, 37, r=-0.21 * side):
                            d.oval('FFE89D', 0, 82, 34, 90, k=3)
                            d.shape('FAF6CF/FF7630', (-13, 0), (12, 0), (0, 81 + 14 * sin(u * 39)))
                with d.group(0, 2):
                    d.oval('081A2F', 0, 46, 79, 22, k=3)
                    d.shape('CDD0C4/50617B', (-75, 15), (-45, -43), (45, -43), (75, 15))
                    d.rect('FF945A/E1371F/982E24', -82, 11, 164, 26)
                    d.shape('526783/132A45', (-79, 37), (79, 37), (58, 54, -58, 54, -79, 37))
                    d.oval('CAD0C5/525F72', 0, -42, 46, 11)
                    d.rect('283448', -16, -63, 32, 21)
                    for n in range(8):
                        d.oval('F7D9AB', -69 + 19 * n, 24, 2.6)
                    d.rect('233958', -32, -25, 49, 26)
                    d.rect('84D2E0', -26, -20, 36, 16)
                if u < 6.18:
                    d.shape('B57857/422D30', (-99, 61), (96, 61), (62, 113, -68, 113, -99, 61))
        if mars <= 0.48:
            if u < 3.23:
                with d.group(502, 1023 + 229 * ease(u, 0, 1.01), s=1):
                    d.oval('09253B', 1, 64, 142, 19, k=3, a=0.82)
                    with d.group(0, 0, s=1.32):
                        d.oval('081A2F', 0, 46, 79, 22, k=3)
                        d.shape('CDD0C4/50617B', (-75, 15), (-45, -43), (45, -43), (75, 15))
                        d.rect('FF945A/E1371F/982E24', -82, 11, 164, 26)
                        d.shape('526783/132A45', (-79, 37), (79, 37), (58, 54, -58, 54, -79, 37))
                        d.oval('CAD0C5/525F72', 0, -42, 46, 11)
                        d.rect('283448', -16, -63, 32, 21)
                        for n in range(8):
                            d.oval('F7D9AB', -69 + 19 * n, 24, 2.6)
                        d.rect('233958', -32, -25, 49, 26)
                        d.rect('84D2E0', -26, -20, 36, 16)
                    with d.group(-117 * ease(u, 1.23, 2.8), -423 + 197 * ease(u, 1.2, 2.7), r=-0.66 * ease(u, 1.26, 2.8), s=0.93):
                        inflate = 1 - 0.6 * ease(u, 1.15, 2.72)
                        rings = True
                        with d.group(0, 0, s=inflate, sy=0.41 + 0.59 * inflate):
                            for i in range(15):
                                x = (i - 7) / 7
                                y = 44 * x * x
                                d.line('F0DEBE', 3.2, (x * 286, y), (x * 69, 327), (x * 32, 423))
                            for i in range(14):
                                a = pi * i / 14
                                b = pi * (i + 1) / 14
                                x = 286 * cos(a)
                                y = 44 * cos(a) * cos(a)
                                z = 286 * cos(b)
                                w = 44 * cos(b) * cos(b)
                                col = 'FFAE55/F35523/982318' if i % 3 == 1 or i == 0 or i == 13 else 'FFFDEC/FFE7B9/C39074'
                                d.shape(col, (x, y), (x + 4, y - 221 * sin(a), 23 * cos(a), -207), (23 * cos(b), -207), (z - 4, w - 221 * sin(b), z, w), (0.5 * (x + z), 0.5 * (y + w) + 18, x, y))
                            d.oval('703526', 0, -206, 24, 6)
                            if rings:
                                for m in range(2):
                                    d.line('436287', 8, *[(t * (223 + 49 * m), -156 + 69 * m + (112 - 44 * m) * t * t) for t in [(i - 30) / 30 for i in range(61)]], a=0.92)
            else:
                dt = max(0, u - 16.27)
                with d.group(499, 912 - 91 * rise - 189 * dt * dt, s=0.74):
                    d.shape('AFD1E6/F5EFDB/5A83A3', (0, 223), (-38, 178, -200, 71, -200, -68), (-200, -309, 200, -309, 200, -68), (200, 71, 38, 178, 0, 223), k=1)
                    for i in range(-6, 7):
                        x = i * 33
                        d.line('6085A3', 3, (0, -248), (x, -234, x * 1.27, -86, x, 2), (x * 0.83, 108, x * 0.23, 155, 0, 219), a=0.37)
                    d.oval('FFFFFF', -84, -109, 106, 98, k=3, a=0.78)
                    d.rect('44587A/15304D', -13, 211, 26, 34)
                    d.line('C9D5DC', 4, (0, 236), (0, 429))
                    d.rect('FF7352/AF3322', -9, 310, 18, 52)
                y = 912 - 91 * rise + 359 + 157 * ease(u, 16.27, 17.97)
                with d.group(499, y, r=0.075 * sin(u), s=1.01):
                    d.oval('081A2F', 0, 46, 79, 22, k=3)
                    d.shape('CDD0C4/50617B', (-75, 15), (-45, -43), (45, -43), (75, 15))
                    d.rect('FF945A/E1371F/982E24', -82, 11, 164, 26)
                    d.shape('526783/132A45', (-79, 37), (79, 37), (58, 54, -58, 54, -79, 37))
                    d.oval('CAD0C5/525F72', 0, -42, 46, 11)
                    d.rect('283448', -16, -63, 32, 21)
                    for n in range(8):
                        d.oval('F7D9AB', -69 + 19 * n, 24, 2.6)
                    d.rect('233958', -32, -25, 49, 26)
                    d.rect('84D2E0', -26, -20, 36, 16)
                if dt > 1.14:
                    release = ease(dt, 1.14, 2.53)
                    with d.group(499, y - 393 * release, s=0.853, sy=0.84 * release):
                        inflate = 0.15 + 0.85 * release
                        rings = True
                        with d.group(0, 0, s=inflate, sy=0.41 + 0.59 * inflate):
                            for i in range(15):
                                x = (i - 7) / 7
                                y = 44 * x * x
                                d.line('F0DEBE', 3.2, (x * 286, y), (x * 69, 327), (x * 32, 423))
                            for i in range(14):
                                a = pi * i / 14
                                b = pi * (i + 1) / 14
                                x = 286 * cos(a)
                                y = 44 * cos(a) * cos(a)
                                z = 286 * cos(b)
                                w = 44 * cos(b) * cos(b)
                                col = 'FFAE55/F35523/982318' if i % 3 == 1 or i == 0 or i == 13 else 'FFFDEC/FFE7B9/C39074'
                                d.shape(col, (x, y), (x + 4, y - 221 * sin(a), 23 * cos(a), -207), (23 * cos(b), -207), (z - 4, w - 221 * sin(b), z, w), (0.5 * (x + z), 0.5 * (y + w) + 18, x, y))
                            d.oval('703526', 0, -206, 24, 6)
                            if rings:
                                for m in range(2):
                                    d.line('436287', 8, *[(t * (223 + 49 * m), -156 + 69 * m + (112 - 44 * m) * t * t) for t in [(i - 30) / 30 for i in range(61)]], a=0.92)
        caption = 381
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
