from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    pan = ease(u, 0.3, 2)
    move = ease(u, 6.98, 7.64)
    slow = ease(u, 8.28, 9.31)
    yy = 660 + 259 * move
    xx = 119 + 101 * ease(u, 2.87, 4.36) - 118 * slow
    t = 1 - cos(u * 14)
    if u > 8.56:
        t = 2 * ease(u, 9.13, 13.01) * (1 - ease(u, 13.44, 14.73)) + 2 * ease(u, 15.56, 17.53)
    reach = 43 + t * 106
    with vector_layer(img) as d:
        d.rect('041324/12354A/041727', 0, 0, 1080, 1920)
        d.oval('50AF99', 220, 851, 823, 899, k=3, a=0.36)
        for n in range(28):
            d.oval('6BD4C9', n * 638 % 1193, n * 981 % 1937 + 8 * sin(n + u), 2 + n % 5, a=0.16)
        if pan < 1:
            with d.group(675 + 826 * pan, yy, s=0.74):
                d.shape('C52F42/781D37', (92, -49), (243, -74, 320, -30, 354, 17), (286, 69, 177, 46, 90, 54))
                for n in range(6):
                    with d.group(144, 0, r=n * 0.52 - 1.38):
                        d.shape('FFBB94/EA4C59/8A123C', (0, -19), (-106, -48, -130, -141, -223, -93), (-319, -29, -191, 43, -146, 38), (-75, 37, -20, 28, 0, 19))
                        d.line('FFDF99', 3, (-17, 2), (-134, -8, -148, -91, -203, -57), a=0.56)
                d.oval('DB3744/670F2E', 73, 0, 47, 69)
                d.oval('481C29', 72, 1, 31, 52)
                for n in range(6):
                    d.line('EDC688', 4, (64, 8), (-109 + n * 21, -49 - n * 6))
                    d.oval('FFE486/DE783E', -109 + n * 21, -49 - n * 6, 11, 7)
        with d.group(0, yy + 1131 * (1 - pan)):
            d.rect('97CFDA/142840/6297A9', 490, -98, 471, 429, k=1, a=0.44)
            d.rect('F5C566/BE7226/70431A', 499, 94, 453, 229, a=0.75)
            d.line('FFE3A7', 7, (497, 94), (648, 94), (722, 93 + 11 * sin(6 * u) * t, 783, 95, 950, 94))
            d.line('ADF4FF', 8, (490, -98), (490, 331), (961, 331), (961, -98))
        with d.group(xx, yy - 82, s=0.86, r=0.215):
            d.shape('12494D/071B27', (-105, 100), (-160, 133), (-392, 484), (-183, 358), (-31, 169))
            d.shape('34887B/052639', (-82, 132), (-305, 496), (-93, 334), (0, 186))
            with d.group(-85, 116, r=0.57 * sin(29 * u) + 0.28):
                for n in range(8):
                    with d.group(0, 0, r=0.107 * n - 0.42, s=1 - 0.038 * n):
                        d.shape('A8D4C1/427173/0E3140', (0, 0), (-56, -53, -339, -212, -474, -206), (-431, -128, -181, -37, 0, 15), a=0.85)
                        d.line('BADAD1', 3, (-12, -7), (-424, -183), a=0.32)
            d.shape('5EA888/0E645E/072438', (-202, 288), (-193, 170, -142, -80, -21, -100), (101, -118, 133, 1, 91, 113), (52, 212, -90, 261, -202, 288))
            d.shape('EEE5CE/9DBCB0/327672', (89, 17), (104, 149, -14, 267, -159, 279), (-64, 215, -86, 69, 12, 9))
            d.oval('3FAD7C/165C54/082237', -6, -17, 126, 114)
            d.shape('FFC871/CB452C/721628', (100, 11), (119, 70, 84, 137, 52, 177), (-14, 142, -38, 102, -43, 55), (41, 20))
            for n in range(26):
                xx = -32 + n % 5 * 25 + n % 2 * 3
                yy = 60 + n // 5 * 16 + 0.12 * xx
                d.oval('FAC965/B52B18/661731', xx, yy, 13, 11, a=0.89)
            for n in range(24):
                xx = -91 + n * 31 % 154
                yy = -65 - 37 * cos(xx * 0.013) + n % 3 * 13
                d.oval('AFE394/3AB388/136869', xx, yy, 14, 12, a=0.53)
            d.shape('081C29/062C33', (-93, -10), (-12, -65), (63, -25), (105, -1), (27, 9), (-36, 34))
            d.oval('EAE3C8', -48, 19, 22, 11)
            d.oval('C2AE73/8D895E', 14, -25, 32)
            d.oval('010C16', 14, -25, 28)
            d.oval('317181', 13, -19, 18, k=3)
            d.oval('E2FCFF', 7, -35, 7)
            d.oval('E3F7FD', 20, -14, 3)
            d.shape('709A96/152B3B/03111C', (71, -26), (193, -32, 362, -12, 501, -1), (428, 5, 240, 15, 82, 27))
            d.line('A4BFC6', 3, (115, -23), (210, -25, 400, -7, 494, -2))
            d.line('01070E', 4, (84, 1), (500, 0))
            d.oval('101823', 131, -14, 17, 5)
            with d.group(465, 0, r=0.28):
                tip = reach
                unfold = t / 2
                for v in [-1, 1]:
                    d.line('F49989', 12, (0, 0), (tip - 57, 5 * v), (tip, 16 * v))
                    for f in range(10):
                        m = tip - 49 + 5 * f
                        d.line('FFCEAA', 4, (m, (6 + f) * v), (m + 6, (13 + f + 11 * unfold) * v))
                if 13.43 < u < 15.4:
                    d.oval('FFDE85/DB8F28', tip - 23, 2, 34, 15)
        d.oval('071427', 508, 1341 - 899 * move, 818, 296, k=3, a=0.85)
