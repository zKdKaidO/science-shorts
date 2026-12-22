from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    (Px, Py) = (540.0, 520.0)
    (Mx, My) = (250.0, 1270.0)
    q = ease(u, 0.0, 0.88)
    hit = 1.0 if u >= 0.88 else 0.0
    p = ease(u, 7.84, 9.6)
    top = 1.0 - p
    f1 = ease(u, 1.92, 3.04)
    f2 = ease(u, 4.58, 5.62)
    L = sqrt((Mx - Px) ** 2 + (My - Py) ** 2)
    (ux, uy) = ((Mx - Px) / L, (My - Py) / L)
    (nx, ny) = (-uy, ux)
    ph = [cycle(u + i * 0.25, 1.0) for i in range(4)]
    wa = top * (1.0 - ease(u, 0.88, 1.5))
    oa = top * (1.0 - 0.45 * ease(u, 1.2, 1.9))
    so = 1.0 + 0.7 * (1.0 - q)
    fx = Px + 180.0 * (1.0 - q)
    fy = Py - 260.0 * (1.0 - q)
    rf = ease(u, 0.88, 1.4)
    mm = ease(u, 3.92, 4.22)
    c2 = ease(u, 7.08, 7.3) * (1.0 - ease(u, 7.5, 7.84))
    r2 = 150.0 - 100.0 * f2
    lw = [(-30, -150), (-140, -205), (-255, -178), (-305, -132), (-250, -122), (-275, -96), (-212, -96), (-225, -70), (-150, -80), (-40, -88)]
    rw = [(-x, y) for (x, y) in lw]
    pp = [(-34, -26), (-8, -34), (18, -24), (36, -30), (30, -4), (38, 20), (12, 30), (-14, 24), (-36, 30), (-30, 4)]
    toes = ((-34, 6), (-12, 20), (12, 20), (34, 6))
    with vector_layer(img) as d:
        d.rect('03050c/0a0f1f/04060d', 0, 0, 1080, 1920, k=0)
        if top > 0.01:
            with d.group(540, 1400, sy=top, anchor=(540, 1400)):
                d.rect('1c202b/12151d', 70, 300, 940, 1360, a=top)
                d.rect('30343f/14171f', 70, 300, 940, 1360, k=4, a=0.45 * top)
                [d.line('262b3a', 2, (70, 300 + i * 85), (1010, 300 + i * 85), a=0.3 * top) for i in range(17)]
                d.line('8d93a3', 2, (Mx - 70 * ux, My - 70 * uy), (630, 900, Px + 30 * ux, Py + 30 * uy), a=0.7 * top)
                [d.line('ffb347', 4, *[(Px + (34 + 170 * c) * cos(tau * j / 48), Py + (34 + 170 * c) * sin(tau * j / 48)) for j in range(49)], a=wa * (1.0 - c)) for c in ph]
                d.oval('000000', Px + 6, Py + 10, 46, 36, k=3, a=0.6 * top)
                with d.group(Px, Py, r=0.2):
                    d.shape('fbf4df/ddd0ac/968260', *pp, a=top)
                    d.line('a8987a', 2, (-24, -12), (4, 2), (22, -14), a=top)
                    d.line('a8987a', 2, (-10, 22), (4, 2), (28, 16), a=top)
                d.oval('ffe3a6/ff6a2a/4a0e06', Mx, My, 110, 84, k=2, a=0.85 * top)
                with d.group(Mx, My, r=atan2(uy, ux)):
                    d.line('b4462c', 4, (-50, 0), (-95, 14, -135, -18), a=top)
                    d.shape('e0704a/a43a20/5c1a0c', (-50, 0), (-48, -32, 30, -34, 48, -10), (72, 0), (30, 34, -48, 32, -50, 0), a=top)
                    d.oval('f0907a', 36, -20, 11, a=top)
                    d.oval('f0907a', 36, 20, 11, a=top)
                    d.oval('1a0a06', 62, -6, 3, a=top)
                d.oval('000000', Px + 70 + 200 * (1.0 - q), Py - 60 - 200 * (1.0 - q), 150, 100, k=3, a=0.45 * top)
                [d.line('fff2c0', 3, (Px + 36 * cos(tau * j / 8 + 0.2), Py + 36 * sin(tau * j / 8 + 0.2)), (Px + 58 * cos(tau * j / 8 + 0.2), Py + 58 * sin(tau * j / 8 + 0.2)), a=hit * top) for j in range(8)]
                with d.group(fx, fy, r=0.55, s=so):
                    d.shape('9c7c56/6e5438/3a2a1a', *lw, a=oa)
                    d.shape('9c7c56/6e5438/3a2a1a', *rw, a=oa)
                    [d.line('cdb894', 2, (-70 - 45 * i, -96), (-80 - 45 * i, -170 + 8 * i), a=0.6 * oa) for i in range(4)]
                    [d.line('cdb894', 2, (70 + 45 * i, -96), (80 + 45 * i, -170 + 8 * i), a=0.6 * oa) for i in range(4)]
                    d.oval('c4a47a/8a6a48/4a3626', 0, -115, 52, 82, k=2, a=oa)
                    d.oval('d6bc92/9a7a54', 0, -205, 44, 40, k=2, a=oa)
                    d.line('cfc0a0', 12, (0, -72), (0, -42), a=oa)
                    [d.line('cfc0a0', 9, (0, -42), (x, y), a=oa) for (x, y) in toes]
                    [d.line('231a12', 4, (x, y), (x * 1.2, y + 12), a=oa) for (x, y) in toes]
                [d.line('ffe186', 3, (Px + 110 * cos(tau * j / 36), Py + 110 * sin(tau * j / 36)), (Px + 110 * cos(tau * (j + 0.5) / 36), Py + 110 * sin(tau * (j + 0.5) / 36)), a=0.7 * hit * top) for j in range(36)]
                d.line('fff6d0', 4, *[(Px + (40 + 120 * rf) * cos(tau * j / 48), Py + (40 + 120 * rf) * sin(tau * j / 48)) for j in range(49)], a=hit * top * (1.0 - rf))
                if f1 > 0:
                    d.line('ff7a4a', 4, (Px, Py), (Px + f1 * (Mx - Px), Py + f1 * (My - Py)), a=top)
                    [d.line('ff7a4a', 3, (Px + ux * L * i / 16 - nx * (8 + 6 * (i % 4 == 0)), Py + uy * L * i / 16 - ny * (8 + 6 * (i % 4 == 0))), (Px + ux * L * i / 16 + nx * (8 + 6 * (i % 4 == 0)), Py + uy * L * i / 16 + ny * (8 + 6 * (i % 4 == 0))), a=top) for i in range(17) if i / 16.0 <= f1]
                d.line('ff7a4a', 4, *[(Mx + 70 * cos(tau * j / 40), My + 70 * sin(tau * j / 40)) for j in range(41)], a=mm * top)
                if f2 > 0:
                    d.line('ffb347', 4, *[(Px + r2 * cos(tau * j / 48), Py + r2 * sin(tau * j / 48)) for j in range(49)], a=f2 * top)
                    [d.line('ffb347', 3, (Px + (r2 + 18) * cos(k2 * pi / 2), Py + (r2 + 18) * sin(k2 * pi / 2)), (Px + (r2 - 12) * cos(k2 * pi / 2), Py + (r2 - 12) * sin(k2 * pi / 2)), a=f2 * top) for k2 in range(4)]
                d.oval('ffe186', Px, Py, 70, k=3, a=0.6 * c2 * top)
        if p > 0.01:
            sa = p
            ba = sa * ease(u, 11.8, 12.4)
            wf = sa * ease(u, 9.78, 10.3)
            wb = sa * ease(u, 12.28, 12.7)
            fa = ease(u, 14.78, 15.66)
            owa = sa * ease(u, 9.6, 10.4)
            with d.group(540, 1400, sy=p, anchor=(540, 1400)):
                d.rect('1c202b/0d0f16', 0, 1400, 1080, 520, a=sa)
                d.rect('30343f/14171f', 0, 1400, 1080, 520, k=4, a=0.4 * sa)
                d.line('59607a', 3, (0, 1400), (1080, 1400), a=sa)
                [d.line('ffb347', 4, *[(540 + (30 + 190 * c) * cos(pi + pi * j / 32), 1385 + (30 + 190 * c) * sin(pi + pi * j / 32)) for j in range(33)], a=wf * (1.0 - c)) for c in ph]
                d.oval('000000', 540, 1402, 52, 8, k=3, a=0.6 * sa)
                with d.group(540, 1400):
                    d.shape('fbf4df/c9b88f/8a7656', (-42, 0), (-36, -22), (-14, -32), (4, -20), (22, -34), (42, -14), (46, 0), a=sa)
                    d.line('a8987a', 2, (-30, -10), (-8, -20), (10, -8), (30, -18), a=sa)
                d.shape('7a5a3e/4e3826/2a1c12', (-20, 384), (260, 390), (520, 402), (690, 412), (694, 420), (520, 432), (260, 440), (-20, 446), a=ba)
                d.line('5a4230', 6, (300, 392), (360, 340), (410, 318), a=ba)
                d.line('5a4230', 5, (150, 388), (190, 346), a=ba)
                [d.oval('2f4a32/1a2a1c', x, y, 22, 10, a=ba) for (x, y) in ((410, 316), (190, 344), (372, 334), (620, 396))]
                d.line('a0a6b4', 2, (540, 428), (540, 440), a=ba)
                [d.line('ffb347', 4, *[(540 + (30 + 170 * c) * cos(tau * j / 48), 474 + (30 + 170 * c) * sin(tau * j / 48)) for j in range(49)], a=wb * (1.0 - c)) for c in ph]
                with d.group(540, 474):
                    d.shape('fbf4df/ddd0ac/968260', (-30, -28), (-6, -36), (20, -26), (32, -6), (26, 18), (30, 34), (4, 30), (-20, 36), (-34, 12), (-26, -8), a=ba)
                    d.line('a8987a', 2, (-20, -10), (2, 4), (18, -12), a=ba)
                [d.line('ffe186', 4, (540, 1380 - 40 * i), (540, 1358 - 40 * i), a=sa) for i in range(23) if 40 * i <= fa * 900]
                d.line('ffe186', 3, (494, 1400), (586, 1400), a=fa * sa)
                d.line('ffe186', 3, (494, 474), (586, 474), a=fa * sa)
                with d.group(810, 1400):
                    d.oval('000000', 0, 2, 60, 9, k=3, a=0.5 * owa)
                    d.line('cfc0a0', 6, (-10, -44), (-14, 0), a=owa)
                    d.line('cfc0a0', 6, (12, -44), (8, 0), a=owa)
                    d.oval('c8a57a/8a6a48/4a3626', 0, -112, 52, 76, k=0, a=owa)
                    d.shape('9c7c56/5e4630', (-20, -160), (40, -150), (62, -60), (40, -40), (6, -80), a=owa)
                    d.oval('d6bc92/9a7a54', -10, -202, 50, 46, k=2, a=owa)
                    d.oval('f6ecd8/d8c6a8', -40, -200, 26, 34, k=2, a=owa)
                    d.oval('1a120a', -48, -206, 5, a=owa)
    blit(img, text('Sơ đồ minh họa · vị trí không theo số đo', BV_XBOLD, 30, (190, 196, 214)), 540, 262)
