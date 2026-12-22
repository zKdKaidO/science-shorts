from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 1.16
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('12899a', 421, 951, 734, 470, k=3, a=0.27)
        for i in range(16):
            d.line('437990', 1, (0, 578 + i * 48), (1080, 578 + i * 48), a=0.2)
        d.oval('aafffc/2587b8/0e4662', 540, 913, 276)
        d.oval('f9be5d/e14d34/762439', 540, 913, 210)
        for i in range(36):
            a = tau * i / 36
            r = 209 - 56 * e
            d.line('fffec9', 5, (540 + r * cos(a), 913 + r * sin(a)), (540 + r * cos(a + 0.1), 913 + r * sin(a + 0.1)))
        for j in [-1, 1]:
            with d.group(540, 913, s=j, sy=1):
                d.line('fff3cf', 10, (23, 0), (120, 0))
                d.shape('fff3cf', (147, 0), (104, -26), (104, 26))
                d.line('72faff', 12, (424, 0), (311, 0), a=e)
                d.shape('72faff', (281, 0), (329, -28), (329, 28), a=e)
        d.rect('eac082/cf844a', 246, 1205, 588, 46, a=f)
        for i in range(29):
            d.rect('603724', 260 + i * 20, 1206, 3, 13 + i % 2 * 8, a=f)
        d.line('ff8358', 13, (247, 1197), (833, 1197), a=f)
    blit(img, text('Lõi kéo', BV_XBOLD, 44, (255, 225, 151)), 540, 1022, e)
    blit(img, text('Nén', BV_XBOLD, 37, (188, 239, 255)), 540, 1147, e)
    blit(img, text('Mô phỏng · màu quy ước', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
