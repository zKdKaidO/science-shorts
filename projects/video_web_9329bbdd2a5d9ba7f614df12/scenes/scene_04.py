from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 5.4
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        v = ease(u, z + 0.84, z + 3.18)
        d.rect('aaa79d/757680', 0, 684, 1080, 539)
        d.rect('68e4ee/16629a', 0, 900 - 143 * e, 1080, 287 + 143 * e)
        d.rect('e2d9cf/8a837d', 0, 655, 181, 555, k=1)
        for i in range(14):
            d.rect('552d28', 12, 709 + 31 * i, 63 if i % 2 else 94, 6)
        for j in range(3):
            x = 269 + 323 * j
            d.line('f8f3e5', 6, (x, 867), (x, 1064))
        x = 269 + 646 * v
        with d.group(x, 911 - 108 * e, r=0.26 * sin(5 * u)):
            d.shape('fff39b/dc981c', (-75, 0), (0, -91, 79, 0), (11, 83, -75, 0))
            d.line('995723', 5, (-82, 0), (54, 0))
    blit(img, text('0', BV_XBOLD, 45, (255, 244, 221)), 269, 1118, 1)
    blit(img, text('1 m', BV_XBOLD, 44, (255, 244, 221)), 592, 1118, 1)
    blit(img, text('2 m', BV_XBOLD, 44, (255, 244, 221)), 915, 1118, 1)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
