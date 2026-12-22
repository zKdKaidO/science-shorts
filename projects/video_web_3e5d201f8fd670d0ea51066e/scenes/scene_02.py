from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('072932/115c5b/032334', 0, 0, 1080, 1920)
        z = 2.9
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(15):
            d.line('59a590', 2, (0, 584 + j * 49), (1080, 584 + j * 49), a=0.19)
        with d.group(27, 0, s=0.95):
            d.rect('0d222e', 222, 642, 654, 602)
            d.rect('fffde5/ead7ac', 211, 627, 655, 605)
            for j in range(18):
                d.line('c9ad81', 2, (246, 646 + j * 33), (823, 650 + j * 33), a=0.24)
            d.line('62492d', 3, (235, 1104), (844, 1104))
            for j in range(2):
                x = 153 + 775 * j
                with d.group(x, 894, r=0.08 if j == 0 else -0.08):
                    d.rect('26323a/596977/131720', -31, -153, 62, 349, k=1)
                    d.rect('3cdeff/1465dd' if j == 0 else 'ff7566/bf2429', -40, -237, 80, 171)
                    d.rect('edfffb', -33, -165, 8, 78)
                    d.shape('e8d9bd', (-31, 196), (31, 196), (0, 258))
            for i in range(2):
                d.oval('1d1519', 418 + 241 * i, 922, 90, 115)
                d.oval('f6e4bc', 418 + 241 * i, 922, 65, 90)
            x = 418 + 239 * ease(t, 0.36, 0.73)
            d.line('5f4835', 32, (x + 99, 1012), (x + 194, 1122))
            d.oval('425664', x, 922, 143)
            d.oval('f9eacc', x, 922, 129)
            d.oval('141824', x, 922, 95, 118)
            d.oval('eee4c7', x, 922, 69, 91)
            d.oval('ffffff', x - 60, 862, 71, 31, k=3, a=0.62)
    blit(img, text('Câu đố · mẫu minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
