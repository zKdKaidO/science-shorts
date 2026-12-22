from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
        d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
        d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
        px = 32
        py = 27
        active = ease(u, 4.08, 5.82) - ease(u, 12.81, 14.23) + ease(u, 14.64, 15.46)
        dep = 147 * (ease(u, 2.54, 4.64) - ease(u, 12.77, 14.02) + ease(u, 14.22, 15.23))
        with d.group(539, 998, s=1.32, sy=0.71):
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
        with d.group(579, 983 + 0.71 * (py + dep) - 189 * (1 - ease(u, 0.9, 2.55)), r=1.02, s=1.18):
            d.shape('F5A477/FFD7A0/C67C66', (-66, -1330), (-68, -196), (-86, 62, 98, 51, 73, -132), (116, -1330), k=1)
            d.line('A66255', 5, (-43, -168), (-9, -143, 32, -161, 53, -137))
            d.line('AF6F5B', 3, (-53, -182), (9, -163, 39, -189, 54, -167))
            d.oval('FFDDC4/FFB790', 1, -71, 48, 57)
            d.line('FFF2D0', 7, (-37, -60), (-18, -27, 31, -28, 39, -67))
        for j in range(4):
            x = 223 + 213 * j
            y = 1238
            d.oval('FFD353', x, y, 99, k=3, a=active * 0.83)
            d.line('5CBACD', 4, (x, y + 37), (x, y + 83), (x - 21, 1366), a=ease(u, 6.43, 7.55))
            for m in range(5):
                h = 59 * active * (1 + sin(j * 2.38 + m)) + 0.2
                d.rect('FFE088/E58941', x - 60 + 24 * m, 1502 - h, 18, h, a=ease(u, 7.16, 8.23))
