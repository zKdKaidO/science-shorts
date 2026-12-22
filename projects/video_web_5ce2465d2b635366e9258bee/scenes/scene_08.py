from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 7.02
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        d.rect('fff2ce/d7bd9e', 83, 692, 384, 447)
        for i in range(17):
            d.rect('534634', 119 + 18 * i, 1004, 4, 28 + 24 * (i % 4 == 0))
        with d.group(755, 907, s=0.89):
            for i in range(6):
                r = 245 - i * 42
                d.oval('eefdfa/bedde9' if i % 2 == 0 else '7296b3/386080', 0, 0, r, r * 0.94)
                for j in range(19):
                    a = j * 2.4 + i
                    d.oval('ffffff', (r - 17) * cos(a), (r - 17) * 0.94 * sin(a), 3.6 + 2.8 * sin(j * 29), a=0.39 if i % 2 == 0 else 0.07)
            d.oval('ddfcff', 0, 0, 31)
        d.oval('163864', 723, 854, 129, a=e)
        d.oval('97cad7', 723, 854, 116, a=e)
        d.oval('e3f8ff', 723, 854, 81, a=e)
        d.oval('6daac4', 723, 854, 68, a=e)
        d.oval('ffffff', 701, 827, 19, a=e)
    blit(img, text('Khi đo', BV_XBOLD, 43, (82, 60, 40)), 272, 788, 1)
    blit(img, text('> 20 cm', BV_XBOLD, 54, (16, 37, 54)), 275, 894, 1)
    blit(img, text('Bọt khí', BV_XBOLD, 45, (204, 252, 255)), 719, 1191, e)
    blit(img, text('Số đo và lát cắt minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
