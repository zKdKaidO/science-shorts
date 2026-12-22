from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    k = ease(u, 0.0, 2.4)
    yb = 600 + 160 * k
    yf = 1300 - 260 * k
    T = 130 * k
    sk = 60 * k
    xr = 1140 - 140 * k
    rr = 0.9 - 0.52 * k
    msy = 0.8 + 0.2 * k
    g = cycle(u, 0.55)
    mx0 = 330 - 2.5 * u
    mx = mx0 - sk * 0.5
    my = yb + (yf - yb) * 0.5
    px = mx0 + 430 - sk * 0.62
    py = yb + (yf - yb) * 0.62
    footA = (1 - 0.45 * ease(u, 6.8, 10.09)) * (1 - ease(u, 10.09, 11.6))
    paperA = 0.22 + 0.78 * ease(u, 11.98, 12.8)
    s = ease(u, 11.98, 15.2)
    cx = mx + 205
    cy = max(my, py) + 24
    sx = (1 - s) ** 2 * mx + 2 * (1 - s) * s * cx + s * s * px
    sy = (1 - s) ** 2 * my + 2 * (1 - s) * s * cy + s * s * py
    smell = 1 - ease(u, 0.4, 2.6)
    bk = ease(u, 15.2, 15.9)
    tw = ease(u, 16.2, 17.45)
    with vector_layer(img) as d:
        d.rect('0a0c1e/070814/04050c', 0, 0, 1080, 1920)
        d.oval('1d2140/0a0c1e', 540, yb, 720, 240, a=0.55, k=3)
        d.rect('0d0e1c/050509', 0, yf + T, 1080, 1920 - yf - T)
        d.shape('454755/30323e', (-60, yb), (xr, yb), (xr - sk, yf), (-60 - sk, yf))
        d.shape('3c3e4a/2a2c36', (-60, yb), (xr, yb), (xr - sk, yf), (-60 - sk, yf), a=0.35, k=4)
        for i in range(260):
            f = i * 0.56984 % 1
            x = -60 + i * 0.754877 % 1 * (xr + 60) - sk * f
            rad = (1.2 + i % 4 * 0.6) * (0.55 + 0.45 * f)
            d.oval('14151d', x, yb + (yf - yb) * f, rad, rad * max(rr, 0.4), a=0.45)
        if k > 0.02:
            d.shape('3a3b47/22232c', (xr - sk, yf), (xr, yb), (xr, yb + T), (xr - sk, yf + T))
            d.shape('6e7080/4a4c5a/262731', (-60 - sk, yf), (xr - sk, yf), (xr - sk, yf + T), (-60 - sk, yf + T))
            for i in range(170):
                x = -60 - sk + i * 0.618034 % 1 * (xr + 60)
                y = yf + 9 + i * 0.414214 % 1 * max(T - 18, 0)
                rad = (2.4 + i * 7 % 5 * 1.5) * k
                d.oval('07080c/1c1d26', x, y, rad * 1.25, rad, a=0.85, k=2)
                d.oval('9a9cb0', x, y + rad * 0.6, rad * 0.85, rad * 0.28, a=0.3 * k)
            d.line('a4a6b8', 2, (-60 - sk, yf), (xr - sk, yf), a=0.5 * k)
            d.line('ffc870', 3, (px - 240, yf), (px + 240, yf), a=0.35 * paperA * k)
        d.oval('ffc870/c07a28', px, py, 320, 320 * rr, a=0.3 * paperA, k=3)
        d.oval('ff6a3a/a02810', mx, my - 6, 160, 160 * rr, a=0.32, k=3)
        d.oval('040408', mx + 10, my + 4, 100, 24 * msy, a=0.6, k=3)
        d.oval('040408', px, py + 6, 56, 14, a=0.6, k=3)
        if tw > 0:
            d.oval('020205', px, py, 210 - 70 * tw, (210 - 70 * tw) * rr, a=0.5 * tw, k=3)
        if smell > 0.01:
            for (j, rad) in enumerate((84, 124, 164)):
                d.line('8fdc8a', 4, *[(mx + rad * cos(tau * i / 56), my + rad * rr * sin(tau * i / 56)) for i in range(57)], a=smell * (0.7 - 0.15 * j))
        for (j, rad) in enumerate((60, 100, 140)):
            d.line('ff6a3a', 5, *[(mx + rad * cos(tau * i / 56), my + rad * rr * sin(tau * i / 56)) for i in range(57)], a=0.85 - 0.18 * j)
        for i in range(30):
            t0 = i / 30.0
            t1 = t0 + 0.55 / 30
            if t1 < s:
                d.line('ffe2a8', 3, ((1 - t0) ** 2 * mx + 2 * (1 - t0) * t0 * cx + t0 * t0 * px, (1 - t0) ** 2 * my + 2 * (1 - t0) * t0 * cy + t0 * t0 * py), ((1 - t1) ** 2 * mx + 2 * (1 - t1) * t1 * cx + t1 * t1 * px, (1 - t1) ** 2 * my + 2 * (1 - t1) * t1 * cy + t1 * t1 * py), a=0.7)
        for j in range(5):
            ph = cycle(u + j / 5.0, 1.4)
            rad = 24 + 240 * ph
            d.line('ffc870', 4, *[(px + rad * cos(tau * i / 56), py + rad * rr * sin(tau * i / 56)) for i in range(57)], a=paperA * (1 - ph) * 0.75)
        for (fx, fp) in zip((-48, -22, 26, 52), (0.0, 0.5, 0.5, 0.0)):
            for j in range(3):
                ph = cycle(u + j / 3.0 + fp * 0.3, 0.9)
                rad = 10 + 70 * ph
                a = footA * (1 - ph) * 0.6
                if a > 0.01:
                    d.line('ffc870', 3, *[(mx + fx + rad * cos(tau * i / 40), my + rad * rr * sin(tau * i / 40)) for i in range(41)], a=a)
        for (j, rad) in enumerate((72, 112, 152)):
            d.line('ffc870', 5, *[(sx + rad * cos(tau * i / 56), sy + rad * rr * sin(tau * i / 56)) for i in range(57)], a=0.9 - 0.18 * j)
        d.oval('fff0c8/ffc870', sx, sy, 9, 9 * max(rr, 0.5), a=0.95, k=2)
        d.oval('fff0e0/ff6a3a', mx, my, 8, 8 * max(rr, 0.5), a=0.9, k=2)
        d.line('c8a49c', 5, (mx + 70, my - 26 * msy), (mx + 150, my + 2, mx + 205, my - 4))
        d.line('e6dcc6', 2, (mx + 205, my - 4), ((mx + 205 + px - 40) * 0.5, max(my, py) + 16, px - 40, py - 12), a=0.9)
        with d.group(px, py - 16, r=0.05 * sin(u * 7.3)):
            d.shape('fbf3e0/d9ccae/9c8c6c', (-40, 8), (-30, -22), (-6, -34), (14, -26), (36, -30), (44, -4), (38, 18), (10, 26), (-18, 20))
            d.line('8a7a5c', 1.5, (-30, -22), (0, -4), (38, 18))
            d.line('8a7a5c', 1.5, (-6, -34), (0, -4), (-18, 20))
            d.line('8a7a5c', 1.5, (14, -26), (8, 4), (44, -4))
            d.line('ffc870', 2.5, (-40, 8), (-30, -22), (-6, -34), (14, -26), (36, -30), (44, -4), a=0.55 * paperA)
        with d.group(mx, my, sy=msy):
            for (fx, fp) in zip((-48, -22, 26, 52), (0.0, 0.5, 0.5, 0.0)):
                lift = max(0.0, sin(tau * (g + fp))) * 7
                d.oval('0e0f17', fx, 3, 15, 2 + 3 * (1 - lift / 7), a=0.55 * k)
            d.oval('c2b4a6/8a786a/3e322c', 10, -42, 80, 42)
            d.oval('a89888/6e5e52', 42, -40, 46, 36)
            d.oval('ff7a3a', 10, -42, 92, 54, a=0.18, k=3)
            d.shape('c8b8aa/8a786a', (-50, -70), (-95, -62, -128, -34), (-132, -24), (-118, -12, -80, -10), (-48, -14))
            d.oval('e3b5aa/9c6a62', -62, -74, 17, 21)
            d.oval('f2c6be', -62, -73, 10, 13, a=0.8)
            d.oval('0a0808', -98, -44, 5, 5)
            d.oval('ffe8c0', -97, -46, 1.6)
            d.oval('e88a8a', -131, -25, 4.5, 4)
            d.line('e8dccc', 1.2, (-122, -30), (-154, -44), a=0.6)
            d.line('e8dccc', 1.2, (-122, -26), (-158, -26), a=0.6)
            d.line('e8dccc', 1.2, (-122, -22), (-152, -10), a=0.6)
            d.line('ffc870', 3, (30, -82), (72, -78, 92, -48), a=0.55 * paperA)
            for (fx, fp) in zip((-48, -22, 26, 52), (0.0, 0.5, 0.5, 0.0)):
                lift = max(0.0, sin(tau * (g + fp))) * 7
                d.line('9a8678', 7, (fx + 4, -26), (fx - 2, -5 - lift))
                d.oval('e6bcb2/a87a70', fx - 5, -3 - lift, 11, 5)
        for j in range(3):
            ph = cycle(u + j / 3.0, 1.6)
            y0 = my - 90 - 80 * ph
            d.line('ff7a3a', 3, *[(mx - 30 + 30 * j + 8 * sin(tau * (i / 12.0 + ph)), y0 - i * 4) for i in range(13)], a=0.4 * (1 - ph))
        for j in range(4):
            ph = cycle(u + j / 4.0, 1.4)
            rad = 30 + 200 * ph
            d.line('ffc870', 3, *[(px + rad * cos(pi + pi * i / 32), py - 20 + rad * 0.85 * sin(pi + pi * i / 32)) for i in range(33)], a=paperA * (1 - ph) * 0.3)
        if tw > 0:
            for (j, rot) in enumerate((-0.32, 0.0, 0.32)):
                with d.group(px + (j - 1) * 46, -200 + 560 * tw, r=rot):
                    d.shape('3a3044/120e18', (-16, -160), (16, -160), (18, -10, 8, 40), (-2, 80, -30, 104), (-12, 60, -16, 0))
                    d.line('ffc870', 2, (12, -20), (6, 50, -26, 100), a=0.45 * tw)
        if bk > 0:
            d.line('efe4cc', 3, (mx, 700), (mx + (px - mx) * bk, 700), a=0.85)
            d.line('efe4cc', 3, (mx, 686), (mx, 714), a=0.85)
            d.line('ff6a3a', 2, (mx, 716), (mx, my - 96), a=0.4 * bk)
            if bk > 0.97:
                d.line('efe4cc', 3, (px, 686), (px, 714), a=0.85)
                d.line('ffc870', 2, (px, 716), (px, py - 60), a=0.4)
    if u > 15.5:
        blit(img, text('NHIỆT', BV_XBOLD, 40, (255, 130, 84)), int(mx), 650)
        blit(img, text('ÂM', BV_XBOLD, 40, (255, 200, 112)), int(px), 650)
