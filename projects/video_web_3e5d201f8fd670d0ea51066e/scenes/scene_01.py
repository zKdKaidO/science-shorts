from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('072932/115c5b/032334', 0, 0, 1080, 1920)
        z = 7.46
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(15):
            d.line('59a590', 2, (0, 584 + j * 49), (1080, 584 + j * 49), a=0.19)
        d.rect('ffd765/ffbf46', 128, 660, 826, 450)
        for i in range(10):
            for h in [125, 958]:
                d.oval('124647', h, 682 + 45 * i, 15)
        for i in range(17):
            d.rect('b25f26', 196 + 42 * i, 803, 19, 4)
        for i in range(3):
            with d.group(326 + 211 * i, 1185, r=0.05 - 0.09 * i):
                d.rect('ffe5b4/c47942', -79, -45, 158, 90)
                d.rect('fdf2da', -12, -45, 24, 90)
    blit(img, text('GIẢI NHẤT', BV_XBOLD, 58, (80, 36, 26)), 540, 732, 1)
    blit(img, text('10 vé', BV_XBOLD, 150, (25, 21, 27)), 540, 942, 1 - ease(u, z - 0.25, z))
    blit(img, text('100 vé', BV_XBOLD, 150, (25, 21, 27)), 540, 942, ease(u, z, z + 0.26))
    blit(img, text('Câu đố · mẫu minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
