from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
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
        up = ease(t, 0.17, 0.36)
        down = ease(t, 0.505, 0.638)
        end = ease(t, 0.72, 0.91)
        with d.group(511 - 970 * up, 1025, s=0.98):
            d.oval('83d5cf', 0, 0, 360, 360, a=0.48)
            d.oval('187584/144557/143442', 0, 0, 354, 354, k=2)
            d.oval('ffd667/f29933/c5541e', 0, 0, 317, k=2)
            for s in (-1, 1):
                with d.group(s=s, sy=1):
                    outline = [(7, -228), (222, -309, 350, -32, 209, 163), (157, 230, 48, 246, 7, 229), (0, 138, 0, -126, 7, -228)]
                    d.shape('cffff2/68cabb/167f8c', *outline)
                    d.line('ddfff0', 7, *outline)
                    d.line('ffffff', 12, (46, -200), (118, -210, 182, -143, 194, -108), a=0.67)
                    d.oval('c2fff3', 104, -30, 80, 122, a=0.47, k=3)
                    for b in range(6):
                        d.oval('e4fff1', 62 + 124 * (0.5 + 0.5 * cos(3 * b)), b * 42 - 110, 4 + b % 4, a=0.44)
            d.line('f7ffe3', 7, (-310, -118), (-276, -239, -174, -304, -100, -319), a=0.72)
        with d.group(1645 - 1124 * up, 1110 + 107 * end, s=0.99 + 0.43 * end):
            d.oval('06152b', 0, 423, 405, 67, k=3, a=0.72)
            d.oval('64edd5', 0, 60, 401, 398, a=0.18)
            d.oval('0c4557', 0, 60, 394, 391)
            d.oval('a1f9d9', 0, 60, 385, 381, a=0.18)
            d.oval('ffcb63/f79532/ba4f23', 0, 117, 321, 286, k=2)
            d.oval('ffd35e/ffbf4e/e97626', -6, 110, 315, 277, k=2)
            d.oval('ffeca1', -90, 63, 219, 194, k=3, a=0.88)
            for b in range(14):
                a = b * 2.4
                x = cos(a) * (88 + b * 13)
                y = 113 + sin(a) * (70 + b * 11)
                z = 9 + b * 7 % 18
                d.oval('b84d25', x, y, z, a=0.25)
                d.oval('fff197', x - 2, y - 3, z * 0.78, a=0.38)
                d.oval('fff6cb', x - z * 0.23, y - z * 0.34, z * 0.29, z * 0.16, a=0.89)
            d.line('fff2ab', 8, (-286, 90), (-277, 245, -149, 358, -33, 362), a=0.46)
            d.line('c6fff3', 9, (-356, -68), (-314, -206, -242, -253, -144, -287), a=0.68)
            d.line('ebfff7', 4, (344, 226), (311, 303, 230, 372, 147, 413), a=0.55)
            split = 1
            wall = 0.2 + 0.8 * ease(t, 0.767, 0.89)
            dip = 150 * split
            for s in (-1, 1):
                with d.group(s=1 if s == 1 else -1, sy=1):
                    rim = [(0, -280 + dip), (43, -284 - dip * 0.45, 202, -300 + dip * 0.14, 284, -27)]
                    d.shape('b9fff3/57c8c5/228795', *rim, (206, -80, 88, -84, 0, -77), a=0.95)
                    d.line('b4ffea', 9, *rim)
                    d.line('ffffff', 10, (45 + split * 24, -259 + dip * 0.39), (112, -257 + dip * 0.08, 160, -211, 180, -183), a=0.64)
                    d.oval('ddfff9', 116, -156, 63, 44, a=0.4, k=3)
                    d.line('ffe49a', 5, (0, -77), (116, -89, 228, -64, 284, -27))
            if dip > 1:
                d.line('98f4d7', 12, (0, -274 + dip), (0, -282 + dip + wall * max(0, 203 - dip)))
                d.line('402c61', 5, (0, -274 + dip), (0, -282 + dip + wall * max(0, 203 - dip)))
            for side in (-1, 1):
                d.oval('ecffb3', side * 125, -156, 135, 96, k=3, a=ease(t, 0.393 + side * 0.038, 0.46 + side * 0.038) * (1 - down))
            d.oval('ffef9d', 0, 110, 297, 281, k=3, a=down * (1 - end))
        with d.group(521 + 753 * (1 - ease(t, 0.66, 0.775)) + 189 * ease(t, 0.885, 0.978), 973 + 132 * end - 152 * ease(t, 0.885, 0.978), r=0.82 + 0.17 * ease(t, 0.88, 0.96)):
            d.oval('02151f', 0, 8, 38, 12, k=3, a=0.7)
            d.shape('ffe3ac/d39e69', (-22, -74), (23, -74), (0, 0))
            d.shape('212132', (-7, -23), (7, -23), (0, 0))
            d.rect('8a2842/fa7560/ab2544', -22, -415, 45, 345, k=1)
            d.rect('ffd6b0', -13, -409, 5, 336, a=0.82)
            d.rect('668497/fff5dc/8d94a4', -24, -436, 49, 38, k=1)
            d.rect('f58a98', -22, -462, 45, 28)
            d.oval('ffacaf', 0, -462, 22, 8)
