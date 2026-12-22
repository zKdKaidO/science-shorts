from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    p = ease(u, 13.6, 15.8)
    gx = 540 - 310 * p
    gy = 800 + 200 * p
    gs = 1 - 0.96 * p
    aB = ease(u, 4.4, 5.2) * (1 - ease(u, 12.92, 13.44))
    lB = 260 + 360 * ease(u, 7.06, 10.4)
    h = ease(u, 15.4, 21.2)
    aL = p * (1 - ease(u, 22.2, 22.9))
    fin = ease(u, 20.64, 21.2)
    ph = u * 1.9
    dirn = 1 if cos(ph - 0.7) > 0 else -1
    cx = 120 * sin(ph - 0.7)
    dx = 150 * sin(ph)
    dy = 150 + 8 * sin(u * 5.0)
    sw = tau * cycle(u, 15.0)
    sx = 320 + 560 * h
    sy = 600 - 140 * h
    ex = 180
    ey = 760
    mx = (ex + sx) / 2
    my = (ey + sy) / 2
    fr = 0.2 + 0.75 * h
    arc = [(mx + 24 * sin(tau * fr * i / 40), my - 70 - 24 * cos(tau * fr * i / 40)) for i in range(41)]
    ring = [(300 + 60 * sin(tau * i / 60), 300 - 60 * cos(tau * i / 60)) for i in range(61)]
    with vector_layer(img) as d:
        d.rect('0b1426/101c33/070b16', 0, 0, 1080, 1920)
        [d.oval('dfe6ff', i * 397 % 1080, i * 631 % 1920, 1.4 + i % 3 * 0.6, a=0.25 + 0.1 * (i % 5)) for i in range(90)]
        d.oval('ffb347', gx, gy, 520 * gs + 10, 360 * gs + 10, a=0.25 * (1 - p) + 0.05, k=3)
        d.oval('6fb6ff/2d6fb8/0b2346', ex, ey, 46, a=p, k=2)
        d.oval('05080f', ex + 16, ey + 4, 42, a=0.45 * p, k=3)
        d.line('c9a8ff', 3, (ex, ey), (sx, sy), a=0.8 * aL)
        [d.oval('efe2ff', sx + (ex - sx) * cycle(u - 0.4 * i, 1.2), sy + (ey - sy) * cycle(u - 0.4 * i, 1.2), 4, a=aL) for i in range(3)]
        with d.group(sx, sy, r=-0.15):
            d.rect('3a4a6a/16203a', -70, -12, 50, 24, a=p)
            d.rect('3a4a6a/16203a', 20, -12, 50, 24, a=p)
            [d.line('8fa8d8', 1.5, (x, -12), (x, 12), a=p) for x in (-58, -46, -34, 32, 44, 56)]
            d.rect('e8d9b0/9c8a5c', -20, -18, 40, 36, a=p)
            d.oval('ffffff', 0, 18, 5, a=p)
        d.oval('0d1a2e', mx, my - 70, 32, a=aL)
        d.line('7fd3ff', 5, *arc, a=aL)
        d.line('6a7490', 4, (150, 1000), (930, 1000), a=p)
        d.line('7fd3ff', 6, (230, 1000), (232 + 650 * h, 1000), a=p)
        d.oval('7fd3ff', 230 + 650 * h, 1000, 9, a=p * (1 - fin))
        d.rect('ffffff', 877, 955, 6, 90, a=fin)
        d.oval('FFD27A', 880, 1000, 12 * fin + 0.1, a=fin)
        d.rect('ffe1a0/FFD27A/b5852f', 110, 1180, 260, 56, a=aB, k=1)
        [d.rect('1b2233', 110 + 26 * i, 1180, 3, 56, a=aB) for i in range(1, 10)]
        d.rect('ffe1a0/FFD27A/b5852f', 110, 1300, lB, 56, a=aB, k=1)
        [d.rect('1b2233', 110 + 13 * i, 1300 + (0 if i % 2 else 28), 2, 28, a=aB) for i in range(1, 48) if 13 * i < lB - 2]
        with d.group(gx, gy, s=gs):
            d.rect('1a1f2c', -392, -222, 784, 444)
            d.rect('6e4628/a36a36/d29a52', -380, -210, 760, 300)
            d.oval('ffe2a6', -270, -150, 140, 110, a=0.55, k=3)
            d.rect('7a4a26/4a2a14', -380, 90, 760, 120)
            d.oval('ffd28a', -150, 140, 160, 22, a=0.25, k=3)
            d.shape('b8743a/7a4420', (220, 90), (220, -40), (250, -70), (380, -70), (380, 90))
            d.rect('8a5228/5e3418', 200, 10, 70, 80)
            d.oval('c9a8ff', dx, dy, 18, a=0.7, k=3)
            d.oval('ff5a8a/c9a8ff', dx, dy, 6)
            with d.group(cx, 150, s=dirn, sy=1):
                d.oval('000000', 0, 4, 80, 10, a=0.4, k=3)
                d.line('d9822f', 9, (-60, -30), (-110, -50, -96, -100))
                [d.line('c86e26', 9, (x, -12), (x + 14 * sin(u * 11 + j * 1.6), 0)) for (j, x) in enumerate((-40, -22, 24, 42))]
                d.oval('ffc070/e0802c/8a4416', 0, -38, 68, 30)
                [d.line('a85a1c', 5, (x, -64), (x - 8, -16)) for x in (-34, -14, 6, 26)]
                d.oval('ffc070/e0802c', 62, -66, 30, 26)
                d.shape('e0802c', (44, -80), (50, -104), (62, -86))
                d.shape('e0802c', (66, -88), (80, -104), (84, -80))
                d.oval('2a1a0a', 74, -70, 4)
                d.oval('f08a8a', 90, -60, 3)
            d.oval('2a2418/14110c', 300, 300, 72, k=2)
            d.line('FFD27A', 8, *ring)
            [d.line('ffe9b8', 3, (300 + 46 * sin(tau * i / 15), 300 - 46 * cos(tau * i / 15)), (300 + 54 * sin(tau * i / 15), 300 - 54 * cos(tau * i / 15))) for i in range(15)]
            d.line('fff4da', 4, (300, 300), (300 + 48 * sin(sw), 300 - 48 * cos(sw)))
            d.oval('FFD27A', 300, 300, 6)
    if aB > 0.5:
        blit(img, text('Tệp A', BV_XBOLD, 40, (232, 226, 208)), 240, 1150)
        blit(img, text('Tệp B', BV_XBOLD, 40, (232, 226, 208)), 240, 1270)
    if p < 0.05 and u < 13.48:
        blit(img, text('15 s', BV_XBOLD, 44, (255, 210, 122)), 840, 1198)
    if p > 0.8:
        blit(img, text('Taters', BV_XBOLD, 38, (255, 210, 122)), 230, 1062)
        blit(img, text('Trái Đất', BV_XBOLD, 38, (180, 215, 255)), ex, ey + 80)
        blit(img, text('Psyche', BV_XBOLD, 36, (220, 225, 240)), sx, sy - 50)
    if u > 22.12:
        blit(img, text('09/2025', BV_XBOLD, 44, (255, 210, 122)), 880, 1066)
