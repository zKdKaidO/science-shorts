from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 8.82
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        for i in range(22):
            d.oval('bcfff8/23849c', 56 + i * 46, 1110, 22)
        with d.group(232, 1066, r=-0.67 * (1 - e)):
            d.rect('ebcf81/d68540', 0, -91, 652, 67)
            d.line('fbe5a4', 34, (362, -73), (156, -254))
            for i in range(14):
                d.oval('fff4bb/d48c3d', 12 + i * 47, 0, 22)
        for j in range(14):
            a = ease(e, 0.52 + 0.028 * j, 0.61 + 0.028 * j)
            d.oval('deff60', 242 + j * 47, 1088, 46, 20, k=3, a=a)
    blit(img, text('van der Waals', BV_XBOLD, 56, (222, 255, 143)), 544, 1217, f)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
