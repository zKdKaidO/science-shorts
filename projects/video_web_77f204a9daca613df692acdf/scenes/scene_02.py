from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 6.44
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        with d.group(540, 898, s=1.39):
            d.rect('fffbdf/dbcba9', -178, -215, 356, 430)
            for i in range(17):
                y = -181 + i * 22
                d.line('bfb69f', 2, (-146, y), (136, y + 4), a=0.55)
            d.shape('d29c64', (179, 163), (179, 215), (118, 215))
        with d.group(540, 695 + 228 * e, s=1 - 0.72 * f):
            d.shape('cdffff/148cb9', (0, -97), (66, -5, 97, 57, 0, 86), (-103, 74, -57, -9, 0, -97))
            d.oval('fcfff9', -19, 19, 12, 25)
    blit(img, text('MỰC', BV_XBOLD, 157, (22, 27, 38)), 540, 925, 1)
    blit(img, text('In laser', BV_XBOLD, 38, (54, 67, 88)), 540, 1111, 1)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
