from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        focus = ease(t, 0.15, 0.331)
        back = ease(t, 0.55, 0.663)
        offset = ease(t, 0.72, 0.882)
        if t < 0.36:
            with d.group(512, 1081, s=1 + focus):
                d.oval('17233d', 0, 0, 372)
                d.oval('03081b', 0, 0, 348)
                for j in range(15):
                    a = j * 2.39
                    r = 83 + 13 * j
                    d.oval('fff7d0', r * cos(a), r * sin(a), 12 + 21 * (0.5 + 0.5 * sin(j)), 20, k=3, a=0.64 + 0.18 * cos(j + 3 * u))
                d.oval('111a2e', 0, 0, 92)
        with d.group(1160 * (1 - focus) - 1240 * back, 0):
            d.rect('cfd0bb/696674/1a1e34', 397, 914, 68, 499, k=1)
            for b in range(7):
                m = (b + cycle(u, 1.2)) * 57
                d.line('9edfff', 6, (m, 689), (m, 1392), a=0.77)
                d.line('aaddff', 5, (465 + m, 690), (465 + m, 914), a=0.7)
                d.line('aaddff', 5, *[(465 + m * cos(j * pi / 54), 914 + m * sin(j * pi / 54)) for j in range(28)], a=0.73 * (1 - m / 481))
            d.oval('ddfaff', 456, 920, 34, k=3)
        with d.group(1260 * (1 - back), 0):
            d.shape('d6edf6/46597a/202038', (80, 1232), (424, 1232), (500, 1232 - 55 * offset, 595, 1232), (931, 1232), (933, 1321), (80, 1321))
            d.oval('98d6ff', 512, 1221, 97, 31, k=3, a=offset)
            for j in range(4):
                x = 381 + j * 65
                d.line('a1dfff', 5, (x - 286, 733), (x, 1232 - [0, 11, 27.4, 10][j] * offset), (x + 262 + (j - 1.75) * 86 * offset, 728))
                d.oval('ffd8a0', x + 262 + (j - 1.75) * 86 * offset, 728, 38, 30, k=3)
            d.line('9faec9', 4, (296, 728), (926, 728))
