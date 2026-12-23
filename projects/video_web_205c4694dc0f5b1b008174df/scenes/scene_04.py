from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('091524/122f44/081725', 0, 0, 1080, 1920)
        d.oval('186077', 540, 920, 830, 827, k=3, a=0.73)
        for b in range(6):
            d.line('a1e9ed', 2, (0, 750 + 180 * b), (1080, 620 + 180 * b), a=0.055)
        d.shape('b5ffff', (0, 70), (0, 550), (910, 0), (285, 0), a=0.026)
        d.shape('b5ffff', (810, 1920), (1080, 1920), (1080, 1350), a=0.038)
        up = ease(t, 0.093, 0.275)
        cut = ease(t, 0.42, 0.582)
        gather = ease(t, 0.76, 0.965)
        with d.group(510 - 1260 * cut, 745, s=1.08):
            d.oval('123349', 0, 0, 395, 390)
            d.oval('28728a', 0, 0, 387, 382)
            d.line('6aa9bd', 4, (-300, -88), (276, -88), a=0.47)
            for j in range(4):
                x = -128 + 88 * j
                h = [185, 244, 225, 166][j]
                d.line('e59269', 78, (x * 0.86, -37), (x, -h))
                d.oval('f1a575', x, -h, 39, 46)
                d.oval('ffdf91', x, -h - 6, 32, 36)
                d.oval('fff0c7', x, -h - 11, 15 + 8 * up, 20 + 8 * up)
            d.line('ec9b73', 88, (-110, 105), (-227, -32))
            d.oval('ffd891', -227, -37, 42, 46)
            d.oval('8c594c', -2, 89, 168, 177)
            d.oval('f8b27b/df8559', 0, 82, 166, 178, a=1 - 0.83 * up)
            d.oval('ffdb84', 0, 83, 122, 132, a=0.9 * (1 - up))
            d.line('dd865f', 8, (-115, 101), (-51, -35, 72, 4, 110, 28), a=1 - up)
            d.oval('0a3d51', 0, 93, 164, 181, a=0.86 * up)
        for b in range(2):
            with d.group(1530 + b * 448 - 1244 * cut, 712):
                c = 'ffb36b' if b else '75f6eb'
                d.oval('5199a5', 0, 0, 214)
                d.oval('0a2537', 0, 0, 209)
                d.oval('1e6d86', 0, -12, 190, 190, k=3)
                for j in range(19):
                    a = 2.4 * j
                    r = 166 * sqrt(j / 19)
                    x = r * cos(a) * (1 - gather) + (j % 5 - 2) * 50 * gather
                    y = r * sin(a) * (1 - gather) + (j // 5 - 1.5) * 55 * gather
                    z = (14 if b else 24) * (0.74 + 0.26 * cos(2 * a))
                    d.oval(c, x, y, z, z * 1.17, a=0.88)
                    d.oval('ffffff', x - z * 0.25, y - z * 0.26, z * 0.4, z * 0.24, a=0.62)
                d.rect('102e3d', -178, 265, 356, 33)
                d.rect(c, -178, 265, (105 if b else 312) * gather, 33)
    if t > 0.566:
        blit(img, text('Nhẵn', BV_XBOLD, 51, (135, 249, 231)), 286, 407)
        blit(img, text('Nhám', BV_XBOLD, 51, (255, 186, 113)), 734, 407)
