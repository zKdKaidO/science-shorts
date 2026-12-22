from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0d1626/2d3544/0e1b23', 0, 0, 1080, 1920)
        z = 3.84
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('f1ab50', 540, 917, 660, 624, k=3, a=0.23)
        with d.group(0, 42, sy=0.9, s=1):
            d.rect('e6c792/74523a', 32, 611, 1016, 683)
            d.rect('6099cd/f8ecc5', 62, 642, 956, 609)
            for j in range(5):
                x = j * 361 - 145 - t * 116
                d.shape('778e9d/304b55', (x - 309, 1074), (x, 700 + 92 * (j % 3)), (x + 318, 1074))
                y = 700 + 92 * (j % 3)
                d.shape('fff1dc', (x - 75, y + 81), (x, y), (x + 75, y + 87), (x + 15, y + 55), (x - 14, y + 76))
            d.rect('8fa359/3c5830', 62, 1024, 956, 227)
            for i in range(5):
                x = 65 + (i * 207 - 479 * u) % 923
                d.rect('b66e2f/432619', x, 910, 31, 341, k=1, a=1 - ease(t, 0.88, 0.98))
            for y in [988, 1096]:
                d.rect('f1bb74/623624', 62, y, 956, 29)
            d.rect('38281d', 24, 607, 47, 688)
            d.rect('38281d', 1009, 607, 47, 688)
    blit(img, text('Minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
