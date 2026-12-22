from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 3.18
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
        g = ease(t, 0.56, 0.86)
        d.shape('071b2e', (510 + 28 * g, 634), (570 - 28 * g, 634), (540, 704), a=ease(t, 0.4, 0.51))
        for j in [-1, 1]:
            with d.group(540, 663, s=j, sy=1):
                d.line('d6ffff', 10, (181, 0), (78, 0), a=g)
                d.shape('d6ffff', (48, 0), (88, -22), (88, 22), a=g)
    blit(img, text('Lõi kéo', BV_XBOLD, 44, (255, 225, 151)), 540, 1022, e)
    blit(img, text('Nén', BV_XBOLD, 37, (188, 239, 255)), 540, 1147, e)
    blit(img, text('Mô phỏng · màu quy ước', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
