from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = ease(u, 8.9, 10.5)
    tilt = -0.175 * (1 - ease(u, 3.9, 7.4)) + 0.024 * sin((u - 7.4) * 6) * ease(u, 7.35, 7.7) * (1 - ease(u, 7.7, 8.9))
    y = 585
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        if t < 1:
            with d.group(0, -750 * t):
                d.oval('020a15', 537, 711, 367, 18, k=3, a=0.7)
                d.shape('D4A665/76522A', (503, 682), (538, 450), (542, 450), (577, 682))
                d.rect('B68141/F6D88F/B17D49', 416, 676, 248, 22, k=1)
                d.line('FFE6AD', 4, (418, 678), (660, 678))
                with d.group(540, y, r=tilt):
                    d.rect('8B612D/FFDC8B/96612A', -318, -9, 636, 18, k=1)
                for side in [-1, 1]:
                    x = 540 + side * 284 * cos(tilt)
                    b = y + side * 284 * sin(tilt)
                    d.oval('F6D798', x, b, 9)
                    for m in [-1, 1]:
                        d.line('DAC499', 3, (x, b), (x + m * 116, b - 32))
                    d.shape('FFDB93/A97135', (x - 146, b - 34), (x + 146, b - 34), (x + 130, b - 22), (x - 130, b - 22))
                    if side < 0:
                        for n in range(10):
                            v = b - 56 - 24 * n
                            d.rect('AFC7D6/FFFEF5/D6E8E8', x - 90, v, 180, 22, k=1)
                            d.line('FFFFFF', 2, (x - 90, v), (x + 90, v), a=0.96)
                    else:
                        for n in range(9):
                            a = ease(u, 1.4 + n * 0.51, 2.25 + n * 0.51)
                            v = b - 56 - 24 * n - 155 * (1 - a)
                            d.rect('1886C8/60DCFA/0B80B4', x - 90, v, 180, 22, k=1, a=a)
                            d.line('BBFAFF', 3, (x - 89, v), (x + 90, v), a=a)
                d.oval('634B32', 540, y, 31)
                d.oval('FFDA94', 540, y, 25)
                d.oval('563821', 540, y, 12)
                if u > 6.2:
                    r = ease(u, 6.2, 7.45)
                    for s in [-1, 1]:
                        d.line('91F2D6', 9, (540 - r * 39, 478 + s * 11), (540 + r * 39, 478 + s * 11))
        if t > 0:
            with d.group(0, 1230 * (1 - t)):
                d.rect('112A3C/164159', 120, 314, 810, 838)
                d.rect('168DB4/115C85/0B324B', 120, 580, 810, 572)
                for n in range(10):
                    b = 528 + 52 * n
                    d.rect('FAFAEE/DFEBEB/ADCFDE', 297, b, 370, 50, k=1)
                    if n > 0:
                        d.rect('27ADCF/0D789F', 297, b, 370, 50, a=0.38)
                d.rect('D8BB7B/FFE3A6', 687, 504, 94, 563, k=1)
                for m in range(51):
                    a = 1048 - 10.4 * m
                    d.line('46361E', 3 if m % 5 == 0 else 2, (687, a), (730 if m % 5 == 0 else 707, a))
                d.line('A2F6FF', 6, (120, 580), (930, 580))
                g = ease(u, 10, 11.3)
                d.rect('8E9499/474F5B', 270, 580 + 596 * g, 545, 594, a=1 - g)
                d.line('A8C8D4', 6, (120, 307), (120, 1152), (930, 1152), (930, 307))
                for m in range(2):
                    v = 528 if m == 0 else 580
                    d.line('FFE195', 5, (285, v), (208, v), a=ease(u, 12, 13))
                e = ease(u, 15.9, 17.7)
                d.line('FFDC80', 6, (843, 528), (843, 528 + 520 * e), a=e)
                for a in [528, 1048]:
                    d.line('FFDC80', 6, (817, a), (867, a), a=e)
    if u >= 12.9:
        blit(img, text('10 cm', BV_XBOLD, 44, (255, 226, 160)), 250, 461)
    if u > 17.35:
        blit(img, text('1 m', BV_XBOLD, 58, (255, 227, 154)), 838, 1106)
    if 6.35 < u < 8.86:
        blit(img, text('10 tầng khối nổi', BV_XBOLD, 36, (238, 244, 244)), 272, 688)
        blit(img, text('9 tầng nước', BV_XBOLD, 36, (135, 234, 255)), 815, 688)
