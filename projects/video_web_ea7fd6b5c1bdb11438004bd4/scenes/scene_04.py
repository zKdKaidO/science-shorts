from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 6.16
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('12899a', 421, 951, 734, 470, k=3, a=0.27)
        for i in range(16):
            d.line('437990', 1, (0, 578 + i * 48), (1080, 578 + i * 48), a=0.2)
        d.rect('247eb9/07253e', 0, 872, 1080, 419)
        d.line('91e7ff', 6, (0, 872), (180, 842, 340, 920, 550, 873), (747, 824, 865, 908, 1080, 864))
        with d.group(540, 762 + 288 * e):
            d.shape('fed94c/fb9d37/be3d25', (0, -215), (20, -145, 168, -114, 168, 0), (168, 218, -168, 220, -168, 0), (-168, -110, -37, -140, 0, -215))
            d.oval('8cf6ff/27759b', 0, 0, 166, 169, a=e)
            d.oval('fff582/f3890e/e43820', 0, 0, 163 - 56 * e, 164 - 56 * e, k=2)
            d.oval('fff6d4', -82, -65, 29, 18, a=0.68)
        for j in range(22):
            d.oval('a3ecff', 540 + (213 + 87 * sin(j)) * cos(pi * j), 1217 - (j * 79 + 111 * u) % 352, 6 + j % 13, a=0.55 * e)
    blit(img, text('Vỏ nguội', BV_XBOLD, 44, (153, 246, 255)), 216, 985, e)
    blit(img, text('Lõi nóng', BV_XBOLD, 44, (255, 223, 136)), 862, 1089, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
