from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 6.44
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        for j in range(3):
            x = 224 + 315 * j
            with d.group(x, 1029 - 202 * (0.36 + (0.048 + 0.088 * j) * (1 - e)), s=0.36 + (0.048 + 0.088 * j) * (1 - e)):
                d.oval('f5f9ff/91cbdc/48769b', 0, 0, 218, 191, k=2)
                for i in range(23):
                    a = 2.4 * i
                    r = 194 - 41 * (i % 4)
                    d.oval('faffff/b9deed/729bc1', r * cos(a), r * 0.82 * sin(a), 51 + 21 * sin(i * 9), 53, k=2, a=0.79)
                d.oval('ffffff', -51, -41, 166, k=3, a=0.76)
                for i in range(28):
                    d.oval('ffffff', 113 * sin(i * 65), 97 * cos(i * 9), 3 + i % 5, a=0.55)
            d.oval('87e7ff', x, 1034, 48 + 63 * e, 12, a=e)
        d.line('ffe497', 4, (90, 882), (992, 882), a=e)
    blit(img, text('Cùng kích thước lúc đo', BV_XBOLD, 45, (255, 220, 153)), 539, 1176, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
