from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    enter = ease(u, 0.1, 2.8)
    f = ease(u, 8, 10.15)
    g = ease(u, 11.45, 13.12)
    x = 298 + 224 * f
    b = 1304 - 57 * f - 579 * g
    w = 241 + 76 * f
    h = 467 - 17 * f
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        d.oval('144A70', x, b - 200, w * 1.32, 480, a=0.59, k=3)
        d.oval('010713', x, b + 30, w * 0.89, 22, a=0.73, k=3)
        if g < 0.97:
            for n in range(16):
                z = 115 + 53 * n
                d.line('8CCEDD', 3, (z, b), (z + 30, b), a=0.44 * (1 - g))
                d.line('8CCEDD', 3, (z, b - h), (z + 30, b - h), a=0.44 * (1 - g))
        if f < 1:
            r = 298 + 445 * enter + 640 * f
            d.oval('010713', r, b + 30, w * 0.89, 22, a=0.65, k=3)
            d.rect('42CBF4/1896C4/0D5383', r - w / 2, b - h, w, h)
            for n in range(20):
                z = b - 18 - (u * 28 + n * 107) % 414
                d.oval('C8F6FF', r + 93 * cos(n + u * 0.32), z, 2 + n % 5, a=0.4)
            d.line('97DCFA', 6, (r - w / 2, b - h - 36), (r - w / 2, b), (r + w / 2, b), (r + w / 2, b - h - 36))
            d.line('CAF8FF', 7, (r - w / 2, b - h), (r + w / 2, b - h))
            d.rect('D6FFFF', r - w / 2 + 15, b - h + 8, 12, h - 14, a=0.25)
        d.rect('9DBDCF/FCFDF8/96B0BE', x - w / 2, b - h, w, h, k=1)
        d.rect('FCFEFF', x - w / 2 + 13, b - h, 9, h, a=0.58)
        d.line('FFFFFF', 5, (x - w / 2, b - h), (x + w / 2, b - h))
        for n in range(1, 10):
            a = ease(u, 13.25 + n * 0.275, 13.7 + n * 0.275)
            v = b - n * h / 10
            d.line('203853', 5, (x - w / 2, v), (x - w / 2 + w * a, v), a=a)
            d.line('FFCD64', 5, (x + w / 2 + 14, v), (x + w / 2 + 39, v), a=a)
        if u > 16.1:
            l = ease(u, 16.1, 16.85)
            d.line('FFCD64', 5, (x + w / 2 + 15, b), (x + w / 2 + 40, b), (x + w / 2 + 40, b - h * l), (x + w / 2 + 15, b - h * l), a=l)
    if 2.8 < u < 8.0:
        blit(img, text('Vật liệu', BV_XBOLD, 48, (242, 246, 250)), 298, 718)
        blit(img, text('Nước', BV_XBOLD, 48, (119, 223, 255)), 743, 718)
    if 5.55 < u < 8.0:
        blit(img, text('9 phần', BV_XBOLD, 58, (251, 211, 123)), 298, 1414)
        blit(img, text('10 phần', BV_XBOLD, 58, (251, 211, 123)), 743, 1414)
    if u > 16.9:
        blit(img, text('?', BV_XBOLD, 90, (255, 207, 91)), 806, 453)
