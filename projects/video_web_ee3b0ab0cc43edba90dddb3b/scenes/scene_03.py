from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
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
        trans = ease(t, 0.5, 0.7)
        grow = ease(t, 0.8, 0.975)
        with d.group(512, 1060 + 204 * trans, s=0.94 + 0.43 * trans):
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
            split = grow
            wall = 0.62 * grow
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
            d.oval('ffda5d', 0, 110, 333, 290, a=0.42 * (1 - trans), k=3)
            for b in range(9):
                a = 2.399 * b
                m = 140 - 82 * cycle(u, 3.7, b * 0.12)
                x = m * cos(a)
                y = 101 + 0.7 * m * sin(a)
                d.oval('fff6b8', x, y, 5 + 3 * sin(b), a=0.75 * (1 - trans))
            d.oval('91ffff', 0, -168, 285, 128, k=3, a=0.58 * trans * (1 - grow))
        if 0.335 < t < 0.585:
            d.line('ffedb8', 4, (355, 1160), (211, 1304), (211, 1462), a=1 - trans)
            d.oval('fffae4', 355, 1160, 8, a=1 - trans)
        if 0.67 < t < 0.9:
            d.line('bffff5', 4, (638, 986), (771, 849), (771, 796), a=trans)
            d.oval('cffff7', 638, 986, 8, a=trans)
    if 0.335 < t < 0.585:
        blit(img, text('Noãn hoàng', BV_XBOLD, 49, (255, 235, 172)), 254, 1504)
    if 0.67 < t < 0.9:
        blit(img, text('Chóp phôi', BV_XBOLD, 49, (174, 255, 238)), 771, 752)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_03', u, 0.0, 5.333333333333333, credit='Nguồn · Tong, Li et al. (2026)', fade=0.)
