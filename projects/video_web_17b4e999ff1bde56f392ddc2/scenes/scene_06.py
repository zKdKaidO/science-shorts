from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0e0916/331b29/0c0e1b', 0, 0, 1080, 1920)
        z = 4.38
        e = ease(u, z, z + 0.78)
        f = ease(t, 0.63, 0.9)
        d.oval('d75a1c', 520, 1104, 744, 438, k=3, a=0.35)
        for j in range(22):
            d.oval('ffb660', j * 287 % 1080, 1290 - (j * 83 + 43 * u) % 753, 3 + j % 7, k=3, a=0.29)
        d.rect('ffc780/964b36/281321', 0, 1133, 1080, 84)
        d.line('fff9b6', 4, (0, 1133), (1080, 1133))
        d.oval('ffae55', 540, 1133, 530, 42, k=3, a=0.45)
        rise = 135 * ease(t, 0.5, 0.82)
        with d.group(540, 985 - rise, s=1.2):
            d.shape('fff9a3/ffb226/b95313', (-112, 35), (-178, -75, -53, -183, 78, -102), (181, -50, 116, 84, 0, 123), (-61, 73, -95, 71, -112, 35))
            d.shape('ffc137/ab4607', (0, 123), (-26, 66, -70, -9, -58, -69), (-34, -47, 32, 26, 0, 123), a=0.73)
            d.line('fff5bf', 12, (-101, -26), (-88, -79, -35, -100, -13, -96), a=0.81)
            d.line('973014', 4, (15, 108), (97, 25, 103, -23, 81, -73), a=0.56)
            d.oval('ffd68f', 2, 109, 23, 14)
            d.line('a03816', 8, (-64, 63), (-19, 41), (-30, 88), (0, 104), a=e)
            d.oval('fffdf1/fff6cc/c88440', -41, 79 + rise * 0.416, 73 * e + 1, 42 * e + 1 + rise * 0.416, a=e)
            for i in range(8):
                d.oval('fff9d3', i * 39 % 78 - 87, 90 + rise * i / 10, 17, 20, k=3, a=e)
    blit(img, text('Tinh bột', BV_XBOLD, 48, (255, 220, 154)), 815, 1000, e)
    blit(img, text('Mô phỏng chậm', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
