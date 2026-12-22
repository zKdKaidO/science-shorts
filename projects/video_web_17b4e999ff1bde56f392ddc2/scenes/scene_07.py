from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0e0916/331b29/0c0e1b', 0, 0, 1080, 1920)
        z = 6.14
        e = ease(u, z, z + 0.78)
        f = ease(t, 0.63, 0.9)
        d.oval('d75a1c', 520, 1104, 744, 438, k=3, a=0.35)
        for j in range(22):
            d.oval('ffb660', j * 287 % 1080, 1290 - (j * 83 + 43 * u) % 753, 3 + j % 7, k=3, a=0.29)
        d.rect('ffc780/964b36/281321', 0, 1133, 1080, 84)
        d.line('fff9b6', 4, (0, 1133), (1080, 1133))
        d.oval('ffae55', 540, 1133, 530, 42, k=3, a=0.45)
        v = ease(t, 0.28, 0.95)
        xx = 764
        b = ease(v, 0.12, 0.27)
        w = min(1, max(0, (v - 0.26) / 0.66))
        air = 4 * w * (1 - w)
        with d.group(xx, 1016 - 344 * air - 40 * b, r=6.28 * w, s=0.95):
            d.shape('fff9a3/ffb226/b95313', (-112, 35), (-178, -75, -53, -183, 78, -102), (181, -50, 116, 84, 0, 123), (-61, 73, -95, 71, -112, 35))
            d.shape('ffc137/ab4607', (0, 123), (-26, 66, -70, -9, -58, -69), (-34, -47, 32, 26, 0, 123), a=0.73)
            d.line('fff5bf', 12, (-101, -26), (-88, -79, -35, -100, -13, -96), a=0.81)
            d.line('973014', 4, (15, 108), (97, 25, 103, -23, 81, -73), a=0.56)
            d.oval('ffd68f', 2, 109, 23, 14)
            if b > 0.005:
                with d.group(0, 0, s=b):
                    for i in range(13):
                        a = i * 2.42
                        xx = (48 + i * 6) * cos(a)
                        yy = (55 + 4 * i) * sin(a)
                        d.oval('fffcea/ffe6ae/b67036', xx, yy, 72 + 13 * sin(i * 98), 65)
                        d.oval('fffff7', xx - 14, yy - 22, 43, 24, k=3, a=0.95)
        x = 275
        y = 1130 - air * 207
        bent = 1 - air
        d.line('ffd396', 28, (x, y - 310 + 86 * bent), (x, y - 246 + 86 * bent))
        d.oval('ffcc83', x, y - 310 + 86 * bent, 47)
        d.oval('e4e4ed', x - 12, y - 155 + 77 * bent, 34, 21)
        d.line('ea824b', 70, (x, y - 255 + 87 * bent), (x - 12, y - 155 + 77 * bent))
        for h in [-1, 1]:
            d.line('ffcf91', 25, (x, y - 239 + 88 * bent), (x + h * 65, y - 295 + 156 * bent), (x + h * 109, y - 339 + 172 * bent))
            d.oval('ffcf91', x + h * 109, y - 339 + 172 * bent, 16)
            d.line('e4e4ed', 38, (x - 12, y - 155 + 77 * bent), (x + h * (32 + 42 * bent), y - 82 + 19 * bent), (x + h * 49, y - 15))
            d.line('ff883d', 20, (x + h * 49, y - 13), (x + h * 91, y - 13))
    blit(img, text('Mô phỏng chậm', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
