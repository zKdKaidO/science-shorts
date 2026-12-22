from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
        d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
        d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
        f = ease(u, 6.32, 7.3)
        px = -61 + 108 * ease(u, 5, 6.27)
        py = 0
        active = 1 - 0.92 * (ease(u, 4.56, 5.29) - ease(u, 6.09, 6.8))
        dep = 72 * active
        with d.group(536, 577, s=0.915):
            for i in range(13):
                x = -322 + i * 53.67
                for side in (0, 1):
                    nodes = [(x, -322 + m * 26.835) if side else (-322 + m * 26.835, x) for m in range(25)]
                    pts = [(xx, yy + dep * max(0, 1 - ((xx - px) ** 2 + (yy - py) ** 2) / 108900) ** 2) for (xx, yy) in nodes]
                    d.line('0B1A2C', 10, *[(a, b + 7) for (a, b) in pts])
                    d.line('9CDDE6', 6, *pts)
            for i in range(4):
                with d.group(0, 0, r=i * pi * 0.5):
                    d.rect('788DA6/283954', -341, -346, 682, 30)
                    for j in range(4):
                        x = -242 + j * 161
                        d.rect('56869D', x - 22, -366, 44, 64)
                        d.oval('FFC76A' if active > 0.2 else 'ADDADF', x, -334, 17)
                        d.oval('FFCC6A', x, -334, 78, k=3, a=active * (0.7 + 0.25 * sin(i + j)))
            d.oval('72F3FF', -61, 70, 31, a=f)
            d.oval('FFE071', px, dep, 33)
            with d.group(px, dep - 146 * (1 - active) - 352 * ease(u, 7.38, 8.98), r=0.54, s=0.87):
                d.shape('F5A477/FFD7A0/C67C66', (-66, -744), (-68, -196), (-86, 62, 98, 51, 73, -132), (116, -744), k=1)
                d.line('A66255', 5, (-43, -168), (-9, -143, 32, -161, 53, -137))
                d.line('AF6F5B', 3, (-53, -182), (9, -163, 39, -189, 54, -167))
                d.oval('FFDDC4/FFB790', 1, -71, 48, 57)
                d.line('FFF2D0', 7, (-37, -60), (-18, -27, 31, -28, 39, -67))
        flag = 0
        offset = 0.12 + 0.073 * sin(u)
        with d.group(540, 1104, s=1.22):
            for j in range(6):
                x = -258 + 102 * j
                h = 31 + 76 * abs(sin(2.13 * j + 0.33 * flag))
                v = 24 + 71 * abs(sin(2.13 * j + offset))
                d.rect('243857', x - 33, -115, 71, 115)
                d.rect('83FCF7/4F99DB', x - 31, -h, 29, h)
                d.rect('FFDA74/E78B47', x + 2, -v * f, 29, v * f + 0.03, a=f)
        d.oval('FFDE95', 540, 1034, 474, 177, k=3, a=0.2 * ease(u, 12.36, 16.6))
