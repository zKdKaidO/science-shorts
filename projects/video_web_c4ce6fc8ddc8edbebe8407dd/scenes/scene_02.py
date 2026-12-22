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
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        with d.group(540, 1032, s=1.27 - 0.88 * ease(u, 1.71, 5.57)):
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
            d.line('BDD9E5', 3, *[(331 * cos(j * pi / 55), 256 * sin(j * pi / 55)) for j in range(111)], a=0.43)
            for j in range(4):
                a = j * pi / 2 + 0.32 * u
                with d.group(331 * cos(a), 256 * sin(a), r=a + pi / 2, s=0.44):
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
        if u > 5.71:
            d.shape('C3C6C0/484852', (0, 1342), (427, 1321, 752, 1369, 1080, 1431), (1080, 1920), (0, 1920))
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate02.png', u, 4.83, 8.39, credit='Nguồn · NASA · Apollo 8, W. Anders', fade=0.)
