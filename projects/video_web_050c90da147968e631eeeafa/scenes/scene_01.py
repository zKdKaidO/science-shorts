from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 11.02
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        d.rect('468487/b4fff6', 0, 645, 1080, 101)
        for h in [-1, 1]:
            lift = 0.28 * e if h == 1 else 0
            with d.group(540 + (234 + 0) * h, 926):
                d.rect('354d60/86abad', -82, 138, 169, 128)
                d.oval('8fcdb1/47758a', 0, 67, 128, 124)
                for j in range(5):
                    x = (j - 2) * 58
                    b = lift * (j + 1) / 5
                    d.line('8fc7b3', 49, (x * 0.69, 73), (x, -48), (x + 41 * b, -141 + 79 * b))
                    d.oval('cdff85/5fc87a', x + 41 * b, -147 + 79 * b, 29, 33)
                    d.oval('d3ff68', x, -180, 63, 19, k=3, a=1 - b)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
