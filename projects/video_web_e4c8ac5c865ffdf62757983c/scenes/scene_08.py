from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        if 7.66 < u < 13.63:
            tip = 796
            grow = 1 + 0.92 * ease(u, 9.67, 11.54)
            fall = min(1, max(0, (u - 12.49) * 1.73)) ** 2
            pull = weight = ease(u, 8.24, 9.54) * (1 - ease(u, 12.16, 12.57))
            d.rect('092434/1C5062/0E2A40', 0, 0, 1080, 1920)
            d.oval('6FCDD5', 477, 1023, 776, 766, k=3, a=0.53)
            d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.1)
            water = 1466
            d.oval('499CA6', 540, water, 478, 57)
            d.oval('246476', 540, water, 464, 45)
            with d.group(514, tip):
                d.shape('A34D29/FFE49D/70321C', (68, -1080), (214, -1080), (53, 0), (-57, 0), k=1)
                for j in range(6):
                    d.line('733D28', 3, (92 + 18 * j, -1077), (-40 + 15 * j, -8), a=0.42)
                d.oval('8F472A/DA924A', -2, 0, 56, 20)
                d.oval('EABE74', -2, 1, 40, 13)
            if grow > 0.005:
                rad = grow * 89
                cy = tip + rad + 24 + fall * 612 + sin(6 * u) * 5
                w = 50 * (1 - ease(fall, 0, 0.022))
                if w > 1:
                    d.shape('8FD6E6/4DA1AC', (514 - w, tip - 4), (514 - w, tip + 47, 514 - rad, cy - 48, 514 - rad * 0.95, cy), (514 + rad * 0.95, cy), (514 + rad, cy - 48, 514 + w, tip + 47, 514 + w, tip - 4))
                with d.group(514, cy, s=rad / 52, sy=rad / 51):
                    d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                    d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                    d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                    d.oval('F4FFFE', -7, -36, 5, 4)
                    d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
                for side in (-1, 1):
                    xx = 514 + side * 58
                    d.line('FFDD80', 8, (xx + side * 41, tip + 108), (xx, tip + 6), a=pull)
                    d.shape('FFDD80', (xx, tip - 8), (xx - 21 * side, tip + 36), (xx + 31 * side, tip + 23), a=pull)
                yy = cy + rad + 28
                if yy < 1444:
                    d.line('ACF2FF', 10, (514, yy), (514, yy + 66), a=weight)
                    d.shape('ACF2FF', (514, yy + 95), (491, yy + 57), (537, yy + 57), a=weight)
            d.rect('42AABE/0A3154', 62, water, 956, 607, a=0.78)
            d.line('94E2E7', 6, (62, water), (74, water + 75, 1006, water + 75, 1018, water))
            for i in range(3):
                a = (u * 0.64 + 0.33 * i) % 1
                d.oval('92E8EC', 529, 1465 + 18 * a, 309 * a, 28 * a, a=(1 - a) * 0.22)
        else:
            d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
            d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
            for i in range(28):
                d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
            d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
            mature = True
            L = 310
            t = u if u <= 7.66 else u - 13.65
            bend = ease(t, 2.29, 4.04) - ease(t, 4.46, 4.89)
            angle = 0.19 - 0.54 * bend + 0.28 * (ease(t, 4.55, 4.99) - ease(t, 5.11, 5.81))
            volume = 0.19 + 0.84 * ease(t, 1.2, 4.43)
            squeeze = 0.19 * (ease(t, 4.31, 4.69) - ease(t, 4.8, 5.14))
            fly = min(1, max(0, t - 4.88) * 0.72)
            with d.group(385 - 345 * fly, 1225 + 85 * fly, s=1.31 - 0.49 * fly):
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
