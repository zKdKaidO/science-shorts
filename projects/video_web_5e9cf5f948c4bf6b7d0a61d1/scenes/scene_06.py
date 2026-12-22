from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    aL = ease(u, 2.2, 2.7)
    aR = ease(u, 6.3, 6.8)
    p = ease(u, 9.08, 11.04)
    n = int(267 * p) if u < 11.04 else 267
    n = min(267, max(0, n))
    dg = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    s = (dg[n // 100] if n >= 100 else '') + (dg[n // 10 % 10] if n >= 10 else '') + dg[n % 10]
    flow = ease(u, 9.0, 9.35) * (1 - ease(u, 11.04, 11.35))
    ring = ease(u, 11.04, 11.4) * (1 - ease(u, 11.6, 12.5))
    re = ease(u, 11.04, 12.3)
    br = ease(u, 12.6, 13.7)
    sh = 1 - ease(u, 0.0, 1.2)
    bv = max(sh, br)
    ang = 2.2 * ease(u, 2.26, 3.4)
    hdiv = 660 * ease(u, 0.5, 1.6)
    with vector_layer(img) as d:
        d.rect('0d1d33/0a1526/04070e', 0, 0, 1080, 1920, k=0)
        d.oval('1d4068', 260, 760, 560, 620, a=0.35, k=3)
        d.oval('17483c', 820, 900, 520, 600, a=0.3 * aR, k=3)
        for i in range(80):
            sx = (i * 397 + 53) % 1080
            sy = (i * 739 + 211) % 1920
            tw = 0.3 + 0.25 * sin(u * 1.3 + i * 2.1)
            d.oval('dfe8ff', sx, sy, 1.1 + i % 3 * 0.8, a=tw)
        d.rect('1a3656/0f2138', 110, 630, 400, 660, a=0.6 * aL, k=0)
        d.rect('8fd0ff', 110, 630, 400, 4, a=0.7 * aL)
        d.rect('15423a/0b2722', 570, 630, 400, 660, a=0.6 * aR, k=0)
        d.rect('7ff0c8', 570, 630, 400, 4, a=0.7 * aR)
        d.line('a9bccf', 3, (540, 630), (540, 630 + hdiv + 1), a=0.65)
        if aL > 0:
            with d.group(310, 920, s=0.82 + 0.18 * aL):
                d.oval('02060c', 14, 20, 182, a=0.45 * aL, k=3)
                d.oval('a8dcff/4a8fd6/1c3f6b', 0, 0, 175, a=aL, k=2)
                d.oval('22456f/112847', 0, 0, 155, a=aL, k=2)
                d.oval('ffffff', -60, -70, 70, 40, a=0.12 * aL, k=3)
                if ang > 0.02:
                    wed = [(0, 0)] + [(132 * sin(ang * j / 32), -132 * cos(ang * j / 32)) for j in range(33)]
                    d.shape('6fbaff/2f78c8', *wed, a=0.45 * aL, k=2)
                for i in range(12):
                    with d.group(0, 0, r=i * tau / 12):
                        d.line('cfe8ff', 7 if i % 3 == 0 else 3, (0, -150), (0, -128), a=aL)
                with d.group(0, 0, r=ang):
                    d.line('061224', 12, (4, 26), (4, -124), a=0.4 * aL)
                    d.line('e6f4ff', 8, (0, 22), (0, -128), a=aL)
                d.oval('8fd0ff/2a5f99', 0, 0, 14, a=aL, k=2)
        if aR > 0:
            for i in range(28):
                bx = 615 + i * 53 % 310
                by = 645 + (i * 41 + 260 * u) % 90
                d.rect('9ff8d8', bx, by, 9, 9, a=flow * aR * (0.5 + 0.25 * (i * 7 % 3)))
            d.rect('02100c', 608, 756, 340, 300, a=0.5 * aR)
            d.rect('2f6a5a/173a31/0c201b', 600, 745, 340, 300, a=aR, k=0)
            d.rect('041611/06231b', 618, 765, 304, 200, a=aR, k=0)
            d.rect('7ff0c8', 618, 765, 304, 3, a=0.25 * aR)
            d.rect('0a2a22', 630, 995, 280, 24, a=aR)
            d.rect('3fd6a0/7ff0c8', 630, 995, 280 * p + 0.01, 24, a=aR, k=1)
            if ring > 0:
                rr = 190 + 70 * re
                cp = [(770 + rr * cos(j * tau / 64), 895 + rr * 0.9 * sin(j * tau / 64)) for j in range(65)]
                d.line('7ff0c8', 4, *cp, a=ring * 0.8)
        dh = 6 + 54 * bv
        dt = 1480 - dh / 2
        d.rect('0c1f36/060d18', 0, 1500, 1080, 260, a=0.5, k=0)
        if bv > 0.02:
            for tx in (300, 780):
                top = dt - 170 * bv
                d.rect('8a98aa/4a5666', tx - 9, top, 18, 170 * bv, a=bv, k=1)
                d.line('b7c4d2', 2, (tx - 210, dt), (tx - 90, top + 70 * bv, tx, top), a=0.8 * bv)
                d.line('b7c4d2', 2, (tx + 210, dt), (tx + 90, top + 70 * bv, tx, top), a=0.8 * bv)
        d.rect('7d8b9c/4a5666/2c3542', 90, dt, 900, dh, a=0.95, k=0)
        d.rect('cfd8e2', 90, dt, 900, 2, a=0.5)
        for j in range(3):
            ly = dt + 6 + j * 16 * bv
            for i in range(17):
                cx = 96 + (i * 52 + j * 17 + 70 * u) % 850
                ca = max(br, sh if j == 1 and i % 4 == 0 else 0)
                if ca > 0:
                    col = ['ffb347', '7fc8ff', 'ff7a7a', 'eef2f6'][(i + j) % 4]
                    d.rect(col, cx, ly, 34, 11 * bv + 1, a=ca)
                    d.rect('1a2633', cx + 20, ly + 2 * bv, 9, 5 * bv + 0.5, a=0.7 * ca)
                    d.rect('fff3c0', cx + 32, ly + 3 * bv, 3, 4 * bv + 0.5, a=0.9 * ca)
    if aL > 0.5:
        blit(img, text('101 s', BV_XBOLD, 64, (150, 210, 255)), 310, 1170)
        blit(img, text('độ trễ', BV_XBOLD, 44, (150, 210, 255)), 310, 680)
    if aR > 0.5:
        blit(img, text(s, BV_XBOLD, 130, (127, 240, 200)), 770, 865)
        blit(img, text('Mbit/s', BV_XBOLD, 54, (190, 250, 225)), 770, 1110)
        blit(img, text('lưu lượng', BV_XBOLD, 44, (190, 250, 225)), 770, 680)
