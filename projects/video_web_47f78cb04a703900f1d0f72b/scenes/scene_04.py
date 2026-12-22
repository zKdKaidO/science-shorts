from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160e18/603e33/1c0e1d', 0, 0, 1080, 1920)
        z = 7.6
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
        for j in range(5):
            x = 221 + (u * 92 + j * 137) % 681
            d.line('aff8dd', 8, (x - 61, 1052), (x, 1052))
            d.shape('aff8dd', (x + 12, 1052), (x - 8, 1039), (x - 8, 1065))
        for i in range(25):
            v = (u * 0.66 + i / 25) % 1
            x = 535 + (1 - 2 * (i % 2)) * (397 - i % 7 * 12)
            y = 1050 - 0.18 * h - v * 202
            d.oval('9cece4', x + 11 * sin(v * 7 + i), y, 6, 13, a=(1 - v) * 0.84)
        x = 335 + 574 * ease(u, z + 1, D - 0.7)
        d.oval('ffdf5c', x, 1080, 18)
        d.oval('402022', x, 1080, 13)
        d.rect('2b1b22', 0, 554, 744 * (1 - e) + 0.01, 711, a=0.97 * (1 - e))
    blit(img, text('Dòng bù', BV_XBOLD, 49, (255, 251, 204)), 541, 943, e)
    blit(img, text('Mô phỏng phóng đại', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
