from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    pan = ease(u, 10.12, 10.94)
    close = ease(u, 7.76, 9.83)
    height = 665 + 367 * pan
    t = (0.5 - 0.5 * cos(24 * pi * u)) * (1 - close) + (0.5 - 0.5 * cos(3.3 * u)) * close
    gap = t * (5 + 23 * close)
    base = (1 - t) * (5 + 23 * close)
    tip = 628 + 92 * t
    unfold = t
    with vector_layer(img) as d:
        d.rect('091B2B/0C4142/062128', 0, 0, 1080, 1920)
        d.oval('319776', 897, 1002, 970, 869, k=3, a=0.52)
        d.oval('589E84', 53, 200, 712, 1179, k=3, a=0.32)
        for n in range(31):
            xx = n * 443 % 1103 + 13 * cos(n + 0.59 * u)
            yy = n * 191 % 1843 + 8 * sin(0.57 * u + n)
            rr = 27 + 62 * (0.5 + 0.5 * sin(n * 17))
            d.oval('BDE4AA', xx, yy, rr, k=3, a=0.08 + 0.08 * sin(n * 17 + u * 0.33))
        for n in range(7):
            with d.group(165 * n, 1741 + 118 * sin(n), r=-1.8 + 0.46 * n + 0.05 * cos(0.92 * u + n)):
                d.shape('287268/073632', (0, 67), (-96, -61, -126, -235, 12, -376), (104, -185, 88, -46, 0, 67))
                d.line('86C98B', 3, (0, 54), (6, -319), a=0.22)
        with d.group(272 - 99 * close, height + 7 * sin(5 * u), s=0.77 + 0.25 * close):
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
            with d.group(-85, 116, r=0.57 * sin(67 * u) + 0.28):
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
                op = close
                y = -65 - [gap, 0, base][t]
                d.line(color, 3, (x, y - 28), (x, y + 30), a=op)
                d.oval(color, x, y - 52, 26, a=op)
                d.oval('092036', x, y - 52, 11, a=op)
        with d.group(776 + 56 * close, height, s=0.83):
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
        if 1.72 < u < 7.97:
            d.rect('071B2A', 157, 906, 734, 192, a=0.87)
            for n in range(12):
                d.oval('3A5F60', 231 + n * 53, 956, 13)
                if (u - 1.72) * 12 > n:
                    d.oval('FFE68B', 231 + n * 53, 956, 13)
        if u > 10.93:
            for v in [-1, 1]:
                x = 310 if v < 0 else 823
                h = base if v < 0 else gap
                d.oval('FFC657', x, height, 101, k=3, a=h / 31)
                for sign in [-1, 1]:
                    d.line('FFE9A7', 8, (x - 37, height + sign * (h + 42)), (x + 36, height + sign * (h + 42)))
        d.oval('051823', 510, 1348 - 907 * pan, 804, 376, k=3, a=0.87)
    if 2.87 < u < 7.96:
        blit(img, text('12 nhịp trong 1 giây', BV_XBOLD, 46, (251, 235, 187)), 519, 1036)
