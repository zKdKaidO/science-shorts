from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    dv = 0.85 * ease(u, 0.0, 5.4) + 0.15 * ease(u, 6.9, 8.3)
    S = -317.0 + 2067.0 * dv
    F = 2600.0
    sy = -S
    fy = F - S
    pr = ease(u, 5.18, 6.3)
    pc = 1310.0 - 310.0 * ease(u, 6.9, 8.3)
    R = 150.0
    g = 0.75 + 0.25 * sin(tau * cycle(u, 1.6))
    E = [(-95, -116), (-86, -70), (-92, -20), (-80, 30), (-85, 80), (-80, 127)]
    ER = [(-x, y) for (x, y) in E]
    a0 = atan2(127.0, -80.0)
    a1 = atan2(-116.0, -95.0) + tau
    arc = [(R * cos(a0 + (a1 - a0) * i / 12.0), R * sin(a0 + (a1 - a0) * i / 12.0)) for i in range(1, 12)]
    arcR = [(-x, y) for (x, y) in arc]
    crack = E + [(-x, y) for (x, y) in E[::-1]]
    base = 24 + 10 * ease(u, 0.0, 2.6) + 3 * sin(tau * cycle(u, 0.9)) * (1 - pr)
    rb = base * (1 - 0.92 * ease(u, 5.5, 7.4))
    ba = 1 - ease(u, 7.1, 7.5)
    ao = 1 - ease(u, 4.9, 5.4)
    ai = ease(u, 5.18, 5.6) * (1 - 0.55 * ease(u, 9.0, 10.0))
    with vector_layer(img) as d:
        d.rect('2b7aa3/0d3a57/04141f', 0, 0, 1080, 1920)
        d.rect('01070d', 0, 0, 1080, 1920, a=0.7 * dv)
        if sy > 0:
            d.rect('0a1622/183750', 0, 0, 1080, sy)
        if sy > -700:
            for i in range(5):
                x0 = 110 + 210 * i + 30 * sin(0.7 * u + i)
                d.shape('d8f3ff', (x0 - 18, sy), (x0 + 34, sy), (x0 + 150, sy + 720), (x0 + 40, sy + 720), a=0.07 * (1 - dv))
        if -30 < sy < 1950:
            d.line('d6f2ff', 4, *[(60 * i - 30, sy + 7 * sin(0.55 * i + 2.2 * u)) for i in range(20)], a=0.85)
        top = max(sy, -20.0)
        if fy > top:
            d.rect('a8d8f5/7fb8e6/3d78a8', 400, top, 280, fy - top, a=0.08 + 0.14 * dv)
            d.line('a8d8f5', 2, (400, top), (400, fy), a=0.35)
            d.line('a8d8f5', 2, (680, top), (680, fy), a=0.35)
        for j in range(1, 22):
            yy = F - (F - F * j / 22.0) * (1 - 0.18 * pr) - S
            if -10 < yy < min(1930.0, fy - 6):
                d.line('d4ecfa', 2 + 3 * j / 22.0, (404, yy), (676, yy), a=0.12 + 0.45 * j / 22.0)
        if pr > 0:
            for j in range(4):
                ph = ((u - 5.18) * 150 + 110 * j) % 440
                yy = 260 + ph
                fa = pr * 0.8 * max(0.0, min(1.0, ph / 60.0, (440 - ph) / 60.0))
                if yy < fy - 40 and fa > 0:
                    d.line('7fb8e6', 10, (496, yy - 34), (540, yy), (584, yy - 34), a=fa)
        if fy < 1960:
            bot = max(1960.0, fy + 400)
            rock = [(-20, fy + 30), (200, fy + 12), (390, fy + 26), (498, fy), (528, fy + 250), (552, fy + 250), (582, fy), (700, fy + 22), (880, fy + 6), (1100, fy + 28), (1100, bot), (-20, bot)]
            d.shape('4a3436/2a1d20/120c0e', *rock)
            for j in range(6):
                yy = fy + 110 + 115 * j
                d.line('5e4446', 3, (-20, yy), (470, yy + 14 * sin(j)), a=0.4)
                d.line('5e4446', 3, (610, yy + 10 * sin(j + 1)), (1100, yy + 8), a=0.4)
            d.oval('ff5a1f', 540, fy + 170, 160, 240, a=0.5 * g, k=3)
            d.shape('2a86b8/14506f', (498, fy), (582, fy), (552, fy + 250), (528, fy + 250), a=0.9)
            d.line('ff8a3a', 5, (498, fy), (528, fy + 250), a=0.9 * g)
            d.line('ff8a3a', 5, (582, fy), (552, fy + 250), a=0.9 * g)
            d.line('7a6660', 4, *rock[0:4], a=0.8)
            d.line('7a6660', 4, *rock[6:10], a=0.8)
        with d.group(540, pc):
            d.oval('000000', 0, 14, R + 34, a=0.55, k=3)
            d.oval('1f6a8f/0c2c42', 0, 0, R)
            d.oval('ff7a30', 0, 40, 95, 150, a=0.2 * g, k=3)
            d.shape('2a1412/7a2412/ff6a26', *E + arc, k=1)
            d.shape('ff6a26/7a2412/2a1412', *ER + arcR, k=1)
            d.line('ffb45a', 4, *E, a=0.85 * g)
            d.line('ffb45a', 4, *ER, a=0.85 * g)
            d.line('3a1712', 3, (-140, -34), (-118, -12), (-108, 22), a=0.7)
            d.line('3a1712', 3, (132, 40), (112, 58), (104, 92), a=0.7)
            fl = ease(u, 9.4, 10.2)
            if fl > 0:
                for i in range(6):
                    yy = -110 + ((u - 9.4) * 70 + 41 * i) % 220
                    d.oval('cfefff', -50 + 20 * i + 6 * sin(3 * u + i), yy, 3.2, a=0.65 * fl)
            lw = ease(u, 13.6, 14.4)
            if lw > 0:
                d.shape('8fd8ff/3f9ccc', *crack, a=0.35 * lw)
                d.line('dff6ff', 3, *crack + crack[:1], a=0.7 * lw)
            if ba > 0 and rb > 1:
                d.oval('e8f8ff/8cc8e8/2f6f92', 0, 0, rb, a=0.55 * ba, k=2)
                d.line('e6f7ff', 2.5, *[(rb * cos(tau * i / 24.0), rb * sin(tau * i / 24.0)) for i in range(25)], a=0.9 * ba)
                d.oval('ffffff', -rb * 0.35, -rb * 0.35, rb * 0.22 + 1, a=0.8 * ba)
            p = ease(u, 7.1, 7.7)
            if 0 < p < 1:
                d.line('e6f7ff', 2, *[((6 + 40 * p) * cos(tau * i / 24.0), (6 + 40 * p) * sin(tau * i / 24.0)) for i in range(25)], a=0.6 * (1 - p))
            gl = 14 + 6 * sin(tau * cycle(u, 0.9))
            for i in range(8):
                an = tau * i / 8.0 + 0.39
                ca = cos(an)
                sa = sin(an)
                if ao > 0:
                    r0 = rb + 6
                    r1 = r0 + gl
                    d.line('bfeeff', 4, (r0 * ca, r0 * sa), (r1 * ca, r1 * sa), a=ao)
                    d.shape('bfeeff', (r1 * ca - 6 * sa, r1 * sa + 6 * ca), (r1 * ca + 6 * sa, r1 * sa - 6 * ca), ((r1 + 10) * ca, (r1 + 10) * sa), a=ao)
                if ai > 0:
                    r1 = max(rb, 8.0) + 8 + 3 * sin(tau * cycle(u, 0.6))
                    r0 = r1 + 30
                    d.line('7fb8e6', 5, (r0 * ca, r0 * sa), ((r1 + 9) * ca, (r1 + 9) * sa), a=ai)
                    d.shape('7fb8e6', ((r1 + 10) * ca - 6 * sa, (r1 + 10) * sa + 6 * ca), ((r1 + 10) * ca + 6 * sa, (r1 + 10) * sa - 6 * ca), (r1 * ca, r1 * sa), a=ai)
            if pr > 0:
                d.line('7fb8e6', 12, (0, -148), (0, -112), a=0.9 * pr)
                d.shape('7fb8e6', (-16, -114), (16, -114), (0, -92), a=0.9 * pr)
            d.line('000000', 10, *[((R - 4) * cos(tau * i / 48.0), (R - 4) * sin(tau * i / 48.0)) for i in range(49)], a=0.35)
            d.line('2c353b', 22, *[((R + 7) * cos(tau * i / 48.0), (R + 7) * sin(tau * i / 48.0)) for i in range(49)])
            d.line('8a9aa3', 8, *[((R + 7) * cos(tau * i / 48.0), (R + 7) * sin(tau * i / 48.0)) for i in range(49)])
            d.line('e3eef2', 3, *[((R + 9) * cos(3.6 + 1.3 * i / 12.0), (R + 9) * sin(3.6 + 1.3 * i / 12.0)) for i in range(13)], a=0.6)
            for i in range(8):
                d.oval('b8c4ca/4a565c', (R + 8) * cos(tau * i / 8.0 + 0.2), (R + 8) * sin(tau * i / 8.0 + 0.2), 4.5, k=2)
    if sy > 240:
        blit(img, text('mặt biển', BV_XBOLD, 40, (214, 242, 255)), 860, int(sy + 44))
