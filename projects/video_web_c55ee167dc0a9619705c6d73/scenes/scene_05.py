from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    oy = 260 * (1 - ease(u, 0.0, 3.2))
    fy = 640 + 560 * min(1.0, max(0.0, (u - 4.4) / 3.2))
    cool = 1 - ease(u, 11.0, 13.3)
    cr = ease(u, 12.7, 13.7)
    pr = [(360 + 690 * i / 48.0, 1180 - 540 * (1 - ((690 * i / 48.0 - 345) / 345.0) ** 2)) for i in range(49)]
    xs = [395 + 610 * (i * 0.618034 % 1) for i in range(36)]
    tops = [1180 - 540 * (1 - ((x - 705) / 345.0) ** 2) for x in xs]
    st = [(x, t + 30 + (1150 - t - 48) * (i * 0.754878 % 1), (13 + 20 * ((i * 0.41421 + 0.2) % 1)) * min(1.0, (1160 - t) / 150.0)) for (i, (x, t)) in enumerate(zip(xs, tops))]
    ax = [372 + 656 * ((i * 0.5698 + 0.13) % 1) for i in range(150)]
    at = [1180 - 540 * (1 - ((x - 705) / 345.0) ** 2) for x in ax]
    ash = [(x, t + 10 + (1172 - t - 16) * ((i * 0.3183 + 0.07) % 1)) for (i, (x, t)) in enumerate(zip(ax, at))]
    L = [(705, 674, 13), (610, 860, 19), (800, 830, 17), (560, 920, 15), (520, 1000, 20), (700, 960, 18), (880, 1000, 19), (640, 1110, 17), (780, 1100, 20), (470, 1120, 16), (950, 1120, 15)]
    bx = 1230 - 250 * ease(u, 3.3, 4.0) + 320 * ease(u, 6.5, 7.3)
    rr = -0.95 * ease(u, 3.9, 4.45) * (1 - ease(u, 6.1, 6.7))
    p = ease(u, 4.3, 4.5) * (1 - ease(u, 6.0, 6.4))
    lpx = bx - 58 * cos(rr) + 62 * sin(rr)
    lpy = 600 - 58 * sin(rr) - 62 * cos(rr)
    close = ease(u, 12.03, 16.65)
    with vector_layer(img) as d:
        d.rect('17130f/241d18/2c241d', 0, 0, 1080, 1920)
        with d.group(705 - 178 * close, oy + 960 - 196 * close, s=1 + 0.98 * close, anchor=(705, 960)):
            d.rect('2a221c/3a2f26/4a3b30', 0, -320, 1080, 1100)
            for j in range(9):
                yy = -320 + j * 115
                d.line('1a1410', 3, (0, yy), (1080, yy), a=0.45)
                for k in range(7):
                    xx = k * 180 + j % 2 * 90
                    d.line('1a1410', 3, (xx, yy), (xx, yy + 115), a=0.35)
            d.rect('7a3424/5c271c', 0, 600, 1080, 180, a=0.8)
            d.line('c99a66', 4, (0, 600), (1080, 600), a=0.45)
            d.rect('6a5845/4a3d31/261f19', 0, 780, 1080, 1500)
            d.line('8f7a62', 3, (0, 780), (1080, 780), a=0.55)
            d.shape('ffd9a0', (0, -320), (380, -320), (1080, 760), (1080, 1300), (0, 260), a=0.06)
            d.oval('000000', 200, 1186, 150, 22, a=0.5, k=3)
            d.shape('9a6a45/6e4a30/4a3020', (78, 975), (322, 975), (300, 1180), (100, 1180))
            for k in range(1, 5):
                d.line('2e1d12', 3, (78 + 244 * k / 5.0, 975), (100 + 200 * k / 5.0, 1180), a=0.5)
            d.line('3a2a20', 8, (84, 1030), (316, 1030))
            d.line('3a2a20', 8, (95, 1130), (305, 1130))
            d.shape('ffd9a0', (82, 980), (112, 980), (128, 1178), (102, 1178), a=0.16)
            d.oval('b0805a/7a5236', 200, 975, 122, 24)
            d.oval('120e0b/2a201a', 200, 978, 108, 17)
            d.oval('000000', 705, 1186, 370, 26, a=0.55, k=3)
            d.shape('b5a998/948878/7a6e62', *[(x + 26, y - 24) for (x, y) in pr])
            d.shape('8e8376/766b5f/5a5148', *pr)
            for (i, (sx, sy, r)) in enumerate(st):
                d.oval('1c1814', sx + 3, sy + 4, r * 1.05, r * 0.85, a=0.55, k=3)
                d.shape('5d564e/3e3833/26221f', *[(sx + r * (0.84 + 0.2 * sin(k * 2.3 + i)) * cos(k * tau / 7 + i), sy + r * 0.82 * (0.84 + 0.2 * sin(k * 2.3 + i)) * sin(k * tau / 7 + i)) for k in range(7)])
                d.line('8f877c', max(1.5, r * 0.12), (sx - r * 0.62, sy - r * 0.1), (sx - r * 0.45, sy - r * 0.6, sx + r * 0.1, sy - r * 0.62), a=0.55)
            for (i, (x, y)) in enumerate(ash):
                d.oval('c2b8a8' if i % 2 else '4f4740', x, y, 2 + i % 3, a=0.55)
            d.line('d6cbb8', 3, *pr, a=0.7)
            if u > 4.4:
                lo = [(x, min(1180, max(y, fy + 12 * sin(x / 31.0 + u * 1.7)))) for (x, y) in pr]
                d.shape('26303a/2d3640', *pr + lo[47:0:-1], a=0.32)
                d.line('9cc3d6', 2, *lo[1:48], a=0.3 * (1 - ease(u, 7.6, 8.6)))
            for (i, (lx, ly, r)) in enumerate(L):
                ts = 4.4 + 3.2 * (ly - 640) / 560.0
                h = ease(u, ts, ts + 0.9) * cool
                fl = 1 + 0.05 * sin(u * 6.3 + i * 1.7)
                s = 1 + 0.12 * ease(u, ts, ts + 1.2)
                if h > 0.01:
                    d.oval('ffb066', lx, ly, r * (1.8 + 3.0 * h) * fl, a=0.75 * h, k=3)
                    d.oval('ffe3b0', lx, ly, r * (1.2 + 1.2 * h), a=0.8 * h, k=3)
                    for k in range(5):
                        a0 = k * tau / 5 + i
                        d.line('2a1a10', 2, (lx + r * cos(a0), ly + r * sin(a0)), (lx + r * (1.3 + 0.9 * h) * cos(a0 + 0.15), ly + r * (1.3 + 0.9 * h) * sin(a0 + 0.15)), a=0.5 * h)
                if cr < 0.99:
                    d.shape('f3eee2/dcd3c2/b1a792', *[(lx + r * s * (0.86 + 0.18 * sin(k * 1.9 + i)) * cos(k * tau / 6 + 0.4 * i), ly + r * s * 0.85 * (0.86 + 0.18 * sin(k * 1.9 + i)) * sin(k * tau / 6 + 0.4 * i)) for k in range(6)], a=1 - cr)
                    d.line('fffaf0', 2, (lx - r * 0.6, ly - r * 0.2), (lx - r * 0.3, ly - r * 0.7, lx + r * 0.3, ly - r * 0.6), a=0.6 * (1 - cr))
                    if h > 0.01:
                        d.oval('ff9a4a', lx, ly, r * s, a=0.45 * h * (1 - cr), k=3)
                if cr > 0.01:
                    d.oval('fbf7ee/e2dacb', lx, ly, r * 1.25, r * 1.05, a=cr, k=4)
                    for k in range(8):
                        d.oval('f6f1e6', lx + r * (1.0 + 0.25 * cr) * ((k * 0.37 + 0.3) % 1) * cos(k * 2.4 + i), ly + r * (0.85 + 0.2 * cr) * ((k * 0.37 + 0.3) % 1) * sin(k * 2.4 + i), r * 0.34, a=cr)
                    for k in range(5):
                        d.oval('7d756a', lx + r * 0.7 * cos(k * 1.3 + i), ly + r * 0.6 * sin(k * 1.3 + i), 2.2, a=0.8 * cr)
            with d.group(bx, 600, r=rr):
                d.shape('b08a52/7a5a32/4a3420', (-58, -62), (58, -62), (46, 62), (-46, 62))
                d.line('3e2c18', 5, (-55, -30), (55, -30), a=0.7)
                d.line('3e2c18', 5, (-49, 40), (49, 40), a=0.7)
                d.shape('ffe0a8', (-58, -62), (-38, -62), (-30, 62), (-46, 62), a=0.2)
                d.line('6a5030', 4, (-56, -60), (0, -170, 56, -60))
                d.oval('c8a06a', 0, -62, 58, 12)
                d.oval('2a3b48/4e7790', 0, -60, 50, 8)
            if p > 0.02:
                d.line('bfe4f2/7fb8d4', 9 * p, (lpx, lpy), (lpx - 60, lpy - 8, 748, 646), a=0.85 * p)
                for k in range(6):
                    d.oval('cfeaf5', 748 + (k - 2.5) * 9 + 14 * cos(u * 9 + k), 640 - 10 * abs(sin(u * 11 + k * 1.3)), 3, a=0.7 * p)
        if u >= 8.7:
            m = ease(u, 8.72, 9.15) * (1 - ease(u, 11.4, 12.25))
            d.line('FFD180', 5, (584, 478), (584, 546), (695, 658), a=m)
            d.oval('FFD180', 695, 658, 9, a=m)
            d.oval('211309', 522, 409, 582, 170, a=0.65 * m, k=3)
    if 8.81 < u < 12.13:
        blit(img, text('Nhiệt tỏa trong vữa', BV_XBOLD, 56, (255, 218, 144)), 510, 406)
