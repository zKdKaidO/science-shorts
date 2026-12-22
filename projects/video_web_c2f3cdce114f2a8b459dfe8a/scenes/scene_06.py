from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        if u < 11:
            sep = ease(u, 0.87, 3.92)
            charge = ease(u, 3.92, 6.63) - ease(u, 9.92, 10.49)
            for side in (-1, 1):
                for j in range(10):
                    x = 152 + 188 * (j % 5) + 30 * side * sin(tau * j * 0.46 + u)
                    y = 722 - side * (31 + 176 * sep + 118 * (j // 5)) + 70 * cos(j + side * u) * (1 - 0.82 * sep)
                    d.oval('A4E6FD/416ACE' if side < 0 else 'FFCC81/AA4C30', x, y, 45)
                    d.line('FFFFFF', 7, (x - 21, y), (x + 21, y))
                    if side > 0:
                        d.line('FFFFFF', 7, (x, y - 21), (x, y + 21))
            for j in range(7):
                x = 201 + j * 113
                d.line('8FDEEF', 3 + 5 * charge, (x, 615), (x, 812), a=0.75 * charge)
                d.shape('8FDEEF', (x - 14, 786), (x + 14, 786), (x, 816), a=charge)
            glow = max(0, 1 - abs(9.97 - u) * 3)
            with d.group(540, 704, r=1.57, s=2.27):
                d.oval('7DDFFF', 0, 0, 140, k=3, a=0.63 * glow)
                for (size, col) in ((17, '80D8FF'), (6, 'FFFFFF')):
                    d.line(col, size, (-63, 0), (-26, -9), (-34, 8), (0, -2), (26, -18), (12, 4), (56, -4), a=glow)
        else:
            for side in (-1, 1):
                with d.group(539 + side * 245, 727):
                    d.oval('BD5C3C/642C34' if side < 0 else '267898/153F68', 0, 0, 224, 293)
                    for j in range(148):
                        if j % 7 == 1 or side > 0:
                            a = j * 4.017 + sin(j + u * 0.43) * 0.26
                            b = 0.91 * sqrt((j + 0.5) / 148)
                            d.oval('D9F6FF', 213 * b * cos(a), 293 * b * sin(a), 6, a=0.52 + 0.26 * sin(j + u))
                    for j in (-1, 1):
                        x = 100 * j
                        d.oval('E79A53' if j < 0 else '599CDC', x, 0, 44)
                        d.line('FFFFFF', 8, (x - 18, 0), (x + 18, 0))
                        if j < 0:
                            d.line('FFFFFF', 8, (x, -18), (x, 18))
                    if side < 0:
                        glow = max(0, 1 - abs(u - 15.51) * 2.7) + max(0, 1 - abs(u - 17.96) * 3.4)
                        d.oval('7DDFFF', 0, 0, 140, k=3, a=0.63 * glow)
                        for (size, col) in ((17, '80D8FF'), (6, 'FFFFFF')):
                            d.line(col, size, (-63, 0), (-26, -9), (-34, 8), (0, -2), (26, -18), (12, 4), (56, -4), a=glow)
    if u >= 11:
        blit(img, text('Sao Hỏa', BV_XBOLD, 47, (255, 211, 150)), 294, 333)
        blit(img, text('Trái Đất', BV_XBOLD, 47, (166, 233, 255)), 784, 333)
