from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071f27/295343/071a26', 0, 0, 1080, 1920)
        z = 7.02
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(88):
            d.oval('b5de80', j * 783 % 1170, 574 + j * 281 % 751, 12 + j % 16, 12, k=3, a=0.16 * (1 + 0.3 * sin(u + j)))
        with d.group(0, 44, s=1, sy=0.91):
            gap = 113
            cut = 0
            for j in range(3):
                w = 112 - j * 18
                col = ['36533e', 'e1bc79', '2b9da9'][j]
                d.line(col, w, (-60, 1192), (200, 1192, 540 - gap, 1250, 540 - gap, 1122), (540 - gap, 1042, 163, 1021, 163, 850), (163, 569, 917, 564, 917, 850), (917, 1021, 540 + gap, 1042, 540 + gap, 1122), (540 + gap, 1249, 855, 1192, 1150, 1192))
                if cut > 0.005:
                    d.line(col, w * cut, (130, 1192), (948, 1192))
            for i in range(15):
                a = (u * 0.45 + i * 0.84) % 7.8
                d.line('b0faf1', 4, (114 + a * 107, 1182 + i % 5 * 4), (144 + a * 107, 1182 + i % 5 * 4), a=cut * 0.56)
            for h in [-1, 1]:
                x = 540 + h * gap
                d.line('fffcc9', 8, (x, 1151), (x, 1098))
                d.oval('ffeea8', x, 1091, 25)
                d.oval('ff6344/9a211d', x, 1091, 18)
            d.line('ffdb77', 5, (427, 1091), (653, 1091), a=e)
            v = ease(t, 0.21, 0.91) * 3
            if v < 1:
                x = 427 - 264 * v * v * (3 - 2 * v)
                y = 1122 * (1 - v) ** 3 + 3126 * v * (1 - v) ** 2 + 3063 * v * v * (1 - v) + 850 * v ** 3
            elif v < 2:
                x = 540 - 377 * cos(pi * (v - 1))
                y = 850 - 215 * sin(pi * (v - 1))
            else:
                b = 3 - v
                x = 653 + 264 * b * b * (3 - 2 * b)
                y = 1122 * (1 - b) ** 3 + 3126 * b * (1 - b) ** 2 + 3063 * b * b * (1 - b) + 850 * b ** 3
            with d.group(x, y, r=-pi / 2 - 1.17 * sin(v * pi) if v < 1 else pi * (v - 1.5) if v < 2 else pi / 2 + 1.17 * sin(v * pi), s=0.83):
                d.oval('155457', 0, 10, 63, 27, a=0.55)
                d.shape('ffe2b2/a44424', (-52, -20), (22, -21), (65, 0), (22, 21), (-51, 19))
                d.rect('b43622/e55424', -32, -15, 47, 30)
                d.rect('fce89d', -26, -10, 32, 20)
                d.oval('22393d', 18, 0, 9)
    blit(img, text('60 phút', BV_XBOLD, 66, (255, 246, 200)), 540, 807.49, e * max(0, 1 - f * 2))
    blit(img, text('3 phút?', BV_XBOLD, 66, (255, 220, 117)), 540, 810.22, max(0, 2 * f - 1))
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
