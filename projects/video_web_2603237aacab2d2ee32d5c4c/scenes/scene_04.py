from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        sea = 558 - 519 * ease(u, 8.3, 11.7)
        d.rect('0E4868/C0E6DC', 0, 0, 1080, 622)
        d.rect('229597/073450/060F23', 0, sea, 1080, 1920 - sea)
        d.rect('658693', 0, 0, 1080, 1920, k=4, a=0.1)
        d.oval('BDE796', 483, sea + 17, 563, 79, k=3)
        d.line('8EE4DE', 6, (0, sea), (1080, sea))
        for j in range(24):
            f = (j * 0.314 + 0.36 * u) % 1
            d.oval('FFFBEB', 505 + f * (214 + 128 * sin(j)), sea - 428 * f, 83 + 112 * f, 92 + 142 * f, k=3, a=(1 - f) * ease(u, 5.9, 7.45))
        mag = ease(u, 8.3, 11.7)
        gas = ease(u, 13.9, 18.5)
        with d.group(540, 768 + mag * 311, s=1 + 1.19 * mag):
            d.shape('38495A/08162B', (-790, 467), (-361, 214, -127, -48), (-47, -29), (62, -31), (119, -45), (272, 134, 789, 401), (790, 1260), (-790, 1260))
            d.shape('EF4435/FDA122', (-45, 0), (-71, 121), (-189, 196), (-132, 329), (17, 446), (122, 253), (66, 149), (47, -7))
            d.line('FFF171', 24, (0, 292), (-101, 133, 29, 127, 0, -9))
            for j in range(29):
                f = (j * 0.391 + u * 0.317) % 1
                d.oval('C0ECBC', 81 * sin(j * 12) * f, -216 * f, 8 + 17 * f, k=3, a=1 - f)
        if u > 8.42:
            d.rect('111728/462124/091728', 0, 0, 1080, 1920)
            d.oval('FF562E', 540, 645, 798, 703, k=3, a=0.68)
            d.rect('D4A593', 0, 0, 1080, 1920, k=4, a=0.12)
            with d.group(540, 785 - 177 * mag, s=1.12 + 0.62 * mag + 1.26 * gas):
                d.oval('FCB727/F64E1B/A41817', 0, 0, 142, 123)
                for j in range(31):
                    x = 120 * sqrt(j / 31) * cos(j * 2.4)
                    y = 93 * sqrt(j / 31) * sin(j * 2.4)
                    sz = 1.9 + gas * (7 + j % 12)
                    d.oval('FFE274', x, y, sz + 2)
                    d.oval('7D231B/C5481E', x, y, sz)
