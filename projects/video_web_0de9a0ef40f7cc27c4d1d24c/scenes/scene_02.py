from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
        d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
        d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
        g = ease(u, 7.81, 9.67)
        px = py = 0
        active = ease(u, 4.48, 5.12) * (1 - g)
        dep = 0
        with d.group(538 - 250 * g, 715, s=1.12 - 0.51 * g):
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
            for j in range(3):
                with d.group(-602 + 261 * ease(u, 1.46, 2.98) - 472 * g, -135 + 114 * j, r=1.5, s=0.69):
                    d.shape('F5A477/FFD7A0/C67C66', (-66, -744), (-68, -196), (-86, 62, 98, 51, 73, -132), (116, -744), k=1)
                    d.line('A66255', 5, (-43, -168), (-9, -143, 32, -161, 53, -137))
                    d.line('AF6F5B', 3, (-53, -182), (9, -163, 39, -189, 54, -167))
                    d.oval('FFDDC4/FFB790', 1, -71, 48, 57)
                    d.line('FFF2D0', 7, (-37, -60), (-18, -27, 31, -28, 39, -67))
            if g < 1:
                d.rect('141627/0C142A', -296, -297, 593, 594, a=1 - g)
                d.oval('FFCA76', 0, 0, 170, k=3, a=active)
        with d.group(1514 - 720 * g, 714, s=0.672):
            hx = 24
            hy = -146
            ir = 1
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
    if u < 7.89:
        blit(img, text('?', BV_XBOLD, 170, (255, 219, 135)), 540, 715)
