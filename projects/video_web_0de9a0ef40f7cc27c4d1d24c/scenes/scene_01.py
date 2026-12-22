from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
        d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
        d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
        px = py = active = dep = 0
        g = ease(u, 2.79, 4.18)
        with d.group(540 - 250 * g, 1074, s=1.16 - 0.53 * g):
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
        with d.group(1581 - 787 * g, 1086, s=0.706):
            hx = 22
            hy = -157 * ease(u, 4.71, 6.91)
            ir = ease(u, 4.13, 5.11)
            cut = False
            ends = [(328 * cos(i * tau / 18), 328 * sin(i * tau / 18)) for i in range(18)]
            for j in range(18):
                (x, y) = ends[j]
                if cut and (j == 3 or j == 12):
                    d.line('DFAC87', 6, (hx, hy), (0.64 * hx + 0.36 * x, 0.64 * hy + 0.36 * y))
                    d.line('DFAC87', 6, (0.39 * hx + 0.61 * x, 0.39 * hy + 0.61 * y), (x, y))
                else:
                    d.line('8FB9D7', 6, (hx, hy), (x, y))
                d.oval('D4F9FF', x, y, 9)
            for i in range(1, 11):
                g = i * 0.097
                pts = [(hx + (x - hx) * (g + ir * 0.032 * sin(j * 17 + i * 5)), hy + (y - hy) * (g + ir * 0.036 * sin(j * 17 + i * 5))) for (j, (x, y)) in enumerate(ends)]
                d.line('C8F8F3', 4, *pts, pts[0])
            d.oval('FFCB68', hx, hy, 19)
            d.oval('FFCB68', hx, hy, 73, k=3, a=0.81)
            d.line('FFDE83', 4, (22, 0), (22, hy), a=ir)
            d.oval('FCDE9B', 22, 0, 6, a=ir)
