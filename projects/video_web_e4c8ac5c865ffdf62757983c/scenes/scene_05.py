from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
        d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
        for i in range(28):
            d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
        d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
        if u < 15.38:
            zoom = ease(u, 10.29, 13.66)
            with d.group(295 - 471 * zoom, 854 + 89 * zoom, r=-0.18, s=1.18 + 3.16 * zoom):
                d.shape('B18652/704123/3D2823', (-961, 17), (-411, -28, 291, -17, 1061, -57), (1061, 57), (344, 71, -153, 113, -961, 142))
                for i in range(31):
                    x = i * 395 % 1800 - 894
                    y = 15 - x * 0.037 + 53 * sin(i) * sin(i)
                    d.line('DCAB70' if i % 2 else '412823', 4 + i % 6, (x, y), (x + 24, y - 13, x + 76, y + 14, x + 108, y - 4), a=0.59)
                d.oval('121814', 0, 1, 291, 41, k=3, a=0.88)
                for i in range(3):
                    for side in (1, -1):
                        x = -137 + i * 68
                        dx = -251 + 130 * i + side * 38
                        d.line('242229', 10, (x, -103), (dx, -59 + 17 * side), (dx + 46 * i - 49, 4), (dx + 46 * i - 85, 7))
                        d.oval('3E333C', dx, -59 + 17 * side, 10, 8)
                d.line('524535', 7, (-179, -96), (-143, 0))
                d.oval('4D3932/292129/11121C', -4, -101, 176, 53)
                for i in range(7):
                    d.oval('FFC64B/BD5527', -66 + 29 * i, -91 + 3 * cos(i), 10, 24)
                with d.group(-22, -127, r=0.29 + 0.013 * sin(u * 3.44)):
                    d.shape('E75232/CE1A23/692638', (-121, -18), (26, -79, 146, -49, 204, 39), (98, 84, -31, 49, -121, -18))
                    d.shape('ECD5AF/B89577/67554D', (-156, -13), (-65, -88, 75, -91, 170, -48), (261, -18, 262, 50, 170, 71), (54, 79, -79, 35, -156, -13))
                    d.shape('514541/332E32/242633', (84, -67), (164, -61, 271, -31, 219, 47), (198, 72, 156, 78, 118, 66), (154, 28, 132, -42, 84, -67))
                    for i in range(10):
                        d.line('E2CDAB', 2, (72 + i * 6, -53 + i * 11), (146, -46 + i * 11, 188 + i * 3, -42 + i * 10), a=0.55)
                    for i in range(5):
                        d.line('AEA184', 2, (125 + 19 * i, -51 + i * 8), (154 + 15 * i, 14, 140 + 14 * i, 64 - i * 4), a=0.62)
                    for i in range(15):
                        x = -101 + 41 * (i % 5) + 11 * sin(7 * i)
                        y = -21 + 33 * (i // 5) - 0.068 * x
                        if x > -86 or y < 17:
                            d.oval('2B2530', x, y - 12, 7 + i % 5, 10 + i % 4)
                    d.line('F7E6CD', 4, (-140, -22), (-42, -83, 64, -79, 125, -60), a=0.62)
                d.oval('97724C/44382E/1B1A1C', -170, -126, 44, 51)
                d.oval('100F17', -191, -137, 19, 17)
                d.oval('FFF6D7', -196, -142, 5)
                d.oval('B66C42', -209, -119, 9)
                d.line('2D242A', 4, (-213, -120), (-235, -139), (-252, -134))
                big = 1.65 + 1.35 * ease(u, 3.62, 9.8) - 2.47 * zoom
                with d.group(186 + big * 50, -80 - 14 * big, s=big):
                    d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                    d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                    d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                    d.oval('F4FFFE', -7, -36, 5, 4)
                    d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
            for x in (154, 911):
                for y in (423, 1119):
                    d.line('FEEDB0', 9, (x, y + (68 if y < 750 else -68)), (x, y), (x + (68 if x < 520 else -68), y), a=zoom)
        else:
            with d.group(474, 926, s=1.26):
                mature = True
                volume = 0.69
                L = 291
                angle = 0.18
                fly = squeeze = bend = 0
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
            d.rect('C1F4F6', 0, 320 + 861 * ease(u, 15.39, 18.46), 1080, 6, a=0.91)
