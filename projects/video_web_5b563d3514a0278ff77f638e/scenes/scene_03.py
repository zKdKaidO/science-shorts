from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        if u < 5.9:
            d.rect('75928E/36FF8B', 154, 1012, 772, 17, k=1)
            f = ease(u, 3.64, 5.13)
            d.oval('FFF4DE', 324 + 602 * f, 1020, 44)
            d.oval('64EB86', 540, 844, 431, 328, k=3, a=0.26 + 0.74 * f)
            d.rect('51FD89', 288, 746, 504, 155, a=0.34 + 0.66 * f)
        elif u < 11.52:
            d.oval('E9F2F1/8888A0', 617, 1063, 317, 312)
            d.oval('F19B70/85314C', 626, 1061, 286, 292)
            d.oval('4B2856/18102A', 616, 1060, 264, 270)
            d.oval('9EEFFF', 359, 1061, 73, 194, a=0.83)
            d.oval('21406E', 329, 1060, 36, 146)
            d.oval('FCFFF7', 436, 1061, 48, 139)
            d.shape('AEFAE3', (0, 929), (333, 1028), (890, 1060), (333, 1098), (0, 1168), a=0.39)
            d.oval('FBE990', 881, 1060, 136, 136, k=3, a=ease(u, 7.92, 9.16))
        else:
            for i in range(3):
                col = ['7EA1FF', '4BDBB5', 'FF9374'][i]
                lit = 0.62 + 0.31 * sin(u * 2 + i)
                with d.group(259 + 281 * i, 999, s=1.3):
                    d.line('F2C9B0', 14, (0, -172), (0, -77))
                    d.oval('FFCEB0/915B61', 0, -76, 39, 57)
                    d.oval('583857', 0, -74, 21, 28)
                    d.rect('CC957D', -26, -32, 52, 42)
                    d.shape('F7CDC1/985E75', (-47, 3), (-21, -31, 21, -31, 47, 3), (53, 64), (-53, 64))
                    d.shape(col, (-48, 58), (46, 58), (19, 201), (-19, 201))
                    for j in range(12):
                        d.line('120E29', 3, (-41 + 2 * j, 75 + 10 * j), (41 - 2 * j, 75 + 10 * j), a=0.69)
                    d.oval(col, 0, 99, 122, 180, k=3, a=lit)
    if u >= 11.52:
        for i in range(3):
            blit(img, text(['S', 'M', 'L'][i], BV_XBOLD, 52, (250, 248, 232)), 259 + 281 * i, 1324)
