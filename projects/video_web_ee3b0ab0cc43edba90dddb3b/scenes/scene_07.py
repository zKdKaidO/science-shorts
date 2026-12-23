from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('051124/0c3546/051625', 0, 0, 1080, 1920)
        d.oval('147c81', 475, 1040, 820, 840, k=3, a=0.57)
        for b in range(15):
            x = (b * 487 + 22 * sin(u * 0.34 + b)) % 1200 - 60
            y = (b * 317 - u * (6 + b % 3 * 4)) % 2050 - 65
            d.oval('6ecaca', x, y, 4 + b % 5 * 4, k=3, a=0.27)
        for b in range(3):
            d.line('226071', 2, (-60, 1530 + 80 * b), (430, 1320 + b * 70, 900, 1890 - b * 35, 1190, 1620 + b * 62), a=0.31)
        close = ease(t, 0.065, 0.17)
        press = ease(t, 0.25, 0.456)
        cut = ease(t, 0.57, 0.68)
        rise = ease(t, 0.71, 0.94)
        with d.group(0, -1980 * cut):
            for side in (-1, 1):
                with d.group(512 + side * (74 * (1 - close) + 0.5), 745, r=-side * 0.53 * (1 - press), s=side * 1.18, sy=1.18):
                    outline = [(0, 0), (5, -23, 38, -24, 44, 6), (56, 148), (60, 191, 100, 289, 95, 358), (105, 440, 70, 485, 79, 568), (121, 767), (-13, 767), (0, 526), (4, 476, -2, 365, 0, 277)]
                    d.shape('ffdaa1/f5ac79/c66750', *outline, k=1)
                    d.line('ffc491', 4, *outline)
                    d.shape('d77558/f1a36e/ffd199', (48, 426), (71, 379, 43, 296, 38, 241), (38, 178, 68, 159, 77, 207), (85, 268, 124, 316, 111, 359), (105, 416, 78, 441, 48, 426))
                    d.line('c16349', 4, (42, 267), (36, 329, 97, 384, 54, 438))
                    d.line('c86546', 4, (16, 97), (26, 101, 43, 92))
                    d.line('bf624d', 4, (15, 170), (35, 171, 50, 165))
                    d.line('cf7251', 4, (3, 492), (30, 496, 70, 484))
                    d.oval('fff0c4', 34, 24, 8, 24, a=0.77)
                    d.shape('336c95/123d5b', (-4, 560), (97, 536), (147, 881), (-18, 881))
            d.line('fff4b4', 7, (512, 746), (512, 746 + 582 * press), a=press)
            d.oval('ffe8a2', 512, 746 + 581 * press, 43, k=3, a=press)
        with d.group(512, 2110 - 1380 * cut):
            for side in (-1, 1):
                with d.group(s=side, sy=1):
                    edge = [(12, 0), (12, 90 + 335 * rise), (15, 302 + 258 * rise, 188, 570, 520, 652)]
                    d.shape('93f1dc/348e99/0f566f', *edge, (710, 830), (692, 81), (135, -20, 85, 0, 12, 0))
                    d.line('90fddd', 8, *edge)
                    d.line('d081ff', 9, (10, 2), (10, 90 + 335 * rise))
                    for b in range(9):
                        y = 41 + b * 45
                        d.oval('f6bdff', 11, y, 11, 12, a=ease(90 + 335 * rise, y, y + 18))
                        d.line('ffe2ff', 5, (0, y), (14, y), a=ease(90 + 335 * rise, y, y + 18))
            d.oval('fff2ee', 0, 90 + 335 * rise, 42, k=3)
