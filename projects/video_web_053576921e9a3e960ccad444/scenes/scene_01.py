from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('081326/172F43/091526', 0, 0, 1080, 1920)
        d.oval('325E78', 510, 897, 669, 812, k=3, a=0.59)
        for i in range(21):
            d.line('628799', 2, (18 + i * 53, 0), (18 + i * 53, 1920), a=0.11)
        d.rect('799295', 0, 0, 1080, 1920, k=4, a=0.09)
        with d.group(540, 1053):
            a = ease(u, 0.74, 5.09)
            b = ease(u, 6.8, 8.52)
            c = ease(u, 8.74, 9.43)
            span = 205 + 49 * a + 124 * b + 46 * c
            void = 38 * ease(u, 4.81, 5.23) + 124 * b + 46 * c
            gap = c * 139
            amp = 26 - 17 * b
            for side in (-1, 1):
                with d.group(side * span, 0, s=-side, sy=1):
                    length = span - void
                    for row in (-1, 0, 1):
                        y = row * 108
                        for j in range(3):
                            a = j * length / 3
                            b = a + length / 3
                            paths = [((a, y), (b, y))]
                            if row != 1:
                                paths = [((a, y), (b, y)), ((a, y + 108 * (j % 2)), (b, y + 108 * (1 - j % 2))), ((a, y), (a, y + 108))]
                            for (x0, x1) in paths:
                                d.line('864221', 23, x0, x1)
                                d.line('F7B35D', 16, x0, x1)
                                d.line('FFE29B', 5, (x0[0], x0[1] - 5), (x1[0], x1[1] - 5))
                            d.oval('FFC773', a, y, 11)
            for i in range(5):
                for sg in (-1, 1):
                    points = [(sg * (span - (span - gap) * j / 90), -129 + 64 * i + amp * sin(j * tau / 15 + i * 0.7 + sg * 0.51 * (1 - j / 90)) + 9 * cos(j * pi / 45 + i)) for j in range(91)]
                    d.line('0A4551', 12, *points)
                    d.line('4ACDCF', 8, *points)
                    d.line('D9FFFF', 3, *[(x, y - 2) for (x, y) in points])
            if void > 12:
                for i in range(3):
                    xx = (-1 if i == 1 else 1) * void * 0.8
                    with d.group(xx, (i - 1) * 102, r=(i - 1.6) * 0.6 * min(void / 60, 1) + 0.07 * sin(u * 2)):
                        d.line('974C2E', 27, (-47, 0), (47, 0))
                        d.line('FFC172', 20, (-47, -4), (47, -4))
                        d.line('FFF1BB', 6, (-46, -10), (47, -10))
            for sg in (-1, 1):
                with d.group(sg * span, 0, r=pi if sg < 0 else 0):
                    d.rect('445474/A7CCCC/203149', 65, -82, 488, 164)
                    d.rect('B8CBD0/475265/142339', 0, -202, 104, 404, k=1)
                    d.rect('8B9EA9/E1E9D7/7F9AAC', 23, -199, 35, 396)
                    for j in range(2):
                        d.oval('142239', 73, 290 * j - 145, 19)
                        d.oval('6E8896', 73, 290 * j - 145, 12)
                    for j in range(14):
                        d.line('142939', 6, (1, 23 * j - 153), (19, 23 * j - 148))
        for i in range(31):
            x = 133 + 27 * i
            d.line('729AAA', 4, (x, 1361), (x, 1361 + 16 + 16 * (i % 5 == 0)))
        d.line('F3F1DA', 5, (133, 1362), (943, 1362))
        for (t, x) in [(5.08, 404), (8.81, 889)]:
            d.oval('FED568', x, 1360, 17, a=ease(u, t - 0.12, t + 0.2))
        d.oval('F8FBED', 133 + 271 * a + 475 * b + 26 * c, 1362, 10)
