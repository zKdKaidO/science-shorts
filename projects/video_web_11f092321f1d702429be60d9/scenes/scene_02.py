from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    pan = ease(u, 6.06, 7.48)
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
        with d.group(291 - 1276 * pan, 1017 + 10 * sin(u * 2.13), s=1.04):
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
        with d.group(824 - 1276 * pan, 1019, s=0.89):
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
        with d.group(521 + 1140 * (1 - pan), 1080):
            d.rect('CCDCDA/23659A/1C406A', -187, -140, 362, 458)
            d.shape('E8ECDF/88B6C1', (-187, -140), (-99, -239), (83, -239), (175, -140))
            d.shape('316394/183768', (175, -140), (240, -167), (240, 287), (175, 318))
            d.rect('FFF4CD/E1EEE7', -109, -275, 196, 39)
            d.oval('F6FFFC', -16, 73, 108, 111)
            d.shape('7DCEDE/035382', (-17, -14), (20, 48, 68, 104, -5, 137), (-99, 138, -54, 37, -17, -14))
            d.oval('24495A', 54, -187, 36, 13)
            with d.group(0, -128 * (1 - ease(u, 7.5, 8.67))):
                d.line('F6FBF5', 35, (-274, -432), (51, -432), (54, -187))
                for n in range(7):
                    d.line('E75847', 11, (-251 + 41 * n, -448), (-236 + 41 * n, -416))
                for n in range(5):
                    d.line('E75847', 11, (37, -389 + 41 * n), (69, -373 + 41 * n))
        d.oval('061821', 519, 426, 872, 395, k=3, a=0.9)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_02_f4de45e4a53d.jpg', u, 0.0, 4.86, credit='Nguồn · USFWS Midwest Region from Un')
