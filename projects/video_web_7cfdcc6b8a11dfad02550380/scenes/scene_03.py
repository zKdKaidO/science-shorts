from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        dry = ease(u, 7.48, 9.41)
        left = ease(u, 3.01, 4.46) * (1 - dry)
        right = ease(u, 5.39, 6.98) * (1 - dry)
        tilt = ease(u, 15.39, 17.34) * sin(u * 3.1)
        lit = ease(u, 9.85, 11.73)
        sweep = 186 * sin(1.84 * u)
        for side in (-1, 1):
            with d.group(540 + side * 254, 1066 + 51 * side * tilt, r=tilt * side * 0.24, s=0.97):
                d.oval('030911', 15, 60, 267, 175, k=3, a=0.91)
                d.oval('E8FAFF/6A97A4/295069', 0, 13, 238, 149)
                d.oval('F7FEFF/BDD2D8/78A8B6', 0, -4, 238, 146)
                d.oval('83A3B1/DDECEE/F4FAFF', 0, -4, 217, 127)
                d.oval('E6F3F5/FFFFFF', 0, 2, 193, 111)
                amount = left if side == -1 else right
                d.oval('ACE6FC/53ACDC/7BC4DE', 0, 0, 1 + amount * 181, 1 + amount * 96, a=0.83 * min(1, amount * 6))
                d.oval('EFFFFF', -42 * amount, -42 * amount, 75 * amount + 1, 7 * amount + 1, a=0.79 * min(1, amount * 7))
                if side > 0 and dry > 0.025:
                    for i in range(26):
                        a = i * 2.399
                        x = 150 * sqrt((i + 1) / 26) * cos(a)
                        y = 83 * sqrt((i + 1) / 26) * sin(a)
                        with d.group(x, y, r=a, s=(0.26 + 0.18 * cos(i) ** 2) * dry):
                            d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                            d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                            d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                            d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                            d.line('F0FDFE', 3, (-14, 3), (-14, 37))
                        w = lit * max(0, 1 - abs(x - sweep) / 43)
                        d.oval('FFC25D', x, y, 51, k=3, a=w)
                        d.line('FFFEEC', 5, (x - 21, y), (x + 21, y), a=w)
                        d.line('FFFFFF', 5, (x, y - 38), (x, y + 38), a=w)
        for j in range(2):
            x = 286 + 508 * j
            t = u - 2.67 - 2.41 * j
            if -0.33 < t < 2.21:
                y = 736
                side = j * 2 - 1
                x += side * 373 * (1 - ease(t, -0.29, 0.12) + ease(t, 1.67, 2.19))
                d.line('73AABD', 74, (x + side * 452, 623), (x + 80 * side, 626), (x, 626, x, 721))
                d.line('B5E9FF', 38, (x + side * 452, 620), (x + 80 * side, 621), (x - 10 * side, 621, x - 10 * side, 714))
                d.shape('92D4EB/BCF2FF', (x - 46, y - 28), (x + 46, y - 28), (x + 11, y + 39), (x - 11, y + 39))
                for i in range(3):
                    f = (t - i * 0.49 - 0.13) * 1.99
                    if 0 < f < 1:
                        with d.group(286 + 508 * j, 774 + 279 * f * f, s=0.56):
                            d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                            d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                            d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                            d.oval('F4FFFE', -7, -36, 5, 4)
                            d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
        d.shape('FFEBA0', (0, 723), (0, 844), (1069, 1351), (1060, 950), a=0.12 * lit)
    if 2.67 < u < 15.65:
        blit(img, text('Nước cất', BV_XBOLD, 46, (178, 233, 253)), 282, 1329)
    if 5.28 < u < 15.65:
        blit(img, text('Nước muối', BV_XBOLD, 46, (253, 218, 149)), 792, 1329)
