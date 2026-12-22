from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        b = ease(u, 11.53, 13.91)
        turn = 0.72 * ease(u, 15.18, 19.14)
        for side in (-1, 1):
            if side < 0 or b > 0.005:
                x = 540 + side * 167 * b * cos(turn)
                radius = 298 * (ease(u, 1.32, 5.12) if side < 0 else b) + 1
                color = '4CDBDC' if side < 0 else 'FEB761'
                d.oval(color, x, 691, radius, a=0.12)
                for j in range(5):
                    a = j * pi / 5 + u * 0.14
                    d.line(color, 3, *[(x + radius * cos(i * pi / 42) * cos(a), 691 + radius * sin(i * pi / 42)) for i in range(85)], a=0.39)
                d.line(color, 6, *[(x + radius * cos(i * pi / 54), 691 + radius * sin(i * pi / 54)) for i in range(109)])
                with d.group(x, 691, s=0.42, r=-0.31):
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
                if side < 0 and u < 12:
                    a = -1.57 + 0.44 * u
                    ex = x + radius * cos(a)
                    ey = 691 + radius * sin(a)
                    d.line('EFFDF5', 5, (x, 691), (ex, ey))
                    d.oval('FFEF98', ex, ey, 16)
        if u > 14.32:
            d.line('FBFCDB', 12, *[(540 + 248 * sin(turn) * cos(j * tau / 72), 691 + 248 * sin(j * tau / 72)) for j in range(73)], a=ease(u, 14.32, 15.45))
            d.oval('F5F7DE', 540 + 248 * sin(turn) * cos(u * 2), 691 + 248 * sin(u * 2), 19)
