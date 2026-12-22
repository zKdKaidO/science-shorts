from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        if u < 13.92:
            with d.group(402, 755):
                d.oval('5ACDE0', 0, 0, 216, k=3, a=0.72)
                d.oval('5DBDD8/266BAA/112954', 0, 0, 155)
                d.shape('ABD398/478863', (-132, -59), (-92, -109), (-58, -116), (-28, -109), (0, -82), (-11, -31), (-43, -26), (-61, 11), (-87, -8), (-104, -48))
                d.shape('C9D27F/358779', (-65, 6), (-32, 2), (18, 29), (10, 59), (-9, 81), (-42, 127), (-49, 91), (-73, 49))
                d.shape('A6D07D/63936D', (59, -103), (91, -96), (131, -54), (143, -4), (112, 5), (74, -12), (94, -32), (51, -54))
                d.oval('DDFBFF', -24, -136, 45, 8)
                for j in range(8):
                    y = j * 30 - 103
                    x = 41 * sin(j * 5)
                    d.line('E2F6F5', 6 + j % 3 * 3, (x - 54, y), (x - 7, y - 36, x + 9, y + 19, x + 71, y - 3), a=0.62)
                d.oval('020D25', 29, 18, 130, 136, k=3, a=0.5)
            with d.group(116, 477, s=0.59, r=-0.86):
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
            f = ease(u, 2.28, 4.19)
            d.line('89DCE6', 6, (116, 477), (116 + 181 * f, 477 + 169 * f))
            g = ease(u, 7.45, 10.62)
            d.line('F8D17A', 6, (116, 477), (116 + 799 * g, 477 + 262 * g))
            for j in range(4):
                t = (u * 0.56 + j * 0.25) % 1
                d.oval('FFE098', 116 + 799 * t, 477 + 262 * t, 13, a=(1 - t * 0.79) * g)
            d.oval('C8B8A5/635969', 948, 776, 58)
            d.oval('716880', 914, 761, 13)
            d.oval('AAA695', 942, 739, 11)
        else:
            with d.group(517, 634, s=0.37):
                d.oval('5ACDE0', 0, 0, 216, k=3, a=0.72)
                d.oval('5DBDD8/266BAA/112954', 0, 0, 155)
                d.shape('ABD398/478863', (-132, -59), (-92, -109), (-58, -116), (-28, -109), (0, -82), (-11, -31), (-43, -26), (-61, 11), (-87, -8), (-104, -48))
                d.shape('C9D27F/358779', (-65, 6), (-32, 2), (18, 29), (10, 59), (-9, 81), (-42, 127), (-49, 91), (-73, 49))
                d.shape('A6D07D/63936D', (59, -103), (91, -96), (131, -54), (143, -4), (112, 5), (74, -12), (94, -32), (51, -54))
                d.oval('DDFBFF', -24, -136, 45, 8)
                for j in range(8):
                    y = j * 30 - 103
                    x = 41 * sin(j * 5)
                    d.line('E2F6F5', 6 + j % 3 * 3, (x - 54, y), (x - 7, y - 36, x + 9, y + 19, x + 71, y - 3), a=0.62)
                d.oval('020D25', 29, 18, 130, 136, k=3, a=0.5)
            for j in range(4):
                a = j * pi / 2 + 0.47
                with d.group(517 + 131 * cos(a), 634 + 118 * sin(a), r=a + pi * 0.5, s=0.25):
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
            d.line('FFDF91', 4, (360, 555), (540, 1068), (693, 555), a=0.42)
            d.oval('B9B6A6/545469', 538, 1195, 789, 147)
