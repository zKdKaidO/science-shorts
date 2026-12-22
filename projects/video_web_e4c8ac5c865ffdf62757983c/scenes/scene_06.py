from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
        d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
        for i in range(28):
            d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
        d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
        mature = u > 15.25
        L = 237 + 98 * ease(u, 11.9, 13.8)
        bend = 0.31 * ease(u, 16, 18)
        volume = 0.24 + 0.64 * ease(u, 0, 3.4) - 0.88 * ease(u, 9.72, 10.3)
        fly = ease(u, 8.31, 9.64)
        angle = -0.14 + 0.26 * sin(3 * u) * ease(u, 2.36, 3.35) * (1 - ease(u, 6.8, 7.42)) + 0.82 * ease(u, 7.52, 8.55) - 0.71 * ease(u, 9.68, 11.3)
        squeeze = 0.26 * (ease(u, 7.63, 8.21) - ease(u, 8.24, 8.58))
        with d.group(393 + 188 * ease(u, 15, 17), 1231 - 75 * ease(u, 16, 18), s=1.26 + 0.67 * ease(u, 16, 18)):
            d.shape('695153/312631/201C2A', (-742, -356), (-338, -396, -72, -272, -35, -110), (52, -19, 18, 130, -100, 209), (-410, 440, -577, 280, -742, 145))
            for i in range(4):
                x = -385 + i * 88
                d.line('F4B361' if mature else '77646C', 17, (x, -276 + 18 * i * i), (x + 114, -98, x + 91, 84, x - 17, 276 - i * 34), a=0.71)
                for j in range(3):
                    d.oval('FFDB75' if mature else 'FFF0CC', x + 35 + 34 * sin(j), -134 + 121 * j, 16, 12)
            d.oval('181923', -12, 4, 102, 86)
            if mature:
                with d.group(-11, -9, r=-0.19, sy=1 - 0.48 * bend):
                    d.line('90352C', 49, (-112, -118), (-26, -96, -97, -38, -25, -21), (-64, 18, -92, 33, -57, 95))
                    d.line('FF8F4A', 27, (-112, -118), (-26, -96, -97, -38, -25, -21), (-64, 18, -92, 33, -57, 95))
                    d.line('FFDD8F', 7, (-116, -123), (-32, -96, -104, -38, -30, -22), (-66, 12, -98, 32, -55, 93))
            with d.group(0, 0, r=angle):
                d.shape('99552F/FFDC7A/C47932', (-19, 14), (-33, -80, -46, -L + 32, -6, -L), (42, -L + 10, 24, -67, 25, 14), k=1)
                for j in range(10):
                    d.line('FFDE94', 4, (21, -0.36 * L - 0.057 * L * j), (43, -0.43 * L - 0.057 * L * j))
                d.line('FFFBCC', 5, (-18, -54), (-21, -L + 68, -6, -L + 12))
            d.oval('F4B738/A75A2D', 0, 0, 48)
            d.oval('492A29', 0, 0, 32)
            d.oval('FFD372/AE652B', 0, 0, 21)
            if volume > 0.01:
                offset = volume * 110
                gx = L * 0.77 * sin(angle) + offset * cos(angle) + fly * 662
                gy = -L * 0.77 * cos(angle) + offset * sin(angle) - fly * 214 + fly * fly * 121
                with d.group(gx, gy, r=angle, s=volume * 2.11 * (1 - squeeze), sy=volume * 2.11 * (1 + squeeze)):
                    d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                    d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                    d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                    d.oval('F4FFFE', -7, -36, 5, 4)
                    d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
            for j in range(11):
                a = -0.51 + 0.13 * j
                d.oval('FFEAA5', L * 1.22 * sin(a), -L * 1.22 * cos(a), 6, a=ease(u, 5.15, 6.4) * (1 - ease(u, 9.1, 9.76)))
            d.oval('FFB344', -68, 0, 135, 149, k=3, a=0.41 * ease(u, 15.42, 16.34))
