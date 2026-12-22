from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('072932/115c5b/032334', 0, 0, 1080, 1920)
        z = 11.42
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(15):
            d.line('59a590', 2, (0, 584 + j * 49), (1080, 584 + j * 49), a=0.19)
        with d.group(27, 0, s=0.95):
            d.rect('0d222e', 222, 642, 654, 602)
            d.rect('fffde5/ead7ac', 211, 627, 655, 605)
            for j in range(18):
                d.line('c9ad81', 2, (246, 646 + j * 33), (823, 650 + j * 33), a=0.24)
            d.line('62492d', 3, (235, 1104), (844, 1104))
            v = ease(t, 0.22, 0.94)
            d.oval('1162aa', 540 - 108 * ease(t, 0.22, 0.5), 1104 - 365 * v, 47, 32)
            d.oval('893281', 540 + 105 * ease(t, 0.22, 0.53), 1104 - 175 * ease(t, 0.22, 0.42) - 43 * f, 47, 32)
            d.oval('13121d', 540, 1104, 48, 34, a=1 - ease(t, 0.22, 0.32))
            d.oval('18374b', 747, 819, 64)
            d.oval('fff3dc', 747, 819, 56)
            d.line('6c3252', 8, (747, 819), (747 + 46 * sin(12 * v), 819 - 46 * cos(12 * v)))
    blit(img, text('Theo nước', BV_XBOLD, 38, (21, 67, 122)), 371.84999999999997, 624.15, 1)
    blit(img, text('Nán lại', BV_XBOLD, 41, (121, 50, 100)), 635, 965.1999999999999, e)
    blit(img, text('Câu đố · mẫu minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
