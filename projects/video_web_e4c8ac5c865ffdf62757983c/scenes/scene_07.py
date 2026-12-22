from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
        d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
        for i in range(28):
            d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
        d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
        if u < 8.52:
            mature = True
            L = 228 + 112 * ease(u, 0.45, 1.8)
            volume = 0.12 + 1.01 * ease(u, 3.97, 7.06)
            squeeze = fly = 0
            bend = ease(u, 5.23, 7.6)
            angle = 0.24 - 0.61 * bend
            with d.group(462, 971, s=1.46):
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
                d.oval('FFB344', -68, 0, 135, 143, k=3, a=0.55 * (ease(u, 1.76, 2.59) - ease(u, 3.48, 4.26)) + 0.3 * bend)
        else:
            b = ease(u, 9.82, 14.21) - ease(u, 14.63, 14.98)
            q = max(0, u - 14.98)
            off = 327 * b - 71 * sin(q * 19) * max(0, 1 - 1.6 * q) ** 2
            d.rect('673D32/381E20', 0, 755, 319, 393)
            d.rect('F9BD79/935028', 0, 753, 333, 48)
            for i in range(46):
                x = 245 + i * 14
                y = 724 + off * (i / 45) ** 2
                with d.group(x, y, r=atan2(2 * off * i / 45, 633)):
                    d.rect('D1FFFF/429EAB', -9, -30, 19, 60)
                    d.line('195361', 3, (0, -29), (0, -6 if i % 5 else 9))
            d.rect('A85F2B/512C24', 0, 610, 286, 88)
            d.oval('75482A', 288, 659, 13, 42)
            h = ease(u, 14.63, 14.89)
            with d.group(806 + 465 * h, 656 + 251 * b - 291 * h):
                d.shape('FFD7A1/DE895D', (2, 34), (-33, 24, -47, -7, -36, -41), (21, -187), (91, -289, 171, -373, 244, -412), (388, -445, 450, -362, 470, -215), (491, -72), (297, -142), (203, -190, 142, -153, 114, -111), (51, 19), (38, 44, 12, 45, 2, 34))
                with d.group(7, -13, r=0.43):
                    d.oval('FFE5C0/FFBD91', 0, 0, 29, 43)
                    d.line('FFF0D0', 5, (-21, -12), (-26, 21, -11, 22))
                d.line('BB634E', 5, (-4, -123), (23, -108, 62, -92, 77, -87))
                d.line('BB634E', 4, (30, -187), (69, -156, 92, -147))
            t = min(1, max(0, (u - 14.89) * 0.53))
            with d.group(654 - 280 * t, 644 + 138 * b - 1130 * t + 758 * t * t, r=-t * 6):
                d.oval('FFED88/C36827', 0, 0, 47, 46)
                d.oval('FFFAE8', -14, -19, 11, 8)
