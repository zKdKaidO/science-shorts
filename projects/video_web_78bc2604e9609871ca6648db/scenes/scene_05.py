from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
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
        heat = 0.64 + 0.72 * ease(u, 1.06, 2.58) + 0.39 * ease(u, 9.69, 11.46)
        with d.group(500, 868, s=1.13):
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
            with d.group(0, -127, s=1, sy=0.77):
                d.oval('0D141E', 7, 148, 583, 219, k=3)
                with d.group(349, 0, r=-0.34):
                    d.rect('ACB0A9/545555', 0, -21, 390, 58)
                    d.rect('402B2A/1E1B1D', 83, -44, 415, 85)
                d.shape('684030/D97642/763423', (-403, 0), (407, 0), (377, 151), (321, 271, -308, 277, -366, 140), k=1)
                d.oval('F9DAB8/848580/FFFFDB', 0, 0, 408, 180)
                d.oval('0D1720/1D2630/525C62', 0, 1, 392, 165)
                d.oval('78482F/42281D', 0, 28, 338, 111)
        z = ease(u, 4.4, 6.96)
        if z < 1:
            with d.group(496, 691, s=1 - 0.73 * ease(u, 2.44, 4.25)):
                d.oval('E8AE42/FFDC59', 0, 33, 201, 69)
                d.shape('FFF495/EBBC45', (-102, -59), (89, -49), (131, 4), (-96, 46))
        if z > 0.001:
            with d.group(497, 636, s=1.18 * z, sy=1.09 * z):
                d.oval('C6E7EB/763A26', 0, 0, 327, 308)
                d.oval('EBD198/FDCB73/BF693C', 0, 0, 311, 292, k=2)
                clump = 0.01 + 0.97 * ease(u, 10.04, 14.77)
                with d.group(r=0.14 * sin(3 * u) + 0.32 * max(u - 13.25, 0)):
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
                if u > 13.12:
                    with d.group(93 * sin(u * 6), 109 * cos(u * 6), r=0.25 * sin(u * 5)):
                        for a in (-1, 1):
                            with d.group(0, 18 * a, r=-0.74 + 0.068 * a):
                                d.shape('FCBA68/813C22/42262A', (0, -9), (1085, -21), (1085, 21), (0, 9))
                                d.line('FFE0AC', 4, (0, -5), (980, -9), a=0.62)
        d.oval('142235', 512, 1364, 911, 356, k=3, a=0.9)
