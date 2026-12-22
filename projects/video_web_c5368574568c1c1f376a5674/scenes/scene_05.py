from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    s = ease(u, 1.44, 2.4)
    m = ease(u, 8.9, 9.9)
    cy = 880 + 230 * m
    by = 1130 + 270 * m
    a = -0.2 * ease(u, 14.9, 15.9)
    v = 480.0
    R = 185.0
    Px = -240.0 * s
    Py = -430.0
    dP = sqrt(Px * Px + Py * Py)
    ph = atan2(Py, Px)
    b = atan2(sqrt(max(0.0, dP * dP - R * R)), R)
    eL = a - pi
    eR = a
    qa = max(ph - b, eL)
    qb = min(ph + b, eR)
    TLx = R * cos(qa)
    TLy = R * sin(qa)
    TRx = R * cos(qb)
    TRy = R * sin(qb)
    sL = max(1.0, sqrt((TLx - Px) ** 2 + (TLy - Py) ** 2))
    sR = max(1.0, sqrt((TRx - Px) ** 2 + (TRy - Py) ** 2))
    aL = R * (qa - eL)
    aR = R * (eR - qb)
    ll = sL + aL
    rl = sR + aR
    tl = ll / v
    tr = rl / v
    lp = [(Px, Py), (TLx, TLy)] + ([(R * cos(qa - (qa - eL) * i / 16), R * sin(qa - (qa - eL) * i / 16)) for i in range(1, 17)] if aL > 3 else [])
    rp = [(Px, Py), (TRx, TRy)] + ([(R * cos(qb + (eR - qb) * i / 16), R * sin(qb + (eR - qb) * i / 16)) for i in range(1, 17)] if aR > 3 else [])
    E = [2.5 + 2.4 * j for j in range(6)]
    el = max([-99.0] + [e for e in E if e <= u])
    gl = max([0.0] + [max(0.0, 1 - (u - e - tl) / 0.9) for e in E if u >= e + tl])
    gr = max([0.0] + [max(0.0, 1 - (u - e - tr) / 0.9) for e in E if u >= e + tr])
    hl = tau * (min(u, el + tl) - el) / 1.8 if el > 0 else 0.0
    hr = tau * (min(u, el + tr) - el) / 1.8 if el > 0 else 0.0
    fl = ease(u, 8.1, 8.4) * (1 - ease(u, 8.9, 9.6))
    dv = ease(u, 2.5 + tr, 2.8 + tr)
    x0 = 300
    k = 333.0
    bl = k * max(0.0, min(u - el, tl)) if el > 0 else 0.0
    br = k * max(0.0, min(u - el, tr)) if el > 0 else 0.0
    sp = 4 * s * (1 - s)
    xa = min(1.0, ease(u, 3.9, 4.6) * (1 - 0.4 * ease(u, 9.0, 10.0)) + 0.4 * fl)
    ext = [(Px + (TRx - Px) * x / sR if x <= sR else R * cos(qb + (x - sR) / R), Py + (TRy - Py) * x / sR if x <= sR else R * sin(qb + (x - sR) / R)) for x in [ll + (rl - ll) * i / 20 for i in range(21)]] if rl - ll > 6 else []
    heart = ((0, -25), (-55, -75, -165, -40, -150, -110), (-140, -150, -60, -170, 0, -182), (60, -170, 140, -150, 150, -110), (165, -40, 55, -75, 0, -25))
    paper = ((-38, -28), (-12, -44), (18, -36), (42, -14), (36, 18), (10, 42), (-22, 36), (-44, 10))
    specks = [(-90, -20), (-40, 10), (30, -10), (85, 20), (-110, 50), (0, 60), (60, 75), (-60, 90), (110, -40), (-20, -60)]
    with vector_layer(img) as d:
        d.rect('04060d/0a0f1c/121a2c', 0, 0, 1080, 1920)
        d.rect('1c2230/0b0f18', 0, 0, 1080, 1920, a=0.35, k=4)
        for i in range(60):
            d.oval('1d2536', 60 + i * 173 % 960, 120 + i * 331 % 1700, 4 + i % 4, a=0.35)
        d.line('2a3550', 3, *[(540 + 500 * cos(i * tau / 90), cy - 150 + 560 * sin(i * tau / 90)) for i in range(91)], a=0.6)
        with d.group(540, cy):
            d.oval('ffb347', Px, Py, 190, a=0.38, k=3)
            for e in E:
                r = v * (u - e)
                if 0 < r < 700:
                    d.line('ffc061', 3, *[(Px + r * cos(i * tau / 72), Py + r * sin(i * tau / 72)) for i in range(73)], a=0.45 * (1 - r / 700))
            d.line('8a5a20', 5, *lp, a=0.6)
            d.line('8a5a20', 5, *rp, a=0.6)
            if len(ext) > 1 and s > 0.99 and (xa > 0.01):
                d.line('9fe3ff', 7, *ext, a=xa)
            for e in E:
                for j in range(5):
                    x = v * (u - e) - 14 * j
                    if 0 <= x <= ll:
                        qx = Px + (TLx - Px) * x / sL if x <= sL else R * cos(qa - (x - sL) / R)
                        qy = Py + (TLy - Py) * x / sL if x <= sL else R * sin(qa - (x - sL) / R)
                        d.oval('fff0c0/ffb347', qx, qy, 11 - 1.6 * j, a=1 - 0.18 * j, k=2)
                    if 0 <= x <= rl:
                        qx = Px + (TRx - Px) * x / sR if x <= sR else R * cos(qb + (x - sR) / R)
                        qy = Py + (TRy - Py) * x / sR if x <= sR else R * sin(qb + (x - sR) / R)
                        d.oval('fff0c0/ffb347', qx, qy, 11 - 1.6 * j, a=1 - 0.18 * j, k=2)
            if sp > 0.02:
                for j in range(3):
                    d.line('ffe2b0', 3, (Px + 52 + 12 * j, Py - 22 + 22 * j), (Px + 52 + 12 * j + 130 * sp, Py - 22 + 22 * j), a=0.5 * sp)
            d.oval('000000', Px + 6, Py + 14, 46, 38, a=0.55, k=3)
            with d.group(Px, Py, r=0.5 * s):
                d.shape('fff3dc/e6d2b0/b8a07c', *paper)
                d.line('a88c64', 2, (-30, -10), (-4, 2), (24, -22), a=0.8)
                d.line('a88c64', 2, (-14, 30), (2, 4), (30, 10), a=0.8)
                d.line('fff8ea', 2, (-10, -38), (14, -30), (36, -12), a=0.7)
            with d.group(0, 0, r=a):
                d.oval('000000', 0, 40, 200, 180, a=0.5, k=3)
                d.oval('5c4a36/2e241a', 0, 115, 200, 75)
                d.oval('e0b77a/9b7445/4a3520', 0, 10, 172, 155)
                for x in (-100, -60, -20, 20, 60, 100):
                    d.line('5e4528', 3, (x, 30), (x * 1.1, 120), a=0.5)
                for (x, y) in specks:
                    d.oval('3a2a1a', x, y, 3, a=0.8)
                d.shape('f4ead8/e2cfae/b89a72', *heart)
                d.line('8c6a3e', 6, *heart, a=0.9)
                d.oval('120c0a', -52, -128, 20, 9)
                d.oval('120c0a', 52, -128, 20, 9)
                d.shape('e6d2b0/a08460', (-11, -168), (0, -202), (11, -168))
                d.oval('2a1a10', -178, -4, 9, 24)
                d.oval('2a1a10', 178, 6, 9, 24)
                for (sx, g, h) in ((-1, gl, hl), (1, gr, hr)):
                    with d.group(260 * sx, 10):
                        d.oval('9fe3ff', 0, 0, 95, a=0.6 * g, k=3)
                        d.line('4a5468', 5, (-44 * sx, -4), (-76 * sx, -9))
                        d.rect('6b7486/3a4252', -9, -62, 18, 16)
                        d.oval('39414f/1a1f29', 0, 0, 48)
                        d.oval('eef7ff/9fe3ff/3e7a95', 0, 0, 39, a=0.18 + 0.82 * g, k=2)
                        d.oval('0d1118', 0, 0, 39, a=0.55 * (1 - g))
                        for i in range(12):
                            d.line('1a2230', 3, (32 * sin(i * tau / 12), -32 * cos(i * tau / 12)), (38 * sin(i * tau / 12), -38 * cos(i * tau / 12)), a=0.7)
                        d.line('ff7a3a', 4, (0, 0), (32 * sin(h), -32 * cos(h)))
                        d.oval('ff7a3a', 0, 0, 5)
        for (row, ln, g) in ((0, bl, gl), (1, br, gr)):
            y = by + 56 * row
            d.rect('1a2232', x0, y, 600, 22, a=0.9)
            if ln > 1:
                d.rect('ffd27a/ff9d2e', x0, y, ln, 22, k=1)
            d.oval('9fe3ff', x0 + ln, y + 11, 16, a=0.8 * g, k=3)
        if dv > 0.01:
            d.rect('9fe3ff', x0 + k * tl, by + 56, k * (tr - tl), 22, a=dv * (0.55 + 0.45 * fl))
            d.line('9fe3ff', 3, (x0 + k * tl, by - 6), (x0 + k * tl, by + 84), a=0.85 * dv)
            d.line('9fe3ff', 3, (x0 + k * tr, by + 50), (x0 + k * tr, by + 84), a=0.85 * dv)
    blit(img, text('tai trái', BV_XBOLD, 36, (255, 214, 140)), 200, int(by + 11))
    blit(img, text('tai phải', BV_XBOLD, 36, (255, 214, 140)), 200, int(by + 67))
    if dv > 0.5:
        blit(img, text('độ trễ', BV_XBOLD, 34, (159, 227, 255)), int(x0 + k * (tl + tr) / 2), int(by - 26))
        blit(img, text('hình tua chậm', BV_XBOLD, 28, (170, 180, 200)), 860, int(by - 26))
