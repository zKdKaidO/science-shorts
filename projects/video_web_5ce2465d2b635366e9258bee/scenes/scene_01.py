from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 12.46
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        d.rect('708490/314459', 108, 616, 862, 599)
        d.rect('364e61/abcddd', 143, 662, 789, 476)
        with d.group(535, 910, s=1.07):
            d.oval('f5f9ff/91cbdc/48769b', 0, 0, 218, 191, k=2)
            for i in range(23):
                a = 2.4 * i
                r = 194 - 41 * (i % 4)
                d.oval('faffff/b9deed/729bc1', r * cos(a), r * 0.82 * sin(a), 51 + 21 * sin(i * 9), 53, k=2, a=0.79)
            d.oval('ffffff', -51, -41, 166, k=3, a=0.76)
            for i in range(28):
                d.oval('ffffff', 113 * sin(i * 65), 97 * cos(i * 9), 3 + i % 5, a=0.55)
        d.rect('f7d481/c18b45', 191, 1122, 703, 73)
        for i in range(45):
            d.rect('452f20', 207 + 15 * i, 1122, 4, 24 + 18 * (i % 4 == 0))
        d.rect('061324', 108, 617, 862, 606, a=0.89 * ease(u, z, z + 0.18))
        d.rect('fff5bb', 331, 616, 419, 19, a=1 - ease(u, z, z + 0.18))
        d.oval('fffcce', 540, 659, 435, 135, k=3, a=0.54 * (1 - ease(u, z, z + 0.18)))
    blit(img, text('?', BV_XBOLD, 84, (255, 228, 153)), 546, 1069, 1 - e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
