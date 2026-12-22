from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    so = '0123456789'
    cam = 100.0 * ease(u, 16.7, 19.0)
    y0 = 1060.0
    kk = 12.0
    yn = y0 - kk * 32.7
    r1 = min(1.0, max(0.0, (u - 1.18) / 1.5))
    r2 = min(1.0, max(0.0, (u - 4.9) / 0.78))
    hit1 = max(0.0, 1.0 - (u - 2.68) * 5.0) if u >= 2.68 else 0.0
    hit2 = max(0.0, 1.0 - (u - 5.68) * 5.0) if u >= 5.68 else 0.0
    if u < 3.7:
        lv0 = 32.7 * r1 ** 1.35
        hh = hit1
        th = u - 2.68
    elif u < 4.9:
        lv0 = 32.7 * (1.0 - ease(u, 3.7, 4.55))
        hh = 0.0
        th = 0.0
    else:
        lv0 = 32.7 * r2 ** 1.35
        hh = hit2
        th = u - 5.68
    lv = max(0.0, lv0 - 0.3 * hh * abs(sin(50.0 * th)))
    top = y0 - kk * lv
    on = u >= 1.18
    n = min(327, max(0, int(round(lv0 * 10.0))))
    s = (so[n // 100] if n >= 100 else '') + so[n // 10 % 10] + ',' + so[n % 10]
    rw = ease(u, 3.62, 3.8) * (1.0 - ease(u, 4.55, 4.8))
    g2 = ease(u, 4.85, 5.0) * (1.0 - ease(u, 7.2, 8.0))
    fl = max(0.0, 1.0 - abs(u - 5.72) * 3.0)
    fl1 = max(0.0, 1.0 - abs(u - 2.72) * 3.0)
    hl = ease(u, 7.86, 8.0) * (1.0 - ease(u, 9.6, 10.1))
    a1 = ease(u, 2.68, 2.9)
    a2 = ease(u, 5.68, 5.9)
    a3 = ease(u, 11.48, 11.9)
    sk = ease(u, 12.0, 12.4)
    with vector_layer(img) as d:
        d.rect('03060a/061420/0a1f2c', 0, 0, 1080, 1920)
        with d.group(0, cam):
            d.oval('0e3a52/061722/02070b', 1000, 230, 205, k=2)
            for i in range(18):
                px = 820.0 + i * 73 % 360
                py = 30.0 + (i * 151 + u * (14 + 6 * (i % 3))) % 420
                if (px - 1000.0) ** 2 + (py - 230.0) ** 2 < 190.0 ** 2:
                    d.oval('a9d8ea', px, py, 1.5 + i % 3, a=0.3)
            d.oval('4fa0c8', 950, 180, 120, 70, a=0.06, k=3)
            d.line('5d6a74', 16, *[(1000 + 222 * cos(i * tau / 48), 230 + 222 * sin(i * tau / 48)) for i in range(49)], a=0.8)
            d.line('a8b4bc', 3, *[(1000 + 212 * cos(pi + i * pi / 36), 230 + 212 * sin(pi + i * pi / 36)) for i in range(19)], a=0.5)
            d.oval('ffb547', 305, 690, 280, 170, a=0.08, k=3)
            d.rect('2a323a/161c22', 520, 150, 270, 985, k=1)
            d.rect('4a5560', 520, 150, 4, 985, a=0.7)
            for (sx, sy) in ((536, 168), (774, 168), (536, 1116), (774, 1116)):
                d.oval('7d8890/2a3138', sx, sy, 6, k=2)
            d.rect('05090d/0d151c/05090d', 598, 160, 84, 910, k=1)
            d.oval('2a1a0a/0d151c', 640, 1082, 52, k=2)
            if g2 > 0.0:
                d.rect('ffb547', 606, yn, 68, y0 - yn, a=0.22 * g2)
                d.line('ffd27a', 2, (606, yn), (674, yn), (674, y0), a=0.5 * g2)
            d.oval('ffc463/c4791f/6a3a10', 640, 1082, 44, k=2)
            if lv > 0.01:
                d.rect('a8601a/ffc463/c4791f', 606, top, 68, y0 - top + 10, k=1)
                d.rect('fff3d6', 620, top, 6, y0 - top, a=0.5)
                d.oval('ffd27a', 640, top, 48, 10, a=0.6, k=3)
            d.oval('fff3d6', 628, 1070, 10, 7, a=0.6)
            for i in range(33):
                yy = y0 - kk * i
                w = 22 if i % 10 == 0 else 14 if i % 5 == 0 else 8
                d.line('c9d2d8', 2.5 if i % 10 == 0 else 1.5, (596 - w, yy), (596, yy), a=0.8)
            d.line('ffb547', 3, (586, yn), (700, yn), a=0.75 * a1)
            d.shape('ffb547', (690, yn), (714, yn - 13), (714, yn + 13), a=a1)
            d.oval('ffd27a', 640, yn, 130, 40, a=0.6 * max(fl, fl1), k=3)
            d.rect('020406/0a1016', 590, 150, 200, yn - 156, k=0)
            for i in range(20):
                yy = 160.0 + i * 25.0
                d.line('16202a', 2, (594, yy), (786, yy), a=0.8)
            d.rect('020406', 590, yn - 6, 200, 6, a=0.6)
            d.line('3a2a14', 2, (590, yn - 6), (790, yn - 6))
            d.rect('1a2026/0e1317', 110, 590, 390, 200, k=0)
            d.rect('140b03/080503', 130, 610, 350, 160, k=0)
            d.oval('ffb547', 300, 690, 170, 60, a=0.12 if on else 0.0, k=3)
            if rw > 0.0:
                ab = rw * (0.5 + 0.5 * abs(sin(u * 12.0)))
                d.shape('ffb547', (470, 622), (452, 632), (470, 642), a=ab)
                d.shape('ffb547', (452, 622), (434, 632), (452, 642), a=ab)
                d.line('ffb547', 2, (140, 760), (470, 760), a=0.3 * rw)
            for (yy, aa) in zip((850.0, 930.0, 1010.0), (a1, a2, a3)):
                d.rect('161d23/0d1216', 110, yy - 34, 390, 68, a=aa, k=0)
                d.rect('6f7a82' if yy > 1000.0 else 'ffb547', 110, yy - 34, 5, 68, a=aa * 0.8)
            d.line('8a949b', 3, (130, 1010), (480, 1010), a=0.7 * sk)
            d.line('ffb547', 4, (352, 626), (424, 626), (424, 754), (352, 754), (352, 626), a=hl)
            for yy in (850.0, 930.0):
                d.line('ffb547', 3, (420, yy - 28), (466, yy - 28), (466, yy + 28), (420, yy + 28), (420, yy - 28), a=hl)
    c = int(cam)
    blit(img, text('88,8', BV_XBOLD, 112, (46, 28, 10)), 305, 690 + c)
    if on:
        blit(img, text(s, BV_XBOLD, 112, (255, 181, 71)), 305, 690 + c)
    for v in (0, 10, 20, 30):
        blit(img, text('0' if v == 0 else so[v // 10] + '0', BV_XBOLD, 30, (170, 182, 190)), 548, int(y0 - kk * v) + c)
    if u >= 2.72:
        blit(img, text('LƯỢT 1', BV_XBOLD, 32, (160, 170, 178)), 210, 850 + c)
        blit(img, text('32,7', BV_XBOLD, 52, (255, 181, 71)), 410, 850 + c)
    if u >= 5.72:
        blit(img, text('LƯỢT 2', BV_XBOLD, 32, (160, 170, 178)), 210, 930 + c)
        blit(img, text('32,7', BV_XBOLD, 52, (255, 181, 71)), 410, 930 + c)
    if u >= 11.5:
        blit(img, text('LẦN ĐO KHÁC', BV_XBOLD, 28, (120, 130, 138)), 232, 1010 + c)
        blit(img, text('--,-', BV_XBOLD, 52, (100, 108, 116)), 410, 1010 + c)
