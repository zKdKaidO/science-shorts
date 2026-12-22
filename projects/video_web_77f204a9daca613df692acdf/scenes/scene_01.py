from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 9.64
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        for j in range(2):
            with d.group(292 + 487 * j, 872, r=0.03 - 0.06 * j):
                d.rect('fffbdf/dbcba9', -178, -215, 356, 430)
                for i in range(17):
                    y = -181 + i * 22
                    d.line('bfb69f', 2, (-146, y), (136, y + 4), a=0.55)
                d.shape('d29c64', (179, 163), (179, 215), (118, 215))
    blit(img, text('MỰC', BV_XBOLD, 113, (17, 19, 26)), 289, 873, 1)
    blit(img, text('MỰC', BV_XBOLD, 113, (17, 19, 26)), 781, 873, 1)
    blit(img, text('A · Laser', BV_XBOLD, 45, (255, 244, 221)), 290, 1182, 1)
    blit(img, text('B · Gốc nước', BV_XBOLD, 45, (182, 255, 243)), 780, 1182, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
