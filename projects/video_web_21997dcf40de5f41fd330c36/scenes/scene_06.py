from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    pan = ease(u, 9.04, 10.1)
    water = 805 - pan * 286
    cover = ease(u, 7, 10.26)
    rise = 68 - 29 * ease(u, 8.54, 12.16) + 3 * sin(5 * u) * (1 - ease(u, 12, 14))
    xx = 508 - 174 * pan
    w = 368
    th = 680
    top = water - rise
    sn = 92 * cover
    with vector_layer(img) as d:
        d.rect('081827/101F33/081422', 0, 0, 1080, 1920)
        d.oval('177391', 645, 770, 780, 940, a=0.23, k=3)
        for j in range(17):
            d.line('5893BA', 1, (0, 80 + j * 110), (1080, 80 + j * 110), a=0.09)
            d.line('5893BA', 1, (j * 110 - 10, 0), (j * 110 - 10, 1920), a=0.08)
        d.oval('266881', 425, water, 640, 292, a=0.26, k=3)
        d.rect('117897/104765/092337', 0, water, 1080, 1920 - water)
        for n in range(15):
            ln = water + 39 + n * 60
            px = 52 + (n * 283 + u * 6) % 901
            d.line('6ECCEA', 2, (px - 81, ln), (px + 73, ln + 8), a=0.16)
        if u > 6.0 and u < 10.4:
            for n in range(120):
                b = (u - 6 - n % 25 * 0.109) / 1.59
                if 0 < b < 1:
                    v = xx + 15 + n * 0.641 % 1 * (w - 30)
                    d.oval('FBFCFF', v + 14 * sin(7 * b + n), top - sn - 388 * (1 - b * b), 4 + n % 3, a=ease(b, 0, 0.17))
        d.shape('EEF7F8/9CD9ED/3B82A7', (xx, top), (xx + w, top), (xx + w - 4, top + th * 0.76), (xx + w - 17, top + th), (xx + 15, top + th), (xx, top + th * 0.9))
        d.shape('4B94B7/255879', (xx + w * 0.65, top + th * 0.16), (xx + w, top + th * 0.46), (xx + w - 17, top + th), (xx + w * 0.32, top + th), (xx + w * 0.76, top + th * 0.78), a=0.52)
        d.shape('F0FDFF/7FCEE9', (xx, top + th * 0.12), (xx + w * 0.35, top + th * 0.24), (xx + w * 0.15, top + th * 0.54), (xx + 15, top + th), a=0.5)
        d.shape('C5F7FF/84C5DC', (xx + w * 0.53, top), (xx + w * 0.89, top), (xx + w * 0.45, top + th * 0.41), (xx + w * 0.21, top + th * 0.37), a=0.54)
        for n in range(38):
            px = xx + w * (0.09 + 0.82 * (n * 0.713 % 1))
            py = top + th * (0.08 + 0.84 * (n * 0.39173 % 1))
            d.oval('E3F7FF', px, py, 2 + n % 3, 2 + 2 * (n % 3), a=0.3)
        d.line('DDFBFF', 5, (xx, top), (xx + w, top))
        d.line('FFFFFF', 3, (xx + 30, top + 2), (xx + 52, top + th * 0.11), (xx + 43, top + th * 0.18), (xx + 78, top + th * 0.21), a=0.57)
        if sn > 0.01:
            d.rect('FFFFFF/F8FCFF/DEEDFF', xx, top - sn, w, sn)
            for n in range(9):
                d.oval('FFFFFF', xx + w * (n + 0.5) / 9, top - sn, w / 18 + 2, min(8, sn * 0.2))
        d.rect('21618A', 0, water, 1080, 1920 - water, a=0.21)
        d.line('6DE5FC', 5, (0, water), (1080, water))
        d.line('DAF8FF', 3, (xx, top), (xx + w, top))
        g = ease(u, 0.26, 1.78)
        if u < 7.4:
            d.line('FFE19C', 4, (xx + 20, top), (xx - 164 * g, top))
            d.line('FFE19C', 5, (xx - 92, water), (xx - 92, water - rise * g))
            for sign in [-1, 1]:
                d.line('FFDE86', 5, (xx - 92 + sign * 10, top + 16), (xx - 92, top), a=g)
                d.line('FFDE86', 5, (xx - 92 + sign * 10, water - 16), (xx - 92, water), a=g)
        if u > 10:
            d.oval('082137', 492, 845, 1550, 392, a=0.88 * pan, k=3)
            for n in range(4):
                d.shape('FCBE6B', (xx + 56 + n * 84, top - sn - 29), (xx + 45 + n * 84, top - sn - 45), (xx + 67 + n * 84, top - sn - 45), a=1 - ease(u, 12, 14))
            d.line('F7FCFF', 3, (xx + 10, top - sn), (xx - 87, top - sn), (xx - 120, top - sn - 35), a=pan)
            d.line('95F3FF', 3, (xx + w - 6, top), (xx + w + 93, top), (xx + w + 115, top - 26), a=pan)
        if u > 13.86:
            a = ease(u, 13.86, 15.56)
            tx = xx + 0.59 * w
            vy = 28 + (top - sn - 28) * a
            d.line('88F497', 5, (tx, 0), (tx, vy))
            d.oval('7FFF79', tx, vy, 57, 47, a=0.69, k=3)
            d.oval('DAFF92', tx, vy, 9)
            b = ease(u, 15.55, 16.84)
            d.line('E2FFBF', 4, (tx, vy), (tx + 36 * b, vy - 383 * b))
            d.oval('BDFDAC', tx, top - sn, 45, 8, k=3, a=b)
    if 1.1 < u < 6.07:
        blit(img, text('Phần nổi', BV_XBOLD, 43, (255, 220, 140)), 267, top - 47)
        blit(img, text('Mực nước', BV_XBOLD, 38, (141, 238, 255)), 260, water + 49)
    if u > 10.04:
        blit(img, text('Mặt tuyết', BV_XBOLD, 40, (255, 252, 245)), 220, top - sn - 72)
        blit(img, text('Mặt băng', BV_XBOLD, 39, (143, 228, 255)), 831, top - 73)
