from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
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
        tension = ease(t, 0.49, 0.82)
        growth = ease(t, 0.16, 0.54) + 0.4 * ease(t, 0.76, 0.955)
        zoom = ease(t, 0.145, 0.37) - ease(t, 0.77, 0.98)
        with d.group(505, 1158 + 195 * zoom, s=1.09 + 0.63 * zoom):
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
            split = tension
            wall = 0.23 * tension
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
                with d.group(s=side, sy=1):
                    for b in range(5):
                        a = 34 + 33 * b
                        for j in range(2):
                            x = 15 + 106 * ease(t, 0.56 + b * 0.023, 0.78 + b * 0.02) + b * 5
                            y = -229 + a * 0.64 + j * 12 + 50 * tension
                            d.line('c1f7c5', 3, (x, y), (x + 36, y - 19, x + 56, y + 4), a=0.56)
                    for b in range(3):
                        d.line('ffd776' if b != 1 else 'ff8e55', 4, *[(z * 188 * growth, -282 + 150 * tension + z * z * growth * growth * (108 - 60 * tension) + 3 * sin(z * 31 + b) + 2 * b) for z in [j / 34 for j in range(35)]], a=ease(t, 0.088, 0.17))
                    d.oval('fff6c4', 188 * growth, -275 + 150 * tension + growth * growth * (108 - 60 * tension), 10, a=ease(t, 0.11, 0.22))
