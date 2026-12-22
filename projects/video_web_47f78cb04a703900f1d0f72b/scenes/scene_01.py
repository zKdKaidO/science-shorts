from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160e18/603e33/1c0e1d', 0, 0, 1080, 1920)
        z = 5.78
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('eea063', 514, 926, 810, 578, k=3, a=0.28)
        h = 401
        d.rect('ffe0b1/bc8364/885544', 0, 1100, 1080, 159)
        for j in range(12):
            d.line('a87558', 3, (0, 1118 + 11 * j), (630, 1118 + 11 * j + 24 * sin(8 * j), 1090, 1118 + 11 * j), a=0.43)
        d.line('532429', 6, (958, 1103), (940, 1132), (969, 1187))
        d.shape('f4ca78/aa4c21/5c2715', (120, 1100), (310, 1100 - h, 770, 1100 - h, 960, 1100), a=0.94)
        d.line('ffdca4', 6, (120, 1100), (310, 1100 - h, 770, 1100 - h, 960, 1100))
        d.oval('fffce0', 445, 1110 - 0.71 * h, 91, 16, k=3, a=0.73)
        for j in range(20):
            d.oval('59271c', 250 + j * 113 % 549, 1082 - j * 47 % 112 * h / 421, 7 + 4 * sin(j), a=0.72)
        d.line('fffbce', 6, (540, 1100), (540, 1100 - 0.75 * h), a=e)
        d.line('fffbce', 6, (873, 1100), (873, 975), a=ease(t, 0.49, 0.63))
        with d.group(461 - 406 * f, 4):
            with d.group(853, 922, r=-0.6):
                d.rect('6b7478/fff8e3/5a5251', -19, 0, 38, 381, k=1)
                d.oval('fff4de/654c41', 0, 0, 88, 121)
                d.oval('686266/ede8df/8b7871', 0, 0, 75, 106, k=1)
                d.oval('fff2d2', 31, 16, 20, 69, k=3)
    blit(img, text('Tâm', BV_XBOLD, 47, (255, 231, 176)), 539, 716, e)
    blit(img, text('Mép', BV_XBOLD, 42, (255, 231, 176)), 868, 904, ease(t, 0.51, 0.68) * (1 - ease(t, 0.72, 0.79)))
    blit(img, text('Mô phỏng phóng đại', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
