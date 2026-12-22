from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    e = ease(u, 8.66, 9.06)
    L = 1.0 - e
    dk = ease(u, 8.7, 9.25)
    sm = ease(u, 2.4, 8.66)
    sp = sm - 0.38
    mv = ease(u, 2.4, 2.8) * (1.0 - ease(u, 8.2, 8.66))
    (ax, ay, bx, by, cx, cy) = (-160.0, 820.0, 420.0, 820.0, 860.0, 1580.0)
    mx = (1 - sm) ** 2 * ax + 2 * (1 - sm) * sm * bx + sm * sm * cx
    my = (1 - sm) ** 2 * ay + 2 * (1 - sm) * sm * by + sm * sm * cy
    ang = atan2(2 * (1 - sm) * (by - ay) + 2 * sm * (cy - by), 2 * (1 - sm) * (bx - ax) + 2 * sm * (cx - bx))
    px = (1 - sp) ** 2 * ax + 2 * (1 - sp) * sp * bx + sp * sp * cx
    py = (1 - sp) ** 2 * ay + 2 * (1 - sp) * sp * by + sp * sp * cy
    fx = 0.1444 * ax + 0.4712 * bx + 0.3844 * cx
    fy = 0.1444 * ay + 0.4712 * by + 0.3844 * cy
    ms = 1.25
    gt = sin(tau * cycle(u, 0.24)) * mv
    wt = 10 * sin(tau * cycle(u, 0.5)) * (0.3 + 0.7 * mv)
    tipx = mx - cos(ang) * 118 * ms - sin(ang) * wt * ms
    tipy = my - sin(ang) * 118 * ms + cos(ang) * wt * ms
    ss = [sm - 0.075 - (sm - 0.105 - sp) * i / 23.0 for i in range(24)]
    rope = [(tipx, tipy)] + [((1 - s) ** 2 * ax + 2 * (1 - s) * s * bx + s * s * cx, (1 - s) ** 2 * ay + 2 * (1 - s) * s * by + s * s * cy + 4 * sin(pi * i / 23.0)) for (i, s) in enumerate(ss)]
    dust = [((1 - s) ** 2 * ax + 2 * (1 - s) * s * bx + s * s * cx, (1 - s) ** 2 * ay + 2 * (1 - s) * s * by + s * s * cy) for s in [sp - 0.3 + 0.27 * i / 19.0 for i in range(20)]]
    mA = 1.0 - 0.84 * dk
    pA = 1.0 - 0.9 * dk
    ds = ease(u, 9.62, 11.2)
    late = ease(u, 11.2, 15.8)
    ox = (905 + 14 * sin(0.8 * u)) * (1 - ds) + 720 * ds - 40 * late
    oy = (215 + 8 * cos(0.6 * u)) * (1 - ds) + 720 * ds + 30 * late
    osc = 0.62 + 1.55 * ds + 0.12 * late
    oang = atan2(1112 - 215, 505 - 905)
    span = 1.0 - 0.32 * ds + 0.06 * sin(tau * cycle(u, 1.6)) * (1 - ds)
    trail = [(-30 - 12 * j / 9.0 - 14 * sin(pi * j / 9.0) - (9 if j % 2 == 1 else 0), (-232 + 206 * j / 9.0) * span) for j in range(10)]
    wingA = [(18, -22), (34, -110 * span, 6, -200 * span, -30, -232 * span)] + trail[1:]
    wingB = [(18, 22), (34, 110 * span, 6, 200 * span, -30, 232 * span)] + [(x, -y) for (x, y) in trail[1:]]
    rads = [34, 27, 38, 30, 36, 25, 33, 39, 28, 35, 31]
    crum = [(r * cos(tau * i / 11.0), 0.86 * r * sin(tau * i / 11.0)) for (i, r) in enumerate(rads)]
    ring = [(cos(tau * i / 48.0), sin(tau * i / 48.0)) for i in range(49)]
    ta = ease(u, 6.2, 7.0) * (0.3 + 0.45 * dk)
    lr = 740 * L + 6
    la = 0.6 * (1 - ease(u, 8.98, 9.14))
    fl = ease(u, 8.9, 9.06) * (1 - ease(u, 9.06, 9.3))
    hb = 1.0 + 0.08 * sin(tau * cycle(u, 0.35))
    with vector_layer(img) as d:
        d.rect('0f1330/06081a', 0, 0, 1080, 1920)
        d.rect('4a4440/232028', 0, 0, 1080, 1920, a=0.55 * L)
        d.rect('9a9aa4/2a2c38', 0, 0, 1080, 1920, a=0.08 + 0.06 * L, k=4)
        for x0 in (360, 720):
            d.line('05060d', 4, *[(x0 + (9 if j % 4 == 1 else -9 if j % 4 == 3 else 0), 40.0 * j) for j in range(49)], a=0.45)
        for y0 in (480, 960, 1440):
            d.line('05060d', 4, *[(40.0 * j, y0 + (9 if j % 4 == 1 else -9 if j % 4 == 3 else 0)) for j in range(28)], a=0.45)
        d.oval('ffd9a0', 540, 1060, lr, lr * 0.9, a=la, k=3)
        d.oval('fff1d8', 540, 1060, lr * 0.35 + 4, lr * 0.32 + 4, a=la * 0.5, k=3)
        d.oval('fff4e0', 540, 1060, 10, a=fl, k=2)
        d.line('b9ad94', 7, *dust, a=0.12 * L)
        d.line('d8ccb0', 2, *dust, a=0.22 * L)
        for i in range(24):
            a0 = tau * i / 24.0
            d.line('ffb347', 2.5, *[(fx + 112 * cos(a0 + 0.05 * j), fy + 112 * sin(a0 + 0.05 * j)) for j in range(4)], a=ta)
        d.line('ff6a3a', 2.5, *[(cx + 96 * c, cy + 96 * s) for (c, s) in ring], a=ta)
        for q in range(4):
            a0 = pi * q / 2.0
            d.line('ff6a3a', 2.5, (cx + 84 * cos(a0), cy + 84 * sin(a0)), (cx + 108 * cos(a0), cy + 108 * sin(a0)), a=ta)
        for q in range(3):
            ph = cycle(u, 1.1, q / 3.0)
            rr = 38 + 150 * ph
            d.line('ffb347', 3.0 - 2.0 * ph, *[(px + rr * c, py + rr * 0.92 * s) for (c, s) in ring], a=0.5 * (1 - ph) * mv * ease(u, 5.6, 6.3))
        d.oval('000000', px + (px - 540) * 0.05 + 4, py + (py - 1060) * 0.05 + 6, 40, 33, a=0.4 * L, k=3)
        d.line('cfc5b0', 2.2, *rope, a=0.85 * L + 0.12)
        with d.group(px, py, r=sp * 7.0):
            d.shape('fbf3df/e9ddbd/b3a382', *crum, a=pA, k=2)
            d.shape('c6b791', (0, 0), crum[3], crum[4], crum[5], a=0.55 * pA)
            d.shape('bfae86', (0, 0), crum[8], crum[9], a=0.5 * pA)
            for i in range(0, 11, 2):
                d.line('9b8a69', 1.6, (crum[i][0] * 0.25, crum[i][1] * 0.3), crum[i], a=0.55 * pA)
            d.line('e2d8bf', 2.2, *crum + [crum[0]], a=0.12 + 0.3 * dk)
        with d.group(mx, my, r=ang, s=ms):
            d.oval('000000', 6, 9, 62, 30, a=0.4 * L, k=3)
            d.line('caa49e', 4.5, (-36, 0), (-74, wt * 0.3, -118, wt), a=mA)
            for (qx, qy, sg) in ((22, -20, 1), (22, 20, -1), (-20, -22, -1), (-20, 22, 1)):
                d.oval('d9a39c', qx + 7 * gt * sg, qy, 7, 5, a=mA)
            for sg in (-1, 1):
                d.oval('8d8b93', 30, 17 * sg, 11, 9, a=mA)
                d.oval('d99a9a', 31, 17 * sg, 6, 5, a=mA)
            d.shape('a9a8af/6e6d76/3a3942', (60, 0), (48, -10, 34, -24, 12, -25), (-14, -26, -40, -20, -44, 0), (-40, 20, -14, 26, 12, 25), (34, 24, 48, 10, 60, 0), a=mA, k=2)
            d.line('c8c6cd', 3, (-30, 0), (8, -3, 40, 0), a=0.3 * mA)
            for sg in (-1, 1):
                d.oval('07070b', 47, 8 * sg, 3, 2.4, a=mA)
                d.oval('ffffff', 47.8, 8 * sg - 0.6, 0.9, a=0.8 * mA * L)
                d.line('e9e7ee', 1.0, (54, 4 * sg), (76, 15 * sg), a=0.55 * mA)
                d.line('e9e7ee', 1.0, (54, 3 * sg), (78, 6 * sg), a=0.55 * mA)
            d.oval('e79a9a', 60, 0, 3, a=mA)
            d.oval('ff5a24', 6, 0, 78 * hb, 60 * hb, a=0.55 * dk, k=3)
            d.oval('ffc080/ff4a1c/7a1006', 6, 0, 24 * hb, 20 * hb, a=dk, k=2)
        sa = 0.5 * L + 0.42 * dk
        with d.group(ox, oy, r=oang, s=osc):
            d.shape('03040a', *wingA, a=sa)
            d.shape('03040a', *wingB, a=sa)
            d.shape('03040a', (-56, -16), (-92, -22), (-98, 0), (-92, 22), (-56, 16), a=sa)
            d.oval('03040a', 0, 0, 64, 34, a=sa)
            d.oval('03040a', 48, -13, 24, a=sa)
            d.oval('03040a', 48, 13, 24, a=sa)
            d.shape('03040a', (40, -30), (84, 0), (40, 30), a=sa)
            d.line('7a86ff', 1.4, *wingA, a=0.22 * dk)
            d.line('7a86ff', 1.4, *wingB, a=0.22 * dk)
            for sg in (-1, 1):
                hd = tau * cycle(u - 0.03 * (sg + 1), 1.0)
                d.line('ffb347', 1.6, *[(50 + 9 * c, 46 * sg + 9 * s) for (c, s) in ring], a=0.35 + 0.3 * dk)
                d.line('ffb347', 1.6, (50, 46 * sg), (50 + 7 * cos(hd), 46 * sg + 7 * sin(hd)), a=0.35 + 0.3 * dk)
                d.rect('ffb347', 48, 46 * sg - 13, 4, 3, a=0.35 + 0.3 * dk)
    if dk > 0.5 and u > 9.3:
        blit(img, text('tiếng sột soạt', BV_XBOLD, 34, (255, 190, 110)), 760, 1112)
        blit(img, text('thân chuột', BV_XBOLD, 34, (255, 120, 80)), 560, 1520)
