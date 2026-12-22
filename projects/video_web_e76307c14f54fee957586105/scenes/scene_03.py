from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    pan = ease(u, 10.07, 10.97)
    yy = 983 - 394 * pan
    with vector_layer(img) as d:
        d.rect('020A18/14233B/04091B', 0, 0, 1080, 1920)
        d.oval('22486A', 790, 706, 713, 1101, k=3, a=0.47)
        for n in range(71):
            d.oval('D0E3F4', n * 367 % 1091, n * 229 % 1914, 1 + n % 3, a=0.43 + 0.18 * cos(n + u * 0.75))
        d.oval('FFAA39', -82, yy, 657, 697, k=3)
        d.oval('FFEA79/FB8617', -106, yy, 271)
        for n in range(41):
            v = -1.5 + n * 0.075
            d.oval('FFF587', -107 + 271 * cos(v), yy + 271 * sin(v), 11 + 5 * sin(n + 0.73 * u), k=3, a=0.7)
        with d.group(365, yy, s=0.92 * ease(u, 2.13, 3.25) + 0.001):
            d.rect('9BA3B3/3E4D64', -92, -54, 83, 118)
            d.rect('DBC892/A07A39', -107, -42, 31, 89, k=1)
            for sign in [-1, 1]:
                with d.group(-56, sign * 112):
                    d.rect('B5CBE2', -57, -45, 114, 91)
                    for m in range(5):
                        for f in range(4):
                            d.rect('285897/0C1B48', -53 + 22 * m, -41 + 21 * f, 19, 19)
            d.oval('F7D991/907C40/233551', 7, 0, 39, 169, k=1)
            d.oval('25364A/050D18', 16, 0, 36, 165, k=1)
            d.line('AABBC3', 5, (31, 0), (74, 0))
            d.oval('F6D782', 74, 0, 12)
        with d.group(832 + 467 * (1 - ease(u, 5.41, 6.91)), yy, s=0.79):
            d.rect('E8DDBF/927343/63451D', -15, -88, 143, 176)
            d.shape('FFE6B2/906D3F', (-15, -88), (20, -120), (148, -120), (128, -88))
            d.shape('A9935E/463C30', (128, -88), (148, -120), (148, 62), (128, 88))
            for n in range(7):
                d.line('FFE79B', 2, (7 + 16 * n, -76), (7 + 16 * n, 73), a=0.45)
            for sign in [-1, 1]:
                with d.group(58, sign * 169):
                    d.rect('C5DBF6', -81, -63, 162, 126)
                    for n in range(6):
                        for m in range(4):
                            d.rect('427CA3/0E2857', -78 + 26 * n, -60 + 30 * m, 23, 28)
            d.rect('D3DEED/4F5F76/0D1425', -121, -59, 153, 118)
            d.oval('F4F1DE/6F8296', -121, 0, 37, 60)
            d.oval('0C1728/315784', -121, 0, 27, 46)
            d.oval('87BFD9', -129, -9, 9, 19, a=0.67)
        if u > 7.29:
            h = 391 * ease(u, 7.42, 9.65)
            d.line('FFE3A4', 5, (365, yy + 233), (365 + h, yy + 233))
            for x in [365, 365 + h]:
                d.line('FFE3A4', 5, (x, yy + 216), (x, yy + 249))
        if u > 15.01:
            with d.group(706, yy + 472, s=0.82 * ease(u, 16.5, 17.82) + 0.001):
                d.oval('FAFBF7/71879C', 137, 14, 78, 86)
                d.oval('16273C', 142, 12, 48, 55)
                d.shape('ECEBD9/9FB7C9/4C6077', (-146, -71), (-136, 158, 125, 158, 146, -71))
                d.oval('FDFFF5/A6B8C7', 0, -72, 146, 43)
                d.oval('385A6B/B1C0C9', 0, -72, 132, 34)
                d.oval('54291F/9B5C29', 0, -62, 123, 23)
            with d.group(254, yy + 451, s=ease(u, 15.04, 15.62) + 0.001):
                d.rect('E2AF7F/7B442B', -146, -48, 292, 38)
                for x in [-117, 95]:
                    d.rect('A4724F/4E2D27', x, -10, 22, 132)
        d.oval('091225', 516, 435 + 906 * pan, 888, 369, k=3, a=0.88)
    if 3.57 < u < 7.18:
        blit(img, text('1,4 m', BV_XBOLD, 49, (255, 230, 173)), 361, yy + 229)
    if u > 9.22:
        blit(img, text('≈ 150 m', BV_XBOLD, 52, (255, 226, 168)), 548, yy + 294)
