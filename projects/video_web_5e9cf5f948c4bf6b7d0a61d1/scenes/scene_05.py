from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    L = 1074.0
    W = 12.0
    H = 34.0
    v = L / 64.0
    ex = 0.819
    ey = -0.574
    fx = 0.5
    fy = 0.28
    tt = 10.06
    if u < tt:
        T = -3 + 21.0 * ease(u, 2.66, tt)
    else:
        T = 18.0 + 1.3 * (u - tt) + 40.0 * ease(u, 11.2, 15.2)
    pl = v * T
    m = L - 140.0
    if pl < m - 150.0:
        pf = pl
    elif pl > m + 150.0:
        pf = m
    else:
        pf = pl - (pl - m + 150.0) ** 2 / 600.0
    e = ease(u, tt, 11.6)
    s = 1.0 + 1.6 * e
    pc = pf * e
    ox = 60.0 + 340.0 * e - s * pc * ex
    oy = 1215.0 - 395.0 * e - s * pc * ey
    hz = 590.0 - 290.0 * e
    sh = pc * 0.05
    Tc = min(T, 64.0)
    dg = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    gx = ox + s * ((L + 24.0) * ex + 30.0 * fx)
    gy = oy + s * ((L + 24.0) * ey + 30.0 * fy)
    R = 30.0 + 28.0 * e
    ky = gy - 24.0 * s - R
    ga = 0.25 * ease(u, 8.0, 8.6)
    f1 = min(Tc, 60.0) / 60.0
    f2 = (Tc - 60.0) / 60.0
    with vector_layer(img) as d:
        d.rect('0a1424/152539/2a3a50', 0, 0, 1080, hz + 20.0, k=0)
        d.oval('7a5f72', 900.0 - sh, hz, 520.0, 100.0, a=0.26, k=3)
        [d.oval('dfe8ff', x, y, r, a=0.3 + 0.25 * sin(tau * cycle(u, 3.1, i * 0.17))) for (i, (x, y, r)) in enumerate(((620, 120, 1.6), (780, 220, 1.2), (940, 90, 1.8), (700, 40, 1.3), (1010, 260, 1.4), (560, 250, 1.0), (420, 70, 1.2), (300, 160, 1.0), (160, 90, 1.3), (980, 420, 1.0))) if y < hz - 30.0]
        hp = [(-140.0, hz + 8.0)] + [(-140.0 + 40.0 * i, hz - 14.0 - 10.0 * sin((40.0 * i + sh) * 0.011) - 7.0 * sin((40.0 * i + sh) * 0.029 + 1.3)) for i in range(34)] + [(1200.0, hz + 8.0)]
        d.shape('1c2b3d/121e2c', *hp)
        [d.oval('ffcf87', -100.0 + 40.0 * i - sh, hz - 3.0 - 2.0 * sin(i * 1.7), 1.6, a=0.5) for i in range(36) if sin(i * 2.3) > 0.2]
        d.rect('1e3a50/10263a/07131e', 0, hz, 1080, 1920.0 - hz, k=0)
        d.line('56789a', 2.0, (0, hz), (1080, hz), a=0.35)
        [d.line('4f7898', 2.0, (x0, y0), (x0 + 50.0 + i * 37 % 90, y0), a=0.16) for i in range(30) for j in range(2) for y0 in [hz + 14.0 + 1.55 * i * i + 6.0 * i] for x0 in [(i * 263 + j * 520) % 1080 - 60.0 + 30.0 * sin(tau * cycle(u, 6.0, i * 0.13 + j * 0.5))]]
        d.shape('050d16', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy + H)) for (a0, b0) in ((0.0, -W), (L, -W), (L, W), (0.0, W))], a=0.4)
        [d.oval('ffd88a', ox + s * (p * ex - W * fx), oy + s * (p * ey - W * fy + H + 16.0), s * 1.6 * (1.0 + 0.35 * sin(tau * cycle(u, 2.3, i * 0.31))), 15.0 * s, a=0.16, k=3) for i in range(1, 20) for p in [54.0 * i]]
        d.shape('3a3530/1f1b19', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy - c0)) for (a0, b0, c0) in ((-600.0, 40.0, 0.0), (10.0, 40.0, 0.0), (10.0, 40.0, -H), (-600.0, 40.0, -H))])
        d.shape('2c3d35/1b2721', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy)) for (a0, b0) in ((-600.0, -300.0), (10.0, -300.0), (10.0, 40.0), (-600.0, 40.0))])
        d.shape('2b3138/23282e', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy)) for (a0, b0) in ((-600.0, -W), (12.0, -W), (12.0, W), (-600.0, W))])
        d.shape('3a3530/1f1b19', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy - c0)) for (a0, b0, c0) in ((L - 10.0, -120.0, 0.0), (L - 10.0, 700.0, 0.0), (L - 10.0, 700.0, -H), (L - 10.0, -120.0, -H))])
        d.shape('2c3d35/1b2721', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy)) for (a0, b0) in ((L - 10.0, -120.0), (L + 250.0, -120.0), (L + 250.0, 700.0), (L - 10.0, 700.0))])
        d.line('7f9a90', 1.4 * s, (ox + s * ((L - 10.0) * ex - 120.0 * fx), oy + s * ((L - 10.0) * ey - 120.0 * fy)), (ox + s * ((L - 10.0) * ex + 700.0 * fx), oy + s * ((L - 10.0) * ey + 700.0 * fy)), a=0.35)
        d.shape('2b3138/23282e', *[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy)) for (a0, b0) in ((L - 12.0, -W), (L + 250.0, -W), (L + 250.0, W), (L - 12.0, W))])
        [(d.line('1a1410', 2.0 * s, (X, Y), (X, Y - 9.0 * s)), d.oval('23483a/10241b', X, Y - 17.0 * s, 10.0 * s, 9.0 * s, k=2), d.oval('5d8a74', X + 3.5 * s, Y - 21.0 * s, 4.0 * s, a=0.3, k=3)) for i in range(7) for X in [ox + s * ((L + 75.0 + 25.0 * i) * ex - 120.0 * fx)] for Y in [oy + s * ((L + 75.0 + 25.0 * i) * ey - 120.0 * fy)]]
        [(d.shape('6f8597/10263a', P[4], P[3], P[6], P[7], a=0.28), d.shape('34444f/26323c', P[0], P[1], P[4], P[5]), d.shape('7c92a4/52667a', P[1], P[2], P[3], P[4]), d.oval('a9cbe0', (P[3][0] + P[4][0]) * 0.5, (P[3][1] + P[4][1]) * 0.5, 9.0 * s, 2.2 * s, a=0.12 + 0.08 * sin(tau * cycle(u, 2.0, i * 0.2)), k=3)) for i in range(1, 8) for p in [134.0 * i] for P in [[(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy - c0)) for (a0, b0, c0) in ((p - 5.0, -6.6, -6.0), (p - 5.0, 6.6, -6.0), (p + 5.0, 6.6, -6.0), (p + 5.0, 6.6, -H), (p - 5.0, 6.6, -H), (p - 5.0, -6.6, -H), (p + 5.0, 6.6, -H - 26.0), (p - 5.0, 6.6, -H - 26.0))]]]
        Q = [(ox + s * (a0 * ex + b0 * fx), oy + s * (a0 * ey + b0 * fy - c0)) for (a0, b0, c0) in ((0.0, -W, 0.0), (L, -W, 0.0), (L, W, 0.0), (0.0, W, 0.0), (L, W, -6.0), (0.0, W, -6.0))]
        d.shape('5d7183/3e4e5d', Q[3], Q[2], Q[4], Q[5])
        d.shape('a3b6c4/7f94a5', Q[0], Q[1], Q[2], Q[3])
        d.line('d7e3ec', 1.0 * s, Q[3], Q[2], a=0.5)
        [d.line('e6edf2', 1.1 * s, (ox + s * (a0 * ex + 6.0 * fx), oy + s * (a0 * ey + 6.0 * fy)), (ox + s * ((a0 + 6.0) * ex + 6.0 * fx), oy + s * ((a0 + 6.0) * ey + 6.0 * fy)), a=0.4) for i in range(64) for a0 in [v * i + 5.0]]
        d.line('b7c7d4', 1.3 * s, (ox + s * (-W * fx), oy + s * (-W * fy - 4.0)), (ox + s * (L * ex - W * fx), oy + s * (L * ey - W * fy - 4.0)))
        [d.line('8fa3b3', 0.9 * s, (X, Y), (X, Y - 4.0 * s)) for i in range(40) for X in [ox + s * (27.0 * i * ex - W * fx)] for Y in [oy + s * (27.0 * i * ey - W * fy)]]
        [(d.oval('ffd98e', X + 5.0 * fx * s, Y + 5.0 * fy * s, 10.0 * s, 4.0 * s, a=0.12, k=3), d.line('7d8f9e', 1.0 * s, (X, Y), (X, Y - 17.0 * s)), d.oval('ffd98e', X, Y - 17.0 * s, 6.0 * s, a=0.3, k=3), d.oval('fff4d0', X, Y - 17.0 * s, 1.3 * s)) for i in range(1, 20) for X in [ox + s * (54.0 * i * ex - W * fx)] for Y in [oy + s * (54.0 * i * ey - W * fy)]]
        [(d.oval('040c14', X + 0.3 * s, Y + 1.5 * s, 8.5 * s, 3.2 * s, a=0.55 * al, k=3), d.oval('ffd27a', X + 10.65 * s, Y - 7.46 * s, 7.5 * s, 4.5 * s, a=0.32 * al, k=3), d.shape('4a5560/2e363e', (X - 3.16 * s, Y + 4.42 * s), (X + 6.66 * s, Y - 2.46 * s), (X + 6.66 * s, Y - 5.46 * s), (X - 3.16 * s, Y + 1.42 * s), a=al), d.shape('3a444e', (X - 6.66 * s, Y + 2.46 * s), (X - 3.16 * s, Y + 4.42 * s), (X - 3.16 * s, Y + 1.42 * s), (X - 6.66 * s, Y - 0.54 * s), a=al), d.shape('dfe5ea/aeb9c3', (X - 6.66 * s, Y - 0.54 * s), (X + 3.16 * s, Y - 7.42 * s), (X + 6.66 * s, Y - 5.46 * s), (X - 3.16 * s, Y + 1.42 * s), a=al), d.shape('2b3a4a', (X - 4.37 * s, Y - 1.83 * s), (X - 1.37 * s, Y - 0.15 * s), (X - 1.37 * s, Y - 2.75 * s), (X - 4.37 * s, Y - 4.43 * s), a=al), d.shape('5d7d99/314a60', (X - 1.37 * s, Y - 0.15 * s), (X + 3.55 * s, Y - 3.6 * s), (X + 3.55 * s, Y - 6.2 * s), (X - 1.37 * s, Y - 2.75 * s), a=al), d.shape('f0f3f5/c4ccd3', (X - 4.37 * s, Y - 4.43 * s), (X + 0.55 * s, Y - 7.88 * s), (X + 3.55 * s, Y - 6.2 * s), (X - 1.37 * s, Y - 2.75 * s), a=al), d.oval('ff5a4a', X - 3.66 * s, Y + 2.34 * s, 0.9 * s, a=al), d.oval('ff5a4a', X - 6.16 * s, Y + 0.94 * s, 0.9 * s, a=al), d.oval('ffc46b', X + 6.16 * s, Y - 4.34 * s, 3.2 * s, a=0.55 * al, k=3), d.oval('fff0c0', X + 6.16 * s, Y - 4.34 * s, 1.1 * s, a=al)) for k in range(80) for p in [v * (T - k)] if p > -170.0 and p < L + 232.0 and (k == 0 or u >= tt) for al in [min(1.0, (L + 232.0 - p) / 50.0) * (ease(u, tt, tt + 0.45) if k > 0 else 1.0)] for X in [ox + s * (p * ex - 2.0 * fx)] for Y in [oy + s * (p * ey - 2.0 * fy)]]
        d.line('c5d3de', 1.3 * s, (ox + s * (W * fx), oy + s * (W * fy - 4.0)), (ox + s * (L * ex + W * fx), oy + s * (L * ey + W * fy - 4.0)))
        d.line('8ea2b2', 0.8 * s, (ox + s * (W * fx), oy + s * (W * fy - 2.0)), (ox + s * (L * ex + W * fx), oy + s * (L * ey + W * fy - 2.0)), a=0.7)
        [d.line('9fb2c1', 0.9 * s, (X, Y), (X, Y - 4.0 * s)) for i in range(40) for X in [ox + s * (27.0 * i * ex + W * fx)] for Y in [oy + s * (27.0 * i * ey + W * fy)]]
        d.oval('08100c', ox + s * ((L + 240.0) * ex), oy + s * ((L + 240.0) * ey) - 6.0 * s, 24.0 * s, 14.0 * s, a=0.8, k=3)
        [(d.line('1a1410', 2.0 * s, (X, Y), (X, Y - 9.0 * s)), d.oval('23483a/10241b', X, Y - 17.0 * s, 10.0 * s, 9.0 * s, k=2), d.oval('5d8a74', X + 3.5 * s, Y - 21.0 * s, 4.0 * s, a=0.3, k=3)) for i in range(34) for q0 in [-120.0 + 25.0 * i] if abs(q0) > 22.0 for X in [ox + s * ((L + 250.0) * ex + q0 * fx)] for Y in [oy + s * ((L + 250.0) * ey + q0 * fy)]]
        d.line('6b7d8c', 1.6 * s, (gx, gy), (gx, ky + R))
        d.oval('061420', gx + 3.0, ky + 5.0, R * 1.2, a=0.45, k=3)
        d.oval('d8f3ff/6fb6e8/1d5f94', gx, ky, R * 1.08, k=2)
        d.oval('2c78b8/17476f/0b2944', gx, ky, R, k=2)
        [d.line('d6f1ff', 3.0 if j % 3 == 0 else 1.6, (gx + R * 0.76 * sin(tau * j / 12.0), ky - R * 0.76 * cos(tau * j / 12.0)), (gx + R * 0.9 * sin(tau * j / 12.0), ky - R * 0.9 * cos(tau * j / 12.0))) for j in range(12)]
        if ga > 0.0:
            d.line('bfe9ff', 2.0, *[(gx + R * 0.62 * sin(tau * i / 40.0), ky - R * 0.62 * cos(tau * i / 40.0)) for i in range(41)], a=ga)
            d.line('bfe9ff', 2.0, *[(gx + R * 0.45 * sin(tau * i / 600.0), ky - R * 0.45 * cos(tau * i / 600.0)) for i in range(41)], a=ga)
            d.oval('bfe9ff', gx + R * 1.2 * sin(tau / 15.0), ky - R * 1.2 * cos(tau / 15.0), 3.0 + 2.0 * e, a=min(1.0, 4.0 * ga))
        if f1 > 0.004:
            d.line('8fe0ff', 3.0 + 2.0 * e, *[(gx + R * 0.62 * sin(tau * f1 * i / 40.0), ky - R * 0.62 * cos(tau * f1 * i / 40.0)) for i in range(41)], a=0.9)
        if f2 > 0.002:
            d.line('e8f8ff', 3.0 + 2.0 * e, *[(gx + R * 0.45 * sin(tau * f2 * i / 40.0), ky - R * 0.45 * cos(tau * f2 * i / 40.0)) for i in range(41)], a=0.95)
        d.line('ffffff', 2.5 + 1.5 * e, (gx, ky), (gx + R * 0.8 * sin(tau * Tc / 60.0), ky - R * 0.8 * cos(tau * Tc / 60.0)))
        d.oval('ffffff', gx, ky, 2.5 + 2.0 * e)
        if u < 10.06:
            x = ox + s * (pl * ex - fx)
            y = oy + s * (pl * ey - 2 * fy)
            f = ease(u, 3.1, 5.2) * (1 - ease(u, 9.43, 10.05))
            d.oval('FFAE36', x, y, 76, k=3, a=0.75 * f)
            d.oval('FFBF4C', x, y - 4, 13, 9, a=f)
            d.line('F9CC78', 4, *[(x + 43 * cos(tau * i / 40), y + 43 * sin(tau * i / 40)) for i in range(41)], a=f)
            d.line('F7D689', 3, (x + 30, y + 30), (523, 1370), a=f)
            if f > 0.003:
                with d.group(645, 1352, s=f):
                    d.oval('182330', 0, 0, 180, 172)
                    d.line('FBC269', 4, *[(178 * cos(tau * i / 60), 169 * sin(tau * i / 60)) for i in range(61)])
                    d.line('475460', 4, (-159, 61), (160, 61))
                    for j in range(3):
                        xx = -140 + (j * 90 - u * 132) % 266
                        d.line('FFFAD3', 5, (xx, 85), (xx + 37, 85))
                    d.shape('FFC565/D7802E/B55616', (-126, 27), (-125, -23), (-81, -35), (-44, -83), (34, -83), (76, -37), (125, -26), (141, 3), (136, 32), (-126, 32))
                    d.shape('B2E0FA/32567D', (-66, -38), (-39, -73), (-6, -73), (-6, -38))
                    d.shape('B2E0FA/32567D', (2, -73), (29, -73), (62, -38), (2, -38))
                    d.line('965126', 3, (-4, -30), (-4, 26))
                    d.line('FFECAA', 8, (115, -17), (131, -10))
                    d.oval('FEEDAF', 130, -12, 40, k=3, a=0.75)
                    for sx in [-76, 79]:
                        d.oval('070D18', sx, 31, 32)
                        d.oval('B3BFC3/525767', sx, 31, 18)
                        d.line('CBDCDF', 5, (sx - 15 * cos(u * 8), 31 - 15 * sin(u * 8)), (sx + 15 * cos(u * 8), 31 + 15 * sin(u * 8)))
    n = int(Tc)
    if -60.0 < gx < 1140.0 and -60.0 < ky < 1980.0:
        if u >= tt:
            blit(img, text((dg[n // 10] if n >= 10 else '') + dg[n % 10] + ' s', BV_XBOLD, int(28 + 18 * e), (255, 255, 255)), int(gx), int(ky - R - 22.0 - 10.0 * e))
        elif u >= 8.0:
            blit(img, text('64 s', BV_XBOLD, 39, (191, 233, 255)), int(gx), int(ky - R - 22.0))
