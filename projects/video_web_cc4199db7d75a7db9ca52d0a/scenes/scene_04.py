from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 4.62:
            with d.group(550, 763, r=0.32 * ease(u, 0.17, 3.96) - 0.13, s=1.13 - 0.42 * ease(u, 0.36, 3.94)):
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
                for i in range(12):
                    t = ease(u, 1.39 + 0.13 * i, 3.18 + 0.1 * i)
                    x = 41 * i - 243
                    d.rect('FFDC61' if i % 4 == 1 else 'DD8C55', x, 209 - 583 * t, 26, 46, a=t)
        else:
            wide = ease(u, 8.18, 10.13)
            with d.group(540, 598, s=1 + wide * 0.33):
                d.oval('ACCBCD', 0, -303, 382, 58)
                d.oval('23516B', 0, -303, 372, 51)
                d.rect('5AAEBE/184A6E', -368, -238, 736, 630)
                d.oval('ABE5EF/5CA6CA', 0, -238, 368, 39)
                d.oval('245B82', 0, 388, 367, 64)
                d.line('B9E0EC', 8, (-382, -300), (-382, 388), (-382, 494, 382, 494, 382, 388), (382, -300))
                d.rect('DAF8FA', 292, -242, 33, 626, a=0.2)
            t = ease(u, 17.81, 19.93)
            if u > 17.59:
                d.line('CDD6DD', 11, (69, 749), (267, 803, 817, 803, 1007, 749))
                for j in range(11):
                    x = 66 + 94 * j
                    d.oval('26344B', x, 782, 29, 11)
            for j in range(33):
                gold = j % 5 == 1
                a = j * 43.845 + u * 0.72
                x = 540 + 312 * (1 + 0.42 * wide) * sin(a + 1.24 * j)
                y = 678 + (234 + 77 * wide) * cos(a * 0.67 + j * 24)
                x += (j % 10 * 94 + 68 - x) * ease(u, 17.19, 17.91)
                y += (460 + j % 3 * 74 + 527 * ease(u, 17.69 + 0.24 * sin(j), 19.79 + 0.52 * cos(j)) + 44 * sin(7 * j + 1.56 * u) - y) * ease(u, 17.19, 17.91)
                x += 39 * t * sin(18 * j + u * 2.55)
                x = max(99, min(979, x))
                y = min(1061, y)
                with d.group(x, y, s=0.66 + 0.46 * wide):
                    if gold:
                        d.oval('FFF8B1/FFBD2D/C7750E', 0, 0, 27)
                        d.oval('FFFBCE', -9, -12, 7)
                    else:
                        d.oval('F5BDA7/CF7049/733526', 0, 0, 23)
                        d.oval('FFE4CA', -9, -9, 6)
            d.oval('0A152A', 540, 1354, 980, 364, k=3, a=0.8)
