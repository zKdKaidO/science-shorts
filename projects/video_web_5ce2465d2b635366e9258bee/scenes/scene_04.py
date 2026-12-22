from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 3.48
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        with d.group(540, 903, s=0.74 + 0.26 * e):
            for i in range(6):
                r = 245 - i * 42
                d.oval('eefdfa/bedde9' if i % 2 == 0 else '7296b3/386080', 0, 0, r, r * 0.94)
                for j in range(19):
                    a = j * 2.4 + i
                    d.oval('ffffff', (r - 17) * cos(a), (r - 17) * 0.94 * sin(a), 3.6 + 2.8 * sin(j * 29), a=0.39 if i % 2 == 0 else 0.07)
            d.oval('ddfcff', 0, 0, 31)
        for i in range(5):
            d.oval('b7582f', 596 + i * 42, 903, 13, a=f)
            d.oval('ffe384', 596 + i * 42, 903, 8, a=f)
    blit(img, text('5 vành = 5 chuyến?', BV_XBOLD, 47, (255, 223, 140)), 540, 1190, f)
    blit(img, text('Mẫu minh họa khác', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
