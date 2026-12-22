from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('081326/172F43/091526', 0, 0, 1080, 1920)
        d.oval('325E78', 510, 897, 669, 812, k=3, a=0.59)
        for i in range(21):
            d.line('628799', 2, (18 + i * 53, 0), (18 + i * 53, 1920), a=0.11)
        d.rect('799295', 0, 0, 1080, 1920, k=4, a=0.09)
        with d.group(540, 1060):
            t = ease(u, 8.2, 11.4)
            f = ease(u, 12.3, 12.83)
            g = ease(u, 15, 18.47)
            span = 297 + 36 * t + 64 * g
            void = 56 + 24 * f + 64 * g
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
        for side in (-1, 1):
            d.line('EAA251', 21, (540 + side * void, 952), (540 + side * void, 1168))
            d.line('FFE5A8', 5, (536 + side * void, 952), (536 + side * void, 1168))
        for j in range(5):
            delay = [14.9, 16.22, 12.3, 17.06, 17.69][j]
            y = 952 + 54 * j
            b = ease(u, delay, delay + 0.48)
            for side in (-1, 1):
                d.line('FFBB6D', 16, (540 + side * void, y), (540 + side * (void - 42) * b, y + 19 * b * side))
            d.oval('FF5635', 540, y, 73, k=3, a=b * (1 - ease(u, delay + 0.42, delay + 2.17)))
