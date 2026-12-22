from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        with d.group(539, 361, r=0.16, s=0.85):
            d.line('EBD8B0', 12, (-138, 0), (138, 0))
            for side in (-1, 1):
                with d.group(side * 97, 0):
                    d.rect('538CCD/213569', -53, -32, 106, 64)
                    for i in range(5):
                        d.line('9BC4EB', 3, (-52 + i * 26, -32), (-52 + i * 26, 32))
                    d.line('9BC4EB', 3, (-53, 0), (53, 0))
            d.rect('FFE8A4/BA7529', -38, -49, 76, 96)
            d.oval('463741', 0, 42, 35, 14)
            d.oval('FFEEAC', 0, 48, 13, 8)
        for i in range(5):
            t = (u * 0.53 + i * 0.2) % 1
            r = 106 + 517 * t
            d.line('FCE09C', 5, *[(539 + r * cos(0.855 + 0.024 * j), 361 + r * sin(0.855 + 0.024 * j)) for j in range(60)], a=0.69 - 0.39 * t)
        for j in range(3):
            active = ease(u, 0.54 + 0.63 * j, 1.2 + 0.63 * j)
            if u < 12.61 or j == 1:
                with d.group(212 + j * 326, 953, s=0.58):
                    d.rect('A2B0C0/2D344B', -136, -224, 272, 448)
                    d.rect('152C45', -123, -211, 246, 420)
                    d.rect('315962', -109, -171, 218, 323)
                    for k in range(3):
                        d.line('7FAA9D', 14, (-94 + k * 71, 141), (k * 71 - 101, -22), (-67 + 85 * k, -146))
                        d.line('D9CC99', 12, (-105, k * 95 - 100), (110, k * 82 - 77))
                    d.oval('E7F5EB', 0, 180, 15)
                    d.line('778291', 7, (-32, -191), (32, -191))
                    d.oval('FF814D', 11, -6, 24, a=active)
                    d.oval('FFF7CC', 11, -6, 9, a=active)
        if u > 12.61:
            with d.group(216, 931, s=0.55):
                d.oval('181324', 0, 153, 225, 45, a=0.73)
                d.shape('F5F3DF/9AAAC5/334064', (-208, 0), (-175, 144, -99, 165, 0, 165), (122, 166, 177, 123, 208, 0))
                d.oval('EBEBD5', 0, 0, 211, 69)
                d.oval('CD7532/AA4928', 0, 5, 189, 54)
                for j in range(10):
                    d.line('FCE3A4', 6, (-157 + j * 25, 6), (j * 23 - 174, -75, j * 27 - 101, 92, j * 28 - 97, 7))
                for j in range(16):
                    d.oval('66B13C', 137 * cos(j * 2.4), 34 * sin(j * 3.15), 13, 8)
                for j in range(3):
                    x = -81 + j * 86
                    d.line('FFF6CF', 9, (x, -48), (x + 66 * sin(u + j), -122, x - 73, -147, x + 15 * sin(u), -207), a=0.44)
                d.line('B27D46', 14, (130, 18), (253, -221))
                d.line('E4BE7F', 12, (132, 24), (290, -194))
            with d.group(867, 942, s=0.43):
                d.oval('100E20', 0, 246, 317, 34)
                for side in (-1, 1):
                    d.line('A49B84', 22, (side * 126, 4), (side * 259, 239))
                    d.line('D2D1B7', 15, (side * 54, 132), (side * 208, 152))
                    d.oval('897758/403E46', side * 257, 239, 70, 19)
                d.shape('6B7587/222B39', (-67, 108), (-92, 199), (92, 199), (67, 108))
                d.rect('994F20/FFC84F/995021', -192, -89, 384, 221, k=1)
                for i in range(25):
                    xx = i * 179 % 362 - 179
                    yy = i * 137 % 182 - 69
                    d.shape('FFED9A', (xx, yy), (xx + 9, yy - 18), (xx + 21, yy + 14), a=0.45)
                d.rect('D3D7CF/5F6173', -214, 111, 428, 36)
                d.rect('394873', -201, -121, 402, 43)
                d.line('D6D7CA', 13, (108, -114), (108, -281))
                with d.group(108, -265, r=0.6):
                    d.shape('F1E5CE/A8B6CA', (-104, -7), (-85, 89, 87, 89, 104, -7))
                    d.line('D2C8BE', 7, (-85, 0), (0, -56), (85, 0))
                    d.oval('FFDB83', 0, -51, 14)
                d.rect('363645', -160, -194, 118, 75)
                d.rect('E1D4B4', -148, -180, 97, 36)
                d.oval('81FCBC' if active else '686473', -98, -164, 18)
                d.oval('8AFFB7', -98, -164, 103, k=3, a=0.71 * active)
