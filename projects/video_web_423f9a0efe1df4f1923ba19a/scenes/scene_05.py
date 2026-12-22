from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071f27/295343/071a26', 0, 0, 1080, 1920)
        z = 1.36
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(88):
            d.oval('b5de80', j * 783 % 1170, 574 + j * 281 % 751, 12 + j % 16, 12, k=3, a=0.16 * (1 + 0.3 * sin(u + j)))
        with d.group(0, 44, s=1, sy=0.91):
            v = ease(t, 0.06, 0.94)
            for j in range(4):
                x = 622 + 198 * v - 55 * j
                d.line(['8d8151', 'd5ae69', 'e6cd86', '5ab3b6'][j], 231 - j * 12, (134, 1266), (160, 917, x, 1218, x, 906), (x, 715, 222, 854, 134, 594))
            for j in range(5):
                x = 344 + 28 * j
                d.line('f8e7ad', 17, (x - 80, 814), (x + 87, 874, x + 51, 1005, x - 56, 1041), a=ease(v, j * 0.2, j * 0.2 + 0.19) * 1)
            x = 646 + 194 * v
            d.line('4a9aa7', 90, (1012, 580), (934, 913), (986, 1294))
            d.line('ffde74', 7, (x, 928), (896, 928))
            for xx in [x, 896]:
                d.line('ffde74', 5, (xx, 895), (xx, 961))
            d.rect('102827', 711, 1077, 230, 88, a=f * 0.9)
            d.rect('102827', 152, 836, 230, 88, a=e * 0.9)
    blit(img, text('Bãi bồi', BV_XBOLD, 52, (255, 220, 140)), 267, 844.8000000000001, e)
    blit(img, text('Cổ hẹp', BV_XBOLD, 42, (255, 241, 184)), 826, 1064.1100000000001, f)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
