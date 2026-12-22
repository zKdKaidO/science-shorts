from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071f27/295343/071a26', 0, 0, 1080, 1920)
        z = 2.22
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(88):
            d.oval('b5de80', j * 783 % 1170, 574 + j * 281 % 751, 12 + j % 16, 12, k=3, a=0.16 * (1 + 0.3 * sin(u + j)))
        with d.group(0, 44, s=1, sy=0.91):
            gap = 117
            cut = e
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
            with d.group(386 + 308 * ease(t, 0.39, 0.78), 1194, s=0.79):
                d.oval('155457', 0, 10, 63, 27, a=0.55)
                d.shape('ffe2b2/a44424', (-52, -20), (22, -21), (65, 0), (22, 21), (-51, 19))
                d.rect('b43622/e55424', -32, -15, 47, 30)
                d.rect('fce89d', -26, -10, 32, 20)
                d.oval('22393d', 18, 0, 9)
    blit(img, text('300 m', BV_XBOLD, 58, (255, 222, 117)), 540, 862.09, e)
    blit(img, text('3 phút', BV_XBOLD, 48, (248, 255, 179)), 540, 944.9, f)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
