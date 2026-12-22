from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
        d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
        for i in range(28):
            d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
        d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
        up = ease(u, 4, 5.9)
        d.oval('FFF9AB', 819, 292 + 374 * up, 275, k=3, a=0.63)
        for j in range(4):
            x = 81 + j * 292
            lx = x
            ly = 1237 + 151 * sin(j * 8) + 955 * up
            y = 1237 + 151 * sin(j * 8) + 955 * up
            with d.group(x, y, r=0.49 * sin(j + u * 0.78), s=0.83):
                d.shape('EDDD7D/77A940/256437', (-298, 16), (-154, -186, 58, -172, 327, -36), (107, 198, -132, 173, -298, 16))
                d.line('B4C75B', 9, (-352, 24), (-219, 17, 56, -14, 325, -36))
                for i in range(8):
                    x = -218 + 57 * i
                    y = -x * 0.087 - 8
                    h = 107 - 5 * (i - 3) * (i - 3)
                    d.line('EBE593', 3, (x, y), (x + 56, y - 67, x + 103, y - h - 8), a=0.63)
                    d.line('D2D974', 3, (x, y), (x + 74, y + 57, x + 91, y + h - 5), a=0.57)
            z = (u * 0.77 + j * 0.39) % 1
            with d.group(lx - 18, ly - 632 + 556 * z * z, s=0.61):
                d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                d.oval('F4FFFE', -7, -36, 5, 4)
                d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
        with d.group(503, -308 + 1477 * up, r=-0.28, s=1.44):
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
        d.oval('092A2D', 508, 371, 944, 441, k=3, a=0.89 * (1 - ease(u, 5.49, 5.88)))
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_01_e2c71fe9bb69.jpg', u, 5.933333333333334, 8.833333333333334, credit='Nguồn · Evan Baldonado')
