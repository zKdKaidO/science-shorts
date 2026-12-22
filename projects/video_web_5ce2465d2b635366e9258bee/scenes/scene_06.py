from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('10152b/2e5568/081525', 0, 0, 1080, 1920)
        z = 5.46
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('82dfff', 545, 938, 679, 545, k=3, a=0.24)
        for i in range(47):
            d.oval('d1fdff', i * 97 % 1080, (i * 281 + 18 * u) % 1920, 1 + i % 4, a=0.3)
        for j in range(2):
            x = 293 + j * 493
            d.rect('75cdeb/2273a0', x - 203, 774, 406, 415)
            v = e if j == 0 else f
            d.rect('f8ffff/cee3f9' if j == 0 else 'afdef4/5f98c0', x - 202, 1189 - 415 * v, 404, 415 * v + 0.01)
            for i in range(31):
                xx = x - 166 + (i * 91 + i * i * 57) % 324
                y = 823 + i * 41 % 268 - j * 599 * ease(t, 0.44, 0.76)
                if y > 724 and y < 1184:
                    d.oval('75aac3', xx, y, 18, a=0.83)
                    d.oval('edffff', xx - 3, y - 3, 12)
            d.oval('ffffff', x, 953, 169, k=3, a=0.56 * v)
            d.rect('edffff', x - 142, 1093, 284, 79, a=0.84 * v)
    blit(img, text('Đông nhanh', BV_XBOLD, 47, (255, 244, 221)), 292, 687, 1)
    blit(img, text('Đông chậm', BV_XBOLD, 47, (255, 244, 221)), 787, 687, 1)
    blit(img, text('Đục', BV_XBOLD, 43, (27, 58, 90)), 293, 1134, e)
    blit(img, text('Trong hơn', BV_XBOLD, 42, (20, 46, 82)), 782, 1134, f)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
