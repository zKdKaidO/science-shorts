from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('081326/172F43/091526', 0, 0, 1080, 1920)
        d.oval('325E78', 510, 897, 669, 812, k=3, a=0.59)
        for i in range(21):
            d.line('628799', 2, (18 + i * 53, 0), (18 + i * 53, 1920), a=0.11)
        d.rect('799295', 0, 0, 1080, 1920, k=4, a=0.09)
        if u < 10.32:
            with d.group(540, 668):
                swing = ease(u, 6.52, 7.1)
                span = 221 + 47 * ease(u, 1.1, 6.52) + 69 * swing
                void = 96 * swing
                gap = 0
                amp = 24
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
        else:
            f = ease(u, 12.91, 19.61)
            for front in (0, 1):
                if front:
                    with d.group(324 + 342 * f, 670, r=-0.59 + 0.73 * f):
                        d.shape('FFDB83/BD4D2A', (-258, -36), (-196, -12), (-225, 4), (-197, 33), (201, 33), (201, -36))
                        d.line('FFFEA4', 7, (-202, -29), (199, -29))
                        d.line('FFCD7A', 42, (118, -19), (165, -142))
                for j in range(8):
                    x = 236 + j * 86
                    tug = max(0, 1 - abs(337 + 342 * f - x) / 254)
                    hand = 1 if front else -1
                    cord = [(x + 121 * tug * sin(t * pi / 24) + hand * 52 * sin(t * pi / 24), 402 + t * 22 + 36 * sin(j * 1.7 + t * 0.27)) for t in range(25)]
                    d.line('0A3D54', 21, *cord)
                    d.line('63E4DC' if front else '17859F', 12, *cord)
                    d.oval('FFE38A', x + 121 * tug + hand * 49, 644, 92, k=3, a=tug * 0.77 * front)
