from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    wl = ease(u, 12.2, 12.65) * (1 - ease(u, 13.95, 14.7))
    lev = 1 - 0.85 * ease(u, 12.75, 13.9)
    tip = ease(u, 12.62, 12.96)
    tail = ease(u, 13.5, 13.95)
    sp = ease(u, 12.96, 13.45)
    wet = ease(u, 12.96, 13.7)
    react = ease(u, 13.3, 15.3)
    swell = 1 + 0.22 * ease(u, 13.0, 14.0)
    heat = ease(u, 12.96, 13.5) * (1 - ease(u, 14.6, 15.8))
    steam = ease(u, 12.98, 13.4) * (1 - ease(u, 15.6, 16.5))
    mv = ease(u, 15.7, 16.6)
    tl = ease(u, 16.45, 16.95)
    flow = ease(u, 16.75, 17.1) * (1 - ease(u, 17.95, 18.3))
    dump = ease(u, 16.85, 18.2)
    lx = 330 + 170 * mv
    ly = 880 + 80 * mv
    ang = 0.535 * mv
    sq = 1 - 0.22 * tl
    wx = 170 + 45 * wl
    wy = 1130 - 55 * wl
    px0 = 262
    py0 = 996
    tb = 1 - ease(u, 9.35, 9.75)
    bb = ease(u, 9.3, 9.6)
    fb = ease(u, 14.9, 15.25)
    sw = swell * (1 - 0.5 * react)
    lumps = [(cos(i * 2.39996) * (12 + i * 6.2), sin(i * 2.39996) * (12 + i * 6.2) * 0.92, 15 + i * 7 % 11) for i in range(15)]
    cols = ['958d80/6f675c', 'a89f91/7b7266', '7d756b/57514a', '9d9180/6d6455']
    ash = [(750 + (178 + 12 * sin(j * 3.1) + 8 * cos(j * 5.3)) * cos(j * tau / 24), 1095 + (122 + 10 * sin(j * 2.7 + 1)) * sin(j * tau / 24)) for j in range(24)]
    with vector_layer(img) as d:
        d.rect('a39a8e/8f857a/6c635a', 0, 0, 1080, 1920)
        d.oval('f2d6a0', 140, 220, 950, 900, a=0.3, k=3)
        for i in range(8):
            yy = 70 + i * 262
            d.line('5d554c', 4, (0, yy), (540, yy + 6), (1080, yy - 4), a=0.3)
            for j in range(4):
                xx = 60 + j * 300 + i % 2 * 150
                d.line('5d554c', 4, (xx, yy + 4), (xx + 5, yy + 262), a=0.24)
        d.rect('b0a698/6e655b', 0, 0, 1080, 1920, a=0.2, k=4)
        d.oval('1a1612', 750, 781, 175, 135, a=0.5, k=3)
        for i in range(25, -1, -1):
            rr = 8 + i * 4.6
            gx = 736 + cos(i * 2.39996) * rr * 1.15
            gy = 763 + sin(i * 2.39996) * rr * 0.85
            sz = 22 + i * 11 % 17
            pts = [(gx + sz * cos(j * tau / 5 + i * 0.9) * (0.75 + 0.25 * sin(j * 2.7 + i)), gy + sz * 0.8 * sin(j * tau / 5 + i * 0.9) * (0.75 + 0.25 * cos(j * 1.9 + i))) for j in range(5)]
            d.shape('2b2621', *[(x + 5, y + 6) for (x, y) in pts], a=0.5)
            d.shape(cols[i % 4], *pts)
            d.oval('d8d0c2', gx - sz * 0.3, gy - sz * 0.3, sz * 0.5, a=0.25, k=3)
        d.oval('1a1612', 780, 1130, 205, 145, a=0.5, k=3)
        d.shape('b4b0a8/8c8881/5e5a54', *ash, k=2)
        d.oval('cfcbc3', 705, 1055, 120, 80, a=0.38, k=3)
        d.shape('a19c94/6a6660', *ash, a=0.45, k=4)
        for i in range(18):
            d.oval('5a5650', 750 + cos(i * 2.2) * (30 + i * 7), 1095 + sin(i * 2.2) * (22 + i * 5), 3 + i % 3, a=0.5)
        if dump > 0:
            d.oval('f7f4ed/e6e1d7/bfb9ad', 735, 1085, 12 + 88 * dump, 10 + 66 * dump, a=min(1, dump * 4), k=2)
            d.oval('ffffff/d3cdc1', 735, 1085, 12 + 88 * dump, 10 + 66 * dump, a=0.3 * min(1, dump * 4), k=4)
        d.oval('1a1612', wx + 12, wy + 14, 104, 100, a=0.5, k=3)
        with d.group(wx, wy, r=-1.04 * wl, s=1 - 0.18 * wl, sy=1):
            d.oval('c3bcb0/948d82/5f594f', 0, 0, 92, k=2)
            d.oval('4e483f/3c372f', 0, 0, 79)
            d.oval('86aabb/5f8798/3f6374', 22 * wl, 0, 74 * (0.35 + 0.65 * lev), a=0.95, k=2)
            d.oval('e6f3f7', -18 + 22 * wl, -24, 22 * lev + 6, 10, a=0.35 * lev + 0.1, k=3)
        d.oval('1a1612', lx + 16, ly + 20, 168, 160, a=0.55, k=3)
        with d.group(lx, ly, r=ang, s=sq, sy=1):
            d.oval('c8c1b4/9a9387/625c53', 0, 0, 150, k=2)
            d.oval('ddd7cb', -45, -55, 90, 45, a=0.25, k=3)
            d.oval('514b42/3b362f', 0, 0, 130)
            if react < 1:
                for (i, (x, y, s)) in enumerate(lumps):
                    pts = [(x + s * sw * cos(j * 1.2566 + i) * (0.78 + 0.22 * sin(j * 2.3 + i * 1.7)), y + s * sw * sin(j * 1.2566 + i) * (0.78 + 0.22 * cos(j * 1.9 + i))) for j in range(5)]
                    d.shape('2a251f', *[(px + 4, py + 5) for (px, py) in pts], a=0.45 * (1 - react))
                    d.shape('f5f3ee/dcd8cf/a8a296', *pts, a=1 - react)
            d.oval('6f6a62/8e887d', -30, 25, 20 + 70 * wet, 18 + 60 * wet, a=0.6 * wet * (1 - react), k=2)
            d.oval('ff8a2a/ff6a1a', -10, 10, 112, 104, a=0.45 * heat, k=3)
            if react > 0:
                pw = 1 - 0.6 * dump
                d.oval('f7f5ef/ebe7de/cfc9bd', 34 * tl, 0, 124 * pw, 118 * pw, a=react, k=2)
                d.oval('ffffff/d6d0c4', 34 * tl, 0, 124 * pw, 118 * pw, a=0.35 * react, k=4)
        if u > 12.6 and u < 14.0 and (tip > tail + 0.01):
            sx = px0 + (300 - px0) * tail
            sy = py0 + (905 - py0) * tail
            ex = px0 + (300 - px0) * tip
            ey = py0 + (905 - py0) * tip
            d.line('bcd8e4', 11, (sx, sy), (ex, ey), a=0.85)
            d.line('f4fbfd', 3, (sx - 2, sy), (ex - 2, ey), a=0.6)
        if sp > 0 and sp < 1:
            d.oval('e8f3f6', 300, 905, 14 + 50 * sp, 12 + 40 * sp, a=0.6 * (1 - sp), k=3)
        if steam > 0:
            for i in range(9):
                ph = cycle(u + i * 0.41, 1.7)
                ox = cos(i * 2.1) * 60 + 18 * sin(u * 1.3 + i)
                oy = sin(i * 2.1) * 35 - 45 * ph
                rs = 20 + 40 * ph
                d.oval('fbfaf6/eeeae2', 330 + ox, 880 + oy, rs, rs * 0.85, a=steam * 0.42 * sin(pi * ph), k=3)
        if flow > 0:
            lipx = lx + cos(ang) * 138 * sq
            lipy = ly + sin(ang) * 138 * sq
            d.line('f4f1ea', 24, (lipx, lipy), (735, 1085), a=0.75 * flow)
            d.oval('f7f5f0', 735, 1085, 70, 52, a=0.45 * flow, k=3)
            d.oval('f7f5f0', (lipx + 735) / 2, (lipy + 1085) / 2, 40, a=0.3 * flow, k=3)
        d.oval('1c1814', 515, 440, 540, 200, a=0.45 * max(tb, 0.9 * fb), k=3)
        d.oval('1c1814', 515, 1343, 540, 190, a=0.45 * bb, k=3)
        for (xx, yy, rad, at) in [(330, 880, 167, 3.18), (750, 1095, 191, 4.31), (736, 763, 142, 5.48)]:
            h = ease(u, at, at + 0.25) * (1 - ease(u, at + 0.7, at + 1.22))
            if h > 0:
                d.oval('FFE8A1', xx, yy, rad * 1.46, rad * 1.32, a=0.29 * h, k=3)
                for side in [-1, 1]:
                    d.line('FFF4BE', 7, (xx + side * (rad + 26), yy - 19), (xx + side * (rad - 3), yy), (xx + side * (rad + 26), yy + 19), a=h)
        if 12.15 < u < 17.9:
            top = ease(u, 12.15, 12.56)
            d.oval('251A13', 396, 463, 556, 195, a=0.82 * top, k=3)
            if u > 13.05:
                q = ease(u, 13.05, 13.59) * (1 - ease(u, 16.2, 16.8))
                d.line('FFD39A', 6, (358, 533), (358, 605), (lx, ly - 157), a=q)
                d.oval('FFCF72', lx, ly - 157, 9, a=q)
    if 13.19 < u < 16.45:
        blit(img, text('Nhiệt tỏa trong thau', BV_XBOLD, 54, (255, 222, 148)), 411, 451)
    if 16.54 < u < 17.95:
        blit(img, text('Vôi đã tôi', BV_XBOLD, 54, (255, 243, 213)), 390, 455)
