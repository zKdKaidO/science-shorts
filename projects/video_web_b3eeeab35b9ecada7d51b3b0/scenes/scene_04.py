from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    m = ease(u, 9.34, 10.2)
    ar = ease(u, 10.86, 11.4)
    g = 160 - 160 * ease(u, 8.12, 9.3) - 9 * ease(u, 13.0, 14.46)
    mv = 1 if 8.12 < u < 9.3 or 13.0 < u < 14.46 else 0
    vib = 0.6 * sin(u * 97) * mv
    ck = ease(u, 14.3, 14.6)
    b = ease(u, 13.0, 14.46)
    ab = ease(u, 12.08, 12.6)
    ac = ease(u, 16.1, 16.5)
    egg = ((0, 70), (31, 70, 52, 44, 52, 8), (52, -36, 29, -70, 0, -70), (-29, -70, -52, -36, -52, 8), (-52, 44, -31, 70, 0, 70))
    presses = [(540 - 240 * m, 1 - 0.38 * m, 1, 1), (780 + 60 * (1 - ar), 0.62, ar, 0)]
    with vector_layer(img) as d:
        d.rect('2a221c/15100d', 0, 0, 1080, 1920)
        d.rect('46515b/232930', 0, 0, 1080, 745, a=0.95)
        d.oval('d8e6f2', 150, 300, 520, 460, a=0.13, k=3)
        d.rect('3a434b', 0, 0, 1080, 745, a=0.25, k=4)
        d.line('8c979f', 2, (60, 0), (60, 715), a=0.3)
        d.line('8c979f', 2, (1020, 0), (1020, 715), a=0.3)
        d.rect('5a636b/2c3237', 0, 715, 1080, 34)
        d.line('b4bec6', 2, (0, 716), (1080, 716), a=0.6)
        d.rect('17120f', 0, 749, 1080, 18, a=0.6)
        d.rect('6e4d2f/3a2818', 0, 1530, 1080, 390)
        d.line('d9a86a', 3, (0, 1531), (1080, 1531), a=0.45)
        for i in range(6):
            yy = 1580 + i * 56
            d.line('2e2014', 2, (0, yy), (320, yy - 9, 690, yy + 11, 1080, yy - 3), a=0.4)
        d.oval('ffcf8a', 160, 1650, 480, 250, a=0.13, k=3)
        for (cx, s, al, hz) in presses:
            ht = 104 if hz else 140
            wd = 70 if hz else 52
            rot = pi / 2 if hz else 0
            q = (ht + min(g, 0)) / ht
            yb = -ht * q - max(g, 0) + vib + 1.5
            oy = 715 - 72 * s
            with d.group(cx, oy, s=s):
                d.oval('050607', 0, 74, 260, 16, a=0.5 * al, k=3)
                d.rect('5f6870/2b3035', -232, 22, 464, 50, a=al)
                d.rect('9aa4ac', -232, 22, 464, 4, a=0.8 * al)
                d.rect('c4cdd4/747d85/3e454c', -214, -470, 26, 492, a=al, k=1)
                d.rect('c4cdd4/747d85/3e454c', 188, -470, 26, 492, a=al, k=1)
                d.rect('6e777f/30363b', -244, -510, 488, 54, a=al)
                d.rect('c9d2d8', -244, -510, 488, 4, a=0.7 * al)
                d.oval('22272b', -201, -483, 8, 8, a=al)
                d.oval('22272b', 201, -483, 8, 8, a=al)
                d.rect('dae1e6/8e98a0/4c545b', -17, -456, 34, max(yb - 52 + 456, 2), a=al, k=1)
                d.rect('525a61/2a2f34', -62, yb - 52, 124, 30, a=al)
                d.rect('e4eaee/9ba5ad/59626a', -170, yb - 22, 340, 22, a=al)
                d.line('f6f9fb', 2, (-168, yb - 21), (168, yb - 21), a=0.55 * al)
                d.rect('e4eaee/9ba5ad/59626a', -170, 0, 340, 22, a=al)
                d.line('f6f9fb', 2, (-168, 1), (168, 1), a=0.55 * al)
                d.oval('0a0806', 0, -1, wd + 10, 6, a=0.5 * al, k=3)
                with d.group(0, 0, s=1, sy=q):
                    with d.group(0, -ht / 2, r=rot):
                        d.shape('fff6e6/ead6b6/b8956c', *egg, a=al, k=2)
                    d.oval('6b4f34', wd * 0.42, -ht * 0.42, wd * 0.42, ht * 0.36, a=0.25 * al, k=3)
                    d.oval('fffcf4', -wd * 0.4, -ht * 0.66, wd * 0.22, ht * 0.14, a=0.6 * al, k=3)
                    d.line('5a4430', 2.4, (-3, -ht + 2), (4, -ht + 11), (-2, -ht + 20), (5, -ht + 29), a=ck * al)
        d.rect('241d18/1a1511', 150, 800, 780, 410, a=0.85 * m)
        d.line('dde6ee', 2, (190, 1180), (890, 1180), a=0.6 * m)
        d.line('dde6ee', 2, (190, 840), (190, 1180), a=0.35 * m)
        for k in range(4):
            d.line('dde6ee', 1, (184, 1180 - 85 * k), (196, 1180 - 85 * k), a=0.35 * m)
        for (x, f, al, hz) in [(360, 1.0, m, 1), (720, 0.94, ar, 0)]:
            h = max(300 * f * b, 0.5)
            d.rect('f6ead2/cdb58c', x - 48, 1180 - h, 96, h, a=ab * al * (1 if b > 0.002 else 0))
            d.rect('fffaf0', x - 48, 1180 - h, 96, 3, a=ab * al * (1 if b > 0.002 else 0))
            d.oval('e9d6b6', x, 1199, 18 if hz else 12, 12 if hz else 18, a=al * 0.9)
        d.line('dde6ee', 1.5, (420, 880), (820, 880), a=0.7 * ac)
        d.line('dde6ee', 1.5, (780, 898), (820, 898), a=0.7 * ac)
        d.line('dde6ee', 2, (812, 880), (812, 898), a=0.9 * ac)
    blit(img, text('lực lúc vỏ bắt đầu nứt', BV_XBOLD, 37, (221, 230, 238)), 540, 828) if ab > 0.5 else None
