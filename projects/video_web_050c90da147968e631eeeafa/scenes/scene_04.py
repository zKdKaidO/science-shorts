from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 10.96
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        d.rect('7ad4cc/205050/0a293b', 0, 1097, 1080, 102)
        d.line('edfffe', 6, (0, 1097), (1080, 1097))
        for i in range(10):
            d.line('d4fffa', 5, (i * 143, 1113), (i * 143 - 64, 1184), a=0.22)
        for j in range(2):
            x = 276 + j * 534
            v = j * e
            a = ease(t, 0.08, 0.22)
            y = 978 + 119 * a
            d.line('ffca75', 35, (x + 95 - 101 * v, 739), (x - 24 - 105 * v, 894), (x, y - 10))
            with d.group(x, y, r=-0.84 * (1 - v)):
                d.rect('fffed1/deb760', 0, -26, 145, 26)
            d.oval('b8ff6c', x + 63 * v, y, 20 + 144 * v, 31, k=3)
            if j:
                d.line('bfff70', 10, (884, 672), (775, 672), a=e)
                d.shape('bfff70', (729, 672), (777, 645), (777, 699), a=e)
    blit(img, text('Ấn', BV_XBOLD, 48, (244, 255, 204)), 276, 1160, 1)
    blit(img, text('Ấn và rê', BV_XBOLD, 47, (244, 255, 204)), 797, 1160, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
