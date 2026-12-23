from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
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
        tug = ease(t, 0.26, 0.465)
        slide = ease(t, 0.46, 0.64)
        with d.group(511 - 1290 * slide, 673, s=1.04):
            d.oval('061526', 0, 334, 435, 119, k=3)
            d.shape('4e9a9c/168491/0e5167', (-246, -47), (-350, 84, -376, 244, -263, 317), (-156, 397, 201, 384, 264, 316), (366, 237, 366, 83, 239, -47))
            size = 285 - 205 * tug
            for b in range(-4, 5):
                d.line('95e0d5', 12, (size * b * 0.22, 0), (b * 82, 125, b * 59, 292), a=0.24)
            d.oval('91d4bb', 0, -59, size + 49, 160 - 88 * tug)
            d.oval('093742', 0, -67, size, 133 - 100 * tug)
            d.line('ffb546', 15, *[((size + 35) * cos(tau * b / 52), (144 - 87 * tug) * sin(tau * b / 52) - 5) for b in range(53)])
            for b in range(16):
                a = tau * b / 16
                d.oval('fff1b5', (size + 33) * cos(a), (144 - 87 * tug) * sin(a) - 8, 9)
            for z in (-1, 1):
                d.line('ffd06a', 14, (z * 36, 135 - 88 * tug), (z * (110 + 270 * tug), 148 + 64 * tug, z * (164 + 300 * tug), 213 + 112 * tug))
                d.oval('ff7159', z * (164 + 300 * tug), 213 + 112 * tug, 17, 25)
        with d.group(1790 - 1280 * slide, 716, s=0.99):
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
            split = 0
            wall = 0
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
            size = 469 - 114 * ease(t, 0.65, 0.93)
            d.line('ffad4a', 13, *[(size * cos(tau * b / 56), 49 + size * sin(tau * b / 56)) for b in range(57)])
            for b in range(15):
                a = tau * b / 15 + 0.05
                d.oval('ffedbd', size * cos(a), 49 + size * sin(a), 8)
            d.line('ffb04f', 14, (0, -296), (-140, -400, -215, -399))
            d.line('ffb04f', 14, (0, -296), (149, -401, 216, -399))
            d.oval('ff8054', 0, 101, 235, 176, k=3, a=ease(t, 0.78, 0.96) * 0.69)
