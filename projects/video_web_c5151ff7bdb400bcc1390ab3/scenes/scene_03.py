from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('020e1e/132c40/030d19', 0, 0, 1080, 1920)
        z = 7.18
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(8):
            y = 600 + 88 * j
            d.line('5b8799', 2, (53, y), (1027, y), a=0.22)
        for i in range(11):
            x = 103 + i * 87
            d.line('5b8799', 2, (x, 553), (x, 1300), a=0.19)
        d.rect('9aaccd/48667f', 146, 1054, 143, 152)
        with d.group(207, 998, r=0.84):
            d.shape('e7eff7/76828a', (-181, 0), (-117, 192, 119, 192, 181, 0))
            d.line('abd3e6', 8, (-160, 0), (0, -74), (160, 0))
            d.oval('fffadb', 0, -74, 16)
        for j in range(3):
            v = (u * 0.62 + 0.33 * j) % 1
            d.oval('7ffff9', 311 + 486 * v, 959 - 262 * v, 20, k=3)
            d.oval('ffdd64', 815 - 489 * v, 759 + 265 * v, 23, k=3, a=e)
        for j in range(22):
            d.oval('98f5a5', 830 + 88 * cos(j * 1.2), 727 + 57 * sin(4 * j), 13)
        for i in range(14):
            d.rect('85e5a2' if i < 9 else 'ffde61', 450 + i * 34, 1121, 26, 67, a=e)
    blit(img, text('Phản hồi', BV_XBOLD, 45, (223, 255, 167)), 712, 1055, e)
    blit(img, text('Radar · mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
