from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    cx = 540
    cy = 980
    lift = ease(u, 0.2, 1.7)
    pa = 1 - ease(u, 1.0, 1.65)
    arr = 1 - ease(u, 1.8, 3.6)
    ow = ease(u, 5.9, 8.4)
    seek = ease(u, 10.0, 10.5) * (1 - ease(u, 11.0, 11.5))
    lp = ease(u, 11.3, 13.3)
    lpa = ease(u, 11.2, 11.5) * (1 - ease(u, 13.4, 13.85))
    br = sin(tau * cycle(u, 1.7))
    wob = sin(tau * cycle(u, 0.75))
    g1 = ease(u, 14.72, 15.05)
    s1 = ease(u, 15.05, 15.7)
    g2 = ease(u, 15.66, 15.95)
    s2 = ease(u, 15.95, 16.6)
    g3 = ease(u, 16.8, 17.05)
    s3 = ease(u, 17.05, 17.5)
    r1 = (20 + 210 * g1 - 80 * s1) * (1 + 0.035 * wob * s1)
    r2 = (20 + 220 * g2 - 125 * s2) * (1 + 0.035 * wob * s2)
    r3 = (20 + 210 * g3 - 45 * s3) * (1 + 0.035 * wob * s3)
    jx = 3 * wob * s3
    with vector_layer(img) as d:
        d.rect('1a2150/0d1130/05060f', 0, 0, 1080, 1920, k=0)
        d.rect('5a5f78/2a2e44/10121e', 0, 0, 1080, 1920, a=0.16, k=4)
        d.oval('2c3676/141a40/0d1130', cx, cy, 560, 560, a=0.55, k=2)
        for i in range(9):
            for j in range(15):
                d.oval('8a8fa8', 60 + 120 * i + 40 * (j % 2), 90 + 125 * j, 3, 3, a=0.1)
        rim = [(cx + 470 * cos(tau * i / 96), cy + 470 * sin(tau * i / 96)) for i in range(97)]
        d.line('3a437a', 3, *rim, a=0.45)
        if pa > 0:
            px = 735 - 60 * lift
            py = 905 - 520 * lift
            d.line('cfc6a8', 2, (px, py - 30), (px + 12, -20), a=0.75 * pa)
            for k in range(3):
                rr = 46 + 30 * k + 40 * ease(u, 0.0, 0.9)
                ring = [(735 + rr * cos(tau * i / 48), 905 + rr * sin(tau * i / 48)) for i in range(49)]
                d.line('ffc247', 3, *ring, a=0.35 * (1 - ease(u, 0.0, 0.9)))
            with d.group(px, py, r=0.4 * lift):
                d.oval('000000', 6, 10, 46, 34, a=0.4 * pa * (1 - lift), k=3)
                d.shape('f4ecd6/d6caa8/8c8268', (-38, -20), (-14, -36), (8, -26), (34, -34), (40, -6), (30, 18), (38, 32), (6, 36), (-20, 26), (-40, 30), (-30, 4), a=pa)
                d.line('8c8268', 2, (-30, 4), (-6, -6), (10, 10), (30, 18), a=0.8 * pa)
                d.line('8c8268', 2, (-14, -36), (-6, -6), (6, 36), a=0.6 * pa)
        if arr > 0:
            d.line('dcd6ff', 5, (230, 610), (300, 900, 400, 925, 440, 927), a=0.8 * arr)
            d.shape('dcd6ff', (470, 932), (440, 941), (445, 914), a=0.8 * arr)
            for k in range(7):
                an = tau * k / 7 + 0.3
                d.line('ffe9c8', 3, (480 + 18 * cos(an), 940 + 18 * sin(an)), (480 + 34 * cos(an), 940 + 34 * sin(an)), a=0.7 * arr)
        if g2 > 0:
            d.oval('ff7a3c/b8321e/0d1130', cx + jx, cy, r2 * 1.1, r2 * 1.1, a=0.55 * g2, k=2)
        if g1 > 0:
            d.oval('4fae78/1d4a35/0d1130', cx + jx, cy, r1 * 1.05, r1 * 1.05, a=0.3 * g1, k=2)
            if r1 > 80:
                for k in range(5):
                    an = pi + (k - 2) * 0.33
                    ph = tau * cycle(u, 2.0) + k
                    wp = [(cx + jx + (70 + (r1 - 60) * i / 12.0) * cos(an) - 9 * sin(0.9 * i + ph) * sin(an), cy + (70 + (r1 - 60) * i / 12.0) * sin(an) + 9 * sin(0.9 * i + ph) * cos(an)) for i in range(13)]
                    d.line('8fe8b0', 4, *wp, a=0.3 * g1)
        if 0 < ow < 1:
            ox = -260 + 1600 * ow
            oy = 790 + 120 * sin(pi * ow)
            fl = 0.85 + 0.15 * cos(tau * cycle(u, 0.55))
            oa = min(1, 4 * ow, 4 * (1 - ow))
            rh = atan2(120 * pi * cos(pi * ow), 1600)
            d.oval('000000', ox + 50, oy + 110, 170, 60, a=0.45 * oa, k=3)
            with d.group(ox, oy, r=rh, s=0.8, sy=0.8 * fl):
                d.shape('7a6652/4a3b2f/221a16', (40, -10), (30, -80, 10, -200, -10, -240), (-70, -160, -80, -60, -60, -20), (-125, -26), (-125, 26), (-60, 20), (-80, 60, -70, 160, -10, 240), (10, 200, 30, 80, 40, 10), a=0.88 * oa)
                for k in range(4):
                    d.line('2a211b', 3, (0, -30 - 45 * k), (-50, -45 - 45 * k), a=0.6 * oa)
                    d.line('2a211b', 3, (0, 30 + 45 * k), (-50, 45 + 45 * k), a=0.6 * oa)
                d.oval('9a8166/5a4838', -10, 0, 55, 32, a=oa)
                d.oval('d2b994/8f7656', 42, 0, 30, 32, a=oa)
                d.shape('f2e8d4/d9c8a8', (54, -22), (76, -26, 80, -6, 72, 0), (80, 6, 76, 26, 54, 22), a=0.8 * oa)
                for sg in (-1, 1):
                    d.oval('e8e8f0/9a9aac', 40, 50 * sg, 12, 12, a=oa)
                    d.rect('e8e8f0', 37, 50 * sg - 17 * (sg > 0) - 2, 6, 6, a=oa)
                    d.line('1a1a24', 2, (40, 50 * sg), (40 + 8 * cos(tau * cycle(u, 1.0)), 50 * sg + 8 * sin(tau * cycle(u, 1.0))), a=oa)
        with d.group(cx + jx, cy, r=-0.2, s=1, sy=1 + 0.02 * br):
            d.oval('02030a', 8, 14, 120, 62, a=0.55, k=3)
            tw = 14 * br
            d.line('a88f98', 7, (-78, 4), (-130, -6 + tw, -160, 58 - tw, -225, 44 + tw))
            for (fx, fy) in ((-52, -46), (-52, 46), (30, -42), (30, 42)):
                d.oval('e8b4be', fx, fy, 8, 6, a=0.85)
            d.shape('c4c7d2/8d91a0/50535f', (-84, 0), (-84, -50, 30, -58, 70, -26), (92, -12, 92, 12, 70, 26), (30, 58, -84, 50, -84, 0))
            d.oval('e6e8f0', -10, -16, 52, 13, a=0.22)
            d.shape('c9ccd6/9296a5/5a5d6a', (40, -30), (78, -34, 104, -14, 124, 0), (104, 14, 78, 34, 40, 30))
            for sg in (-1, 1):
                d.oval('d8b4bc/9c7a82', 48, 32 * sg, 17, 14)
                d.oval('f0c8cf', 50, 33 * sg, 9, 7, a=0.7)
                d.oval('08080e', 96, 11 * sg, 4.5, 4.5)
                d.oval('ffffff', 97.5, 11 * sg - 1.5, 1.5, 1.5, a=0.8)
                for k in range(3):
                    d.line('d8dae6', 1.5, (116, 5 * sg), (152, (8 + 11 * k) * sg), a=0.55)
            d.oval('f2a3b0', 124, 0, 5, 5)
            d.oval('ffc66e', 0, -18, 90, 40, a=0.25 * g3, k=3)
        if seek > 0:
            h = 230 - 110 * seek
            for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                d.line('dcd6ff', 5, (cx + sx * h, cy + sy * (h - 40)), (cx + sx * h, cy + sy * h), (cx + sx * (h - 40), cy + sy * h), a=0.8 * seek)
        if lpa > 0:
            d.oval('dcd6ff', cx, cy - 205, 9, 9, a=0.8 * lpa)
            if lp > 0.02:
                arc = [(cx + 205 * cos(-pi / 2 + tau * 0.93 * lp * i / 60), cy + 205 * sin(-pi / 2 + tau * 0.93 * lp * i / 60)) for i in range(61)]
                d.line('dcd6ff', 5, *arc, a=0.7 * lpa)
                ae = -pi / 2 + tau * 0.93 * lp
                ex = cx + 205 * cos(ae)
                ey = cy + 205 * sin(ae)
                d.shape('dcd6ff', (ex - 14 * sin(ae), ey + 14 * cos(ae)), (ex + 12 * sin(ae) + 12 * cos(ae), ey - 12 * cos(ae) + 12 * sin(ae)), (ex + 12 * sin(ae) - 12 * cos(ae), ey - 12 * cos(ae) - 12 * sin(ae)), a=0.75 * lpa)
        if g2 > 0:
            hr = [(cx + jx + r2 * cos(tau * i / 72), cy + r2 * sin(tau * i / 72)) for i in range(73)]
            d.line('ff5a2e', 10, *hr, a=g2 * (0.6 + 0.4 * s2))
        if g1 > 0:
            for i in range(0, 48, 2):
                seg = [(cx + jx + r1 * cos(tau * (i + j / 3.0) / 48), cy + r1 * sin(tau * (i + j / 3.0) / 48)) for j in range(4)]
                d.line('7fe0a0', 6, *seg, a=g1 * (0.55 + 0.45 * s1))
        if g3 > 0:
            for k in range(3):
                rs = r3 + 12 * (k - 1)
                sr = [(cx + jx + rs * cos(tau * i / 72), cy + rs * sin(tau * i / 72)) for i in range(73)]
                d.line('ffc247', 3, *sr, a=g3 * (0.5 + 0.5 * s3))
            for k in range(4):
                an = tau * k / 4 + pi / 4
                d.line('f2ecff', 3, (cx + jx + (r2 - 12) * cos(an), cy + (r2 - 12) * sin(an)), (cx + jx + (r3 + 24) * cos(an), cy + (r3 + 24) * sin(an)), a=0.6 * s3)
