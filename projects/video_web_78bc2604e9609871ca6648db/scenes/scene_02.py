from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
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
        lift = 0.85 * ease(u, 0, 4.3) + 0.15 * ease(u, 4.61, 6.3)
        with d.group(537, 1128, s=1.03):
            d.oval('0D141E', 7, 148, 583, 219, k=3)
            with d.group(349, 0, r=-0.34):
                d.rect('ACB0A9/545555', 0, -21, 390, 58)
                d.rect('402B2A/1E1B1D', 83, -44, 415, 85)
            d.shape('684030/D97642/763423', (-403, 0), (407, 0), (377, 151), (321, 271, -308, 277, -366, 140), k=1)
            d.oval('F9DAB8/848580/FFFFDB', 0, 0, 408, 180)
            d.oval('0D1720/1D2630/525C62', 0, 1, 392, 165)
            d.oval('78482F/42281D', 0, 28, 338, 111)
            spin = 0.46 * ease(u, 0, 4)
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
        with d.group(509 + 27 * sin(u * 0.91), 1050 - 463 * lift, s=1.11):
            for i in range(7):
                x = 23 * i - 70
                n = (33 if i % 2 else 23) * sin(i + u * 2.7)
                z = 93 + lift * (320 + 72 * sin(i * 17))
                for (w, col) in [(23, 'AB5D1F'), (18, 'FFCF6D'), (8, 'FFF2C8')]:
                    d.line(col, w, (x + 11, -6), (x + 59 + n, 77, x - 62 + n, z * 0.6, x + 10 + n, z))
            with d.group(-72, 29, r=0.21):
                for a in (-1, 1):
                    with d.group(0, 18 * a, r=-0.74 + 0.068 * a):
                        d.shape('FCBA68/813C22/42262A', (0, -9), (1085, -21), (1085, 21), (0, 9))
                        d.line('FFE0AC', 4, (0, -5), (980, -9), a=0.62)
            with d.group(0, 33, s=0.09 + 1.15 * ease(u, 3.02, 4.7)):
                d.shape('FFF5C2/FFDE81/E79343', (-116, 29), (-156, -15, -97, -67, -54, -47), (-11, -102, 41, -47, 58, -45), (146, -57, 149, 58, 117, 74), (65, 122, -47, 128, -116, 29))
                for i in range(22):
                    d.oval('FFFAC9/E3AB51', 93 * cos(i * 8.37), 24 + 58 * sin(i * 2.86), 19 + i % 13, 16 + i % 19, a=0.71)
        d.oval('0F192A', 519, 1344, 1082, 364, k=3, a=0.98)
