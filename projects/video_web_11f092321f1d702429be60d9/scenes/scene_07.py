from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    pan = ease(u, 9.88, 10.8)
    yy = 1021 - 287 * pan
    swell = 101 * (ease(u, 2.15, 5.02) - ease(u, 8.26, 10.52)) + 89 * ease(u, 12, 14.1)
    travel = ease(u, 3.41, 7.55) - ease(u, 8.32, 10.27) + ease(u, 12.31, 16.58)
    with vector_layer(img) as d:
        d.rect('041324/12354A/041727', 0, 0, 1080, 1920)
        d.oval('50AF99', 220, 851, 823, 899, k=3, a=0.36)
        for n in range(28):
            d.oval('6BD4C9', n * 638 % 1193, n * 981 % 1937 + 8 * sin(n + u), 2 + n % 5, a=0.16)
        with d.group(526, yy):
            if pan > 0.1:
                with d.group(-377, 0, s=1.04):
                    base = swell * 0.77
                    gap = 50 * ease(u, 16.3, 18.33)
                    tip = 603 + 195 * ease(u, 16.43, 18.36)
                    unfold = 0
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
            for sign in [-1, 1]:
                y = sign * (55 - pan * 30)
                d.shape('112332/264F62', (-288, 0), (-288, y), (-288, y, -281, y + sign * swell, -181, y + sign * swell), (-60, y + sign * swell, -29, y, 88, y), (302, y), (302, 0))
                d.line('81D7D7', 10, (-288, y), (-288, y, -281, y + sign * swell, -181, y + sign * swell), (-60, y + sign * swell, -29, y, 88, y), (302, y))
                d.line('E6FFEF', 3, (-288, y), (-288, y, -281, y + sign * swell, -181, y + sign * swell), (-60, y + sign * swell, -29, y, 88, y), (302, y))
            x = 185 - 381 * travel
            for n in range(21):
                xx = x + 8 * n - 80
                r = (38 - pan * 22) * (1 + 0.85 * travel * max(0, 1 - abs(xx + 182) / 116))
                d.oval('FFEF98/F0AD31/C16C0E', xx, 0, 23, r)
            for n in range(6):
                d.oval('F7D98E', x + 22 * n - 57, 7 * sin(2 * u + n), 6)
            if u > 16.04:
                d.line('F59F8A', 13, (58, 12), (287 + 99 * ease(u, 16.45, 18.9), 12))
            if 2.8 < u < 6.9 or 12.51 < u < 15.8:
                for v in [-1, 1]:
                    end = v * (183 + 35 * sin(3 * u))
                    d.line('C2EFD7', 6, (-180, end), (-180, end + v * 58))
                    d.shape('C2EFD7', (-180, end + v * 76), (-195, end + v * 54), (-165, end + v * 54))
        d.oval('061625', 531, 446 + 909 * pan, 843, 397, k=3, a=0.93)
