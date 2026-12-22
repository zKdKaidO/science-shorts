from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('081326/172F43/091526', 0, 0, 1080, 1920)
        d.oval('325E78', 510, 897, 669, 812, k=3, a=0.59)
        for i in range(21):
            d.line('628799', 2, (18 + i * 53, 0), (18 + i * 53, 1920), a=0.11)
        d.rect('799295', 0, 0, 1080, 1920, k=4, a=0.09)
        with d.group(540, 655):
            f = ease(u, 7.53, 11.68)
            span = 181 + 212 * f + 11 * sin(u * 2)
            amp = 41 - 28 * f
            gap = 0
            for i in range(5):
                for sg in (-1, 1):
                    points = [(sg * (span - (span - gap) * j / 90), -129 + 64 * i + amp * sin(j * tau / 15 + i * 0.7 + sg * 0.51 * (1 - j / 90)) + 9 * cos(j * pi / 45 + i)) for j in range(91)]
                    d.line('0A4551', 12, *points)
                    d.line('4ACDCF', 8, *points)
                    d.line('D9FFFF', 3, *[(x, y - 2) for (x, y) in points])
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
        for i in range(5):
            d.line('75B6BF', 4, (359, 930 + i * 29), (721, 930 + i * 29), a=0.09)
        for sg in (-1, 1):
            d.line('FFE28C', 6, (540 + sg * 181, 857), (540 + sg * 181, 938))
            d.line('FFEBAB', 5, (540 + sg * 181, 898), (540 + sg * span, 898))
            d.oval('FFEBAB', 540 + sg * span, 898, 9)
