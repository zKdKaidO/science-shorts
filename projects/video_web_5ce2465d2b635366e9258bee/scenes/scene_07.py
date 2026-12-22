from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 3.64
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        for j in range(12):
            d.oval('d2e8ee', 107 + j * 79, 836 + 97 * sin(j * 54), 222, 166, k=3, a=0.43)
        for j in range(82):
            x = 104 + (j * 397 + j * j * 77) % 861
            y = 704 + (j * 81 + 55 * u) % 446
            if x < 540 or j % 4 == 1:
                d.oval('ebfcff/3ab0ec', x, y, 8, 13)
        d.line('ffd27b', 5, (78, 920), (991, 920))
        x = 179 + 703 * ease(t, 0.07, 0.86)
        d.oval('e5feff', x, 920, 99 + 39 * ease(t, 0.51, 0.78))
        d.oval('5d93b2', x, 920, 89)
        d.oval('c9e8fb', x, 920, 57)
    blit(img, text('Nhiều giọt', BV_XBOLD, 44, (255, 244, 221)), 269, 646, 1)
    blit(img, text('Ít giọt', BV_XBOLD, 44, (255, 244, 221)), 815, 646, 1)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
