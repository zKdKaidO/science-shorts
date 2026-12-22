from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    close = ease(u, 2.61, 4.43)
    pan = ease(u, 9.43, 10.07)
    second = 0.5 - 0.5 * cos(max(0, u - 12.08) * 2.94)
    gap = 46 * (ease(u, 0.32, 1.53) - close + second)
    base = 42 * ease(u, 9.97, 11.38) * (1 - second)
    tip = 616 + 185 * (ease(u, 0.37, 1.85) - close + second)
    unfold = gap / 46
    yy = 1048 - 288 * pan
    with vector_layer(img) as d:
        d.rect('041324/12354A/041727', 0, 0, 1080, 1920)
        d.oval('50AF99', 220, 851, 823, 899, k=3, a=0.36)
        for n in range(28):
            d.oval('6BD4C9', n * 638 % 1193, n * 981 % 1937 + 8 * sin(n + u), 2 + n % 5, a=0.16)
        with d.group(133, yy, s=1.03):
            if u > 2.04:
                pos = tip - 31 - 417 * ease(u, 4.21, 11.72)
                d.oval('FFDE68', pos, 0, 77, 32, k=3)
                d.oval('FFCC52/F18323', pos, 0, 33, 9)
            for v in [-1, 1]:
                d.line('F49989', 12, (0, 0), (tip - 57, 5 * v), (tip, 16 * v))
                for f in range(10):
                    m = tip - 49 + 5 * f
                    d.line('FFCEAA', 4, (m, (6 + f) * v), (m + 6, (13 + f + 11 * unfold) * v))
            d.shape('A4C9AD/4A7E78/183043', (61, -39 - base), (214, -36 - base, 297, -28, 356, -28), (469, -28, 581, -22 - gap, 671, -gap), (571, 4 - gap, 472, 0, 356, 0), (267, 0, 174, -base, 61, -base))
            d.shape('15232D/508486/193041', (61, base), (174, base, 277, 0, 356, 0), (472, 0, 571, gap, 671, gap), (599, 29 + gap, 483, 31, 356, 31), (271, 33, 175, 44 + base, 61, 54 + base))
            d.line('A2BFAE', 4, (123, -34 - base), (234, -30 - base, 273, -23, 356, -23), (491, -21, 532, -20 - gap, 655, -gap - 3))
            d.line('081929', 4, (80, -base), (185, -base, 251, 0, 356, 0), (475, 0, 574, -gap, 660, -gap))
            d.oval('0A1D26', 152, -base - 16, 23, 7)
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
            for t in range(3):
                color = ['FFF4CB', '65E2ED', 'FFBE49'][t]
                x = 636 - t * 249
                op = 1
                y = -65 - [gap, 0, base][t]
                d.line(color, 3, (x, y - 28), (x, y + 30), a=op)
                d.oval(color, x, y - 52, 26, a=op)
                d.oval('092036', x, y - 52, 11, a=op)
            for (x, lo, hi) in [(630, 0, 4.91), (137, 5.37, 7.47), (386, 7.55, 9.56), (137, 10.12, 11.97)]:
                if lo < u < hi:
                    z = 72 + 21 * sin(u * 4)
                    for n in range(28):
                        a = tau * n / 28
                        d.line('FFE6A3', 5, (x + z * cos(a), z * sin(a)), (x + z * cos(a + 0.15), z * sin(a + 0.15)))
        d.oval('041627', 516, 429 + 916 * pan, 851, 380, k=3, a=0.91)
