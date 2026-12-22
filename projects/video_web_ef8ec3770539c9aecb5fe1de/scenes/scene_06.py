from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    move = ease(u, 4.62, 5.7)
    glow = ease(u, 13.37, 14.6)
    with vector_layer(img) as d:
        d.rect('030B18/11192A/090E19', 0, 0, 1080, 1920)
        d.oval('274568', 81, 700, 788, 979, k=3, a=0.58)
        for n in range(88):
            x = (n * 391 + 71) % 1085
            y = (n * 83 + 291) % 1841
            d.oval('C5DBF2', x, y, 1 + n % 3, a=0.31 + 0.22 * sin(x + 0.3 * u))
        if move < 1:
            with d.group(519 - 1140 * move, 1031, s=1.02 + 0.045 * sin(1.9 * u)):
                for n in range(27):
                    a = tau * n / 27
                    dist = 215 + 11 * sin(n * 28)
                    d.oval('156EE7', cos(a) * dist, sin(a) * dist, 159 + 28 * sin(n * 13), 136 + 24 * sin(n * 12), k=3, a=0.67)
                d.oval('007AFE/1467D6', 0, 0, 292, 278, k=3, a=0.96)
                d.oval('3EDAFF', -28, 18, 264, 257, k=3, a=0.75)
                for n in range(23):
                    a = tau * n / 23
                    d.oval('90DFFF', cos(a) * (131 + 74 * sin(22 * n)), sin(a) * (131 + 74 * sin(22 * n)), 32 + 21 * sin(n), k=3, a=0.23)
                d.oval('F7F1D1', 0, 0, 12.8)
                d.oval('0F2443/849DBE', 0, 0, 10)
                if u < 2.63:
                    for n in range(9):
                        ang = tau * n / 9
                        rad = 45 + 310 * (u / 2.63)
                        d.line('FFD37E', 9, (rad * cos(ang), rad * sin(ang)), ((rad + 61) * cos(ang), (rad + 61) * sin(ang)), a=1 - ease(u, 1.46, 2.63))
        if move > 0:
            d.oval('7698B2', 517, 1270, 836, 218, k=3, a=0.64 * move)
            for side in [-1, 1]:
                shift = 0
                if side < 0:
                    shift = 36 * sin(18 * u) * ease(u, 8.03, 8.46) * (1 - ease(u, 9.96, 10.6))
                with d.group(519 + side * 218 + 1100 * (1 - move), 1250 + shift):
                    d.rect('384B61/152536/172638', -178, -520, 356, 520)
                    d.oval('1C3044/7EA0BD', 0, -520, 178, 25)
                    for row in range(10):
                        for col in range(7):
                            spacing = 42.1
                            x = -158 + 48.6 * col + 24.3 * (row % 2)
                            start = 6.89 + 0.22 * row + 0.07 * (col % 3)
                            if side > 0:
                                start = 10.49 + 0.24 * row + 0.08 * (col % 3)
                            if side < 0 or (col + 2 * (row % 2)) % 3 != 1:
                                y = -26 - spacing * row
                                t = ease(u, start, start + 0.62)
                                if t > 0:
                                    y = y - (1 - t) * (689 + y)
                                    d.oval('D7C7A6/968875/453B3A', x, y, 24.3, a=min(1, t * 4))
                                    d.oval('F6E8CC', x - 7, y - 9, 10, 5, a=0.4)
                    if glow > 0:
                        d.rect('050D1D', -174, -259, 348, 252, a=0.75 * glow)
                        d.line('FFDE81', 5, (-178, -447), (178, -447), (178, -259), (-178, -259), (-178, -447), a=glow)
                    d.rect('BCD6DE/283758/B4E3F6', -176, -518, 352, 515, k=1, a=0.14)
                    d.line('B1D5EA', 8, (-177, -518), (-177, 0), (177, 0), (177, -518))
                    d.oval('B6DEFC', 0, -518, 179, 11, a=0.48)
                    d.line('F0FCFF', 4, (-162, -495), (-162, -22), a=0.71)
    if u > 9.54:
        blit(img, text('Dằn chặt', BV_XBOLD, 51, (250, 224, 166)), 301, 1340)
    if u > 12.49:
        blit(img, text('Để tơi', BV_XBOLD, 51, (205, 233, 251)), 737, 1340)
