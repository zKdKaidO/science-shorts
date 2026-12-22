from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        rise = ease(u, 0, 6.33)
        fall = max(u - 7.61, 0)
        line = ease(u, 8.6, 11.67)
        ch = ease(u, 17.14, 18.43)
        drift = 701 * rise - 13 * fall * fall
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        base = 1070 + 1172 * rise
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
        d.rect('051732', 0, 0, 1080, 1920, a=0.57 * rise)
        for i in range(66):
            x = 113 * i % 1096
            y = (349 * i + drift) % 1942 - 13
            if i % 6 == 0 or rise < 0.88:
                d.line('F8FAE9', 5, (x, y), (x + 1, y + 6 + 71 * line), a=0.56 * (1 if i % 6 == 0 else 1 - rise))
        v = 482 - 206 * rise - 29 * fall * fall
        if v > -648:
            with d.group(465, v, s=0.97):
                d.shape('AFD1E6/F5EFDB/5A83A3', (0, 223), (-38, 178, -200, 71, -200, -68), (-200, -309, 200, -309, 200, -68), (200, 71, 38, 178, 0, 223), k=1)
                for i in range(-6, 7):
                    x = i * 33
                    d.line('6085A3', 3, (0, -248), (x, -234, x * 1.27, -86, x, 2), (x * 0.83, 108, x * 0.23, 155, 0, 219), a=0.37)
                d.oval('FFFFFF', -84, -109, 106, 98, k=3, a=0.78)
                d.rect('44587A/15304D', -13, 211, 26, 34)
                d.line('C9D5DC', 4, (0, 236), (0, 429))
                d.rect('FF7352/AF3322', -9, 310, 18, 52)
        podY = 482 - 206 * rise + 0.97 * 488 + 235 * line
        with d.group(465, podY, s=1.02 + 0.28 * line):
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
        if ch > 0.001:
            with d.group(465, podY - 470, s=1.024):
                rings = False
                inflate = 0.08 + 0.92 * ch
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
        if 5.33 < u < 7.88:
            d.line('F5CF84', 4, (500, 740), (871, 740))
        caption = 1360
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
    if 5.33 < u < 7.88:
        blit(img, text('≈ 29 km', BV_XBOLD, 59, (255, 231, 166)), 759, 674)
    if 10.25 < u < 14:
        blit(img, text('≈ 20 s', BV_XBOLD, 58, (252, 229, 167)), 715, 966)
