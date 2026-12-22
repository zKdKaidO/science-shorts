from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 3.16
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        d.rect('7ad4cc/205050/0a293b', 0, 1097, 1080, 102)
        d.line('edfffe', 6, (0, 1097), (1080, 1097))
        for i in range(10):
            d.line('d4fffa', 5, (i * 143, 1113), (i * 143 - 64, 1184), a=0.22)
        for i in range(14):
            x = 84 + 72 * i + 12 * sin(u + i)
            d.line('93c15d', 13, (x, 665), (x - 38, 825, 53 + x, 948, x - 12, 1092), a=1 - e)
        d.rect('a2bf52/658649', 34, 601, 1013, 94, a=1 - e)
        d.line('e6c25d', 39, (536, 629), (546, 753), (475, 872), a=e)
        for i in range(7):
            x = 182 + i * 103
            d.line('ffd28d', 13, (475, 868), (x - 73, 938), (x, 1084), a=e)
            for j in range(3):
                d.line('f5e885', 6, (x - 20, 1043), (x + j * 26 - 28, 1091), a=e)
                d.rect('dfff81', x + j * 26 - 42, 1080, 24, 13, a=e)
                d.oval('cbff83', x + j * 26 - 28, 1084, 42, 24, k=3, a=ease(t, 0.56 + 0.03 * i, 0.65 + 0.03 * i))
    blit(img, text('Một sợi', BV_XBOLD, 47, (255, 237, 179)), 735, 735, e)
    blit(img, text('Đầu dẹt', BV_XBOLD, 44, (255, 255, 255)), 518, 1152, f)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
