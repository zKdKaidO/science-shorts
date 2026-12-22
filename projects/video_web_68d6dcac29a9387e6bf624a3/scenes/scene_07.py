from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    z = ease(u, 1.5, 5.3)
    s = 0.4 + 0.66 * z
    gx = 560 + 30 * z
    gy = 1150 + 80 * z
    gs = [ease(u, 15.6 + 0.65 * k, 16.2 + 0.65 * k) for k in range(4)]
    grow = 15 * (gs[0] + gs[1] + gs[2] + gs[3])
    tr = ease(u, 8.38, 9.4)
    ac = ease(u, 2.2, 3.2) * (1 - 0.6 * ease(u, 8.4, 9.6))
    al = ease(u, 3.4, 3.9) * (1 - ease(u, 8.0, 8.38))
    cx = 560
    cy = 1150
    R = 430 + 470 * ease(u, 1.6, 3.0)
    aw = 1 - ease(u, 2.1, 3.0)
    X0 = -400
    X1 = 1500
    Y0 = -400
    Y1 = 2400
    ys = [k * 25 for k in range(41)]
    rgt = [(70 + 0.09 * y + 9 * sin(y * 0.045) + 5 * sin(y * 0.13 + 1), y) for y in ys]
    lft = [(-66 - 0.1 * y - 8 * sin(y * 0.05 + 2) - 4 * sin(y * 0.17), y) for y in ys]
    qs = [j / 40 for j in range(41)]
    pl = [(460 * (1 - (1 - min(1, max(0, (q - 0.12) * 4))) ** 2) + 18 * sin(tau * (q * 2.2 - u * 0.25)), -grow - 900 * q) for q in qs]
    bq = [j * 0.007 for j in range(21)]
    arc = [(cx + R * cos(j * tau / 72), cy + R * sin(j * tau / 72)) for j in range(73)]
    with vector_layer(img) as d:
        d.rect('0b3148/061a2a/010509', 0, 0, 1080, 1920)
        d.oval('ffcf80', 260, 1250, 760, 560, a=0.12 * (1 - 0.6 * z), k=3)
        for (fx, fh) in ((210, 260), (900, 190)):
            d.oval('050403', fx + 30, 1600 - fh - 90, 60, 110, a=0.4 * (1 - z), k=3)
            d.shape('10202b/060e14', (fx - 38, 1600), (fx - 14, 1600 - fh), (fx + 10, 1612 - fh), (fx + 34, 1600), a=1 - z)
        d.shape('0b1822/03080d', (0, 1640 + 360 * z), (160, 1585 + 360 * z), (300, 1610 + 360 * z), (420, 1560 + 360 * z), (700, 1600 + 360 * z), (880, 1555 + 360 * z), (1080, 1590 + 360 * z), (1080, 2400), (0, 2400))
        with d.group(gx, gy, s=s):
            d.oval('2b88c0', 0, -170, 520, 520, a=0.22 * z, k=3)
            d.shape('9a7a55/4c3a2c/15110e', *rgt + lft[::-1], k=1)
            for j in range(9):
                y = 70 + j * 100
                w = 64 + 0.095 * y
                d.line('231a14', 4 + j % 3, (-w, y), (0, y + 12 + 6 * sin(j), w, y), a=0.55)
                d.line('d8ccb4', 2, (-w * 0.8, y + 22), (-w * 0.4, y + 30, 0, y + 26), a=0.25)
            d.shape('ffd27a/ff7a22/7a240a', (-34, 0), (34, 0), (42, 1000), (-42, 1000), a=ac)
            d.line('0f0b09', 5, (-34, 0), (-42, 1000), a=ac)
            d.line('0f0b09', 5, (34, 0), (42, 1000), a=ac)
            for i in range(36):
                r = i * 0.618034 % 1
                y = 1000 - (u * 260 + 1000 * r) % 1000
                x = 30 * (i * 0.381966 % 1 - 0.5) * (1 + y / 1000) + 4 * sin(tau * cycle(u, 1.3, r))
                d.oval('fff1c8', x, y, 4, a=ac)
            for k in range(4):
                g = gs[k]
                if g > 0:
                    top = -15 * k - 15 * g
                    hw = 72 - 3 * k
                    d.shape('4a3c32/1d1814/0b0908', (-hw, -15 * k + 2), (-hw + 3, top), (hw - 3, top), (hw, -15 * k + 2), a=min(1, g * 3), k=1)
                    d.line('070605', 4, (-hw + 3, top), (hw - 3, top), a=min(1, g * 3))
            d.line('0d0a08', 6, (-73, 0), (74, 0))
            d.oval('ff7a2a', 0, -grow - 90, 190, 240, a=0.3, k=3)
            for (p, q) in zip(pl, qs):
                if q < 0.28:
                    d.oval('ffe0a0/ff8a2a/b0400f', p[0], p[1], 50 + 260 * q, 34 + 120 * q, a=0.8 * (1 - q / 0.28), k=2)
            for i in range(24):
                r = i * 0.618034 % 1
                q = (u * 0.06 + r * 0.2) % 0.2
                d.oval('fff1c8', (i * 0.381966 % 1 - 0.5) * 2 * (36 + 200 * q), -grow - 900 * q, 3.5, a=ac * (1 - q * 4))
            for j in range(26):
                q = (j / 26 + u * 0.035) % 1
                if q > 0.08:
                    x = 460 * (1 - (1 - min(1, max(0, (q - 0.12) * 4))) ** 2) + 30 * sin(tau * (q * 3 + j * 0.37))
                    d.oval('060504/020202', x, -grow - 900 * q, 40 + 330 * q, 46 + 260 * q, a=0.55 * min(1, (q - 0.08) * 6) * (1 - q), k=3)
            for sd in (-1, 1):
                d.line('ffd9a8', 3, *[(sd * (50 + 260 * q) * 0.95 + 4 * sin(tau * (q * 8 - u * 0.7)), -grow - 900 * q) for q in bq], a=0.25 + 0.45 * tr)
                d.line('8fd4ff', 2, *[(sd * (50 + 260 * q) * 1.12 + 4 * sin(tau * (q * 8 - u * 0.7) + 1), -grow - 900 * q) for q in bq], a=0.35 * z)
                for j in range(5):
                    ph = (u * 0.5 + j * 0.2 + (sd + 1) * 0.1) % 1
                    q = 0.015 + 0.12 * ph
                    bx = sd * (50 + 260 * q)
                    y = -grow - 900 * q
                    d.line('6fc3ee', 3, (bx + sd * 46, y + 14), (bx + sd * 6, y - 26, bx - sd * 14, y - 6), a=0.45 * z * sin(pi * ph))
            for i in range(96):
                r1 = i * 0.618034 % 1
                r2 = (i * 0.414214 + 0.31) % 1
                r3 = (i * 0.732051 + 0.17) % 1
                tb = 8.42 + 2.9 * r3
                ap = ease(u, tb, tb + 0.45)
                if ap > 0:
                    sd = 1 if i % 2 else -1
                    q0 = 0.03 + 0.18 * r1
                    bx = sd * (50 + 260 * q0) * (0.9 + 0.14 * r2) + 5 * sin(tau * cycle(u, 1.9, r2))
                    by = -900 * q0 + min(36, 6 * (u - tb)) + 3 * cos(tau * cycle(u, 2.3, r1))
                    if i % 3:
                        ta = 13.14 + 1.3 * r2
                        m = ease(u, ta, ta + 1.1)
                        qc = q0 + 0.11 * max(0, u - ta)
                        px = 460 * (1 - (1 - min(1, max(0, (qc - 0.12) * 4))) ** 2) + 18 * sin(tau * (qc * 2.2 - u * 0.25)) + (r3 - 0.5) * 2 * (25 + 520 * max(0, qc - 0.3))
                        py = -grow - 900 * qc
                    else:
                        kk = i // 3 % 4
                        ta = 15.2 + 0.65 * kk + 0.25 * r2
                        m = ease(u, ta, ta + 0.7)
                        px = sd * (56 + 10 * r3 - 3 * kk)
                        py = -15 * kk - 4 - 7 * r1
                    x = bx + (px - bx) * m
                    y = by + (py - by) * m
                    rr = (2.6 + 3.4 * r2) * (0.4 + 0.6 * ap)
                    d.oval('70889a', x, y, rr + 2, a=0.3 * ap)
                    d.oval('0b0908', x, y, rr, a=ap)
        if aw > 0:
            for poly in ([(X1, cy)] + arc[0:19] + [(cx, Y1), (X1, Y1)], [(cx, Y1)] + arc[18:37] + [(X0, cy), (X0, Y1)], [(X0, cy)] + arc[36:55] + [(cx, Y0), (X0, Y0)], [(cx, Y0)] + arc[54:73] + [(X1, cy), (X1, Y0)]):
                d.shape('1d2a36/0a1118', *poly, a=aw)
            d.line('566673', 30, *arc, a=aw)
            d.line('c8e6f5', 3, *arc[38:52], a=0.45 * aw)
            d.oval('c8e6f5', cx - 160, cy - 190, 130, 36, a=0.07 * aw, k=3)
            d.oval('f0b040', 940, 1720, 80, 40, a=0.18 * aw, k=3)
        if al > 0:
            d.line('ffe8b8', 2, (705, 1440), (gx + 30 * s, gy + 330 * s), a=0.7 * al)
        for i in range(16):
            x = (i * 233 + 40 * sin(u * 0.3 + i)) % 1080
            y = (i * 517 + u * (20 + 12 * (i % 3))) % 1920
            d.oval('c8e6f5', x, y, 1.5 + i % 3, a=0.16)
    if al > 0.5:
        draw_formula(img, '\\mathrm{Fe^{2+},\\ H_2S}', 850, 1440, size=46, font='stix', color='#ffe8b8', box=(700, 1390, 1000, 1490))
    if 10.75 < u < 13.1:
        draw_formula(img, '\\mathrm{Fe^{2+}+H_2S\\rightarrow FeS\\downarrow+2H^{+}}', 540, 600, size=60, font='stix', color='#c8e6f5', box=(110, 520, 970, 690))
