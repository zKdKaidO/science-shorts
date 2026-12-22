from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    pan = ease(u, 3.34, 4.48)
    yy = 684 + 255 * ease(u, 8.78, 9.6)
    err = 95 * sin((u - 4) * 1.56) * (1 - ease(u, 10, 16.31))
    with vector_layer(img) as d:
        d.rect('020A18/14233B/04091B', 0, 0, 1080, 1920)
        d.oval('22486A', 790, 706, 713, 1101, k=3, a=0.47)
        for n in range(71):
            d.oval('D0E3F4', n * 367 % 1091, n * 229 % 1914, 1 + n % 3, a=0.43 + 0.18 * cos(n + u * 0.75))
        if pan < 1:
            with d.group(-1225 * pan, -277):
                d.rect('081127/21334A/102239', 0, 0, 1080, 1920)
                d.oval('A07958', 303, 984, 738, 912, k=3, a=0.7)
                d.rect('A46C4A/603826/271E21', 0, 1212, 1080, 708)
                for n in range(24):
                    y = 1250 + n * 27
                    d.line('332427', 2 + n % 3, (0, y), (354, y - 32, 785, y + 24, 1080, y - 9), a=0.2)
                d.oval('E9A34B', 429, 1269, 649, 147, k=3, a=0.51)
                with d.group(329, 956):
                    d.oval('181A26', 63, 282, 164, 18, a=0.66)
                    d.oval('4E686F/111E31', 7, 264, 129, 29)
                    d.oval('829AA1/28364B', 7, 254, 118, 21)
                    d.line('121F2C', 34, (0, 251), (-44, 51), (-15, -191), (42, -171))
                    d.line('6B899B', 11, (-5, 245), (-49, 51), (-21, -192), (42, -174))
                    d.oval('A4B4B6/1C293B', -44, 51, 31)
                    d.shape('30888C/125468/062532', (-28, -61), (11, -186), (70, -195), (146, -146), (146, 42), (56, 48), (-14, 23))
                    d.oval('FFB25A/FFC171', 145, -51, 49, 105)
                    d.oval('FFFBE3', 154, -51, 39, 97)
                    d.oval('FFE992', 168, -51, 159, k=3, a=0.64)
                with d.group(679, 906):
                    d.oval('251A26', 4, 309, 78, 11)
                    d.line('454352', 18, (0, 51), (0, 296))
                    d.line('CABFA0', 6, (-6, 51), (-6, 296))
                    d.oval('D09C54/814B20', 0, 0, 41, 82)
                    d.oval('FFE69D/BB7635/704022', -7, 0, 40, 82, k=1)
                    d.oval('F6BB62/955326', -7, 0, 31, 68)
                    for n in range(13):
                        y = -54 + n * 9
                        d.line('FFDB91', 2, (30 - 0.004 * y * y, y), (38 - 0.004 * y * y, y - 2))
                    d.shape('FFE6A4/C2803B', (-9, -47), (-25, -8), (-9, 28), (7, -8))
                for n in range(2):
                    with d.group(330 + 343 * n, 1232, r=0.19 - n * 0.35, s=ease(u, 0.44 + 1.59 * n, 1.37 + 1.63 * n) + 0.001):
                        d.rect('F8E3A4/C59965', -134, -34, 268, 68, a=0.82)
        with d.group(1290 * (1 - pan), yy):
            with d.group(246, 0):
                d.rect('9BA3B3/3E4D64', -92, -54, 83, 118)
                d.rect('DBC892/A07A39', -107, -42, 31, 89, k=1)
                for sign in [-1, 1]:
                    with d.group(-56, sign * 112):
                        d.rect('B5CBE2', -57, -45, 114, 91)
                        for m in range(5):
                            for f in range(4):
                                d.rect('285897/0C1B48', -53 + 22 * m, -41 + 21 * f, 19, 19)
                d.oval('F7D991/907C40/233551', 7, 0, 39, 169, k=1)
                d.oval('25364A/050D18', 16, 0, 36, 165, k=1)
                d.line('AABBC3', 5, (31, 0), (74, 0))
                d.oval('F6D782', 74, 0, 12)
            with d.group(790, err):
                d.rect('E8DDBF/927343/63451D', -15, -88, 143, 176)
                d.shape('FFE6B2/906D3F', (-15, -88), (20, -120), (148, -120), (128, -88))
                d.shape('A9935E/463C30', (128, -88), (148, -120), (148, 62), (128, 88))
                for n in range(7):
                    d.line('FFE79B', 2, (7 + 16 * n, -76), (7 + 16 * n, 73), a=0.45)
                for sign in [-1, 1]:
                    with d.group(58, sign * 169):
                        d.rect('C5DBF6', -81, -63, 162, 126)
                        for n in range(6):
                            for m in range(4):
                                d.rect('427CA3/0E2857', -78 + 26 * n, -60 + 30 * m, 23, 28)
                d.rect('D3DEED/4F5F76/0D1425', -121, -59, 153, 118)
                d.oval('F4F1DE/6F8296', -121, 0, 37, 60)
                d.oval('0C1728/315784', -121, 0, 27, 46)
                d.oval('87BFD9', -129, -9, 9, 19, a=0.67)
            if u > 9.76:
                for n in range(21):
                    d.oval('B9E7FF', 331 + n * 16, 0, 3, a=0.7)
                for sign in [-1, 1]:
                    d.line('7BDDC5', 5, (659 + sign * 71, 0), (659 + sign * 117, 0))
                    d.line('7BDDC5', 5, (659, sign * 71), (659, sign * 117))
                d.oval('FFDC8B', 659, 0, 12)
        d.oval('071326', 505, 1350 - 907 * ease(u, 8.78, 9.6), 849, 349, k=3, a=0.91)
    if u > 16.54:
        blit(img, text('Độ chính xác cỡ 1 mm', BV_XBOLD, 52, (255, 222, 147)), 521, 1319)
