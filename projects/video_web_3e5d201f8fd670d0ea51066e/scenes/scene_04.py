from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('072932/115c5b/032334', 0, 0, 1080, 1920)
        z = 5.28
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
            for j in range(3):
                d.oval('131c22', 309 + 229 * j, 1103, 25, a=0)
            d.rect('53aec4', 105, 1162, 873, 89, a=0.87)
            d.rect('639ac2', 212, 1162 - 462 * ease(u, z, z + 10), 653, 462 * ease(u, z, z + 10) + 0.01, a=0.29)
            w = ease(u, z + 3.56, z + 10.28) * 0.52
            levels = [w, w, w]
            for j in range(3):
                x = 309 + j * 229
                v = levels[j]
                d.oval('13121d', x, 1104, 26, 22, a=1 - v)
                for b in range(2):
                    if j > 0 or b == 0:
                        y = 1104 - v * (299 if j == 0 else 179 + 181 * b)
                        col = 'e8aa10' if j == 0 else '782e99' if b == 0 else '1658cc'
                        d.oval(col, x, y, 82, 53, k=3, a=0.87 * v)
                        d.oval(col, x, y, 52, 25, a=0.93 * v)
    blit(img, text('Câu đố · mẫu minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
