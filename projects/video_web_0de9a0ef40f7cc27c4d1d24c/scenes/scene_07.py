from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
        d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
        d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
        cut = u > 14.73
        for i in range(2):
            g = ease(u, 8.03, 10.38)
            with d.group(311 + i * 456, 614 - 58 * g, s=0.58):
                hx = 71 * i
                hy = -94 - 63 * i - 27 * g
                ir = 1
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
                if u > 9.23:
                    d.oval('FF9A56', 148 - 215 * i, 88, 38)
                    if cut:
                        for h in (3, 12):
                            (x, y) = ends[h]
                            d.oval('FD905F', hx + (x - hx) * 0.46, hy + (y - hy) * 0.46, 73, k=3)
            if u > 9.28:
                flag = 0
                offset = 1.64
                f = ease(u, 9.53 + i, 11.08 + i)
                with d.group(309 + 459 * i, 978, s=0.71):
                    for j in range(6):
                        y = 148 * abs(sin(j * 1.93 + 1.02 * i)) + 36
                        d.rect('FFCE7C' if i == 0 else '86F1ED', -259 + 93 * j, -y * f, 63, 1 + y * f)
    if 3.35 <= u < 9.48:
        blit(img, text('> 92%', BV_XBOLD, 128, (255, 225, 135)), 540, 992)
