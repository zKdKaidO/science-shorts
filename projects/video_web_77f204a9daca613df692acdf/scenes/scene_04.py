from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('081b2a/10495e/0a1428', 0, 0, 1080, 1920)
        z = 7.14
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('41bdb5', 540, 970, 691, 586, k=3, a=0.29)
        for i in range(100):
            x = 139 + i % 10 * 52
            y = 668 + i // 10 * 54
            d.rect('90edf5/118db5', x, y, 46, 49)
        d.rect('fff4bb', 347, 938, 46, 49, a=e)
        d.line('ffefb4', 6, (373, 956), (674, 956), (711, 915), a=e)
    blit(img, text('100 kg', BV_XBOLD, 61, (255, 244, 221)), 829, 731, 1)
    blit(img, text('≈ 1 kg', BV_XBOLD, 52, (255, 244, 187)), 830, 905, e)
    blit(img, text('xơ khô', BV_XBOLD, 45, (255, 244, 187)), 834, 977, e)
    blit(img, text('Quy đổi theo khối lượng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
