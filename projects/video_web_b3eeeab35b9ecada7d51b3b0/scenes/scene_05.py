from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    sh = ease(u, 9.6, 10.8)
    oy = -330 * sh
    lift = 40 * (1 - ease(u, 2.9, 3.5))
    c0 = ease(u, 3.5, 5.4)
    amp = 1 + 0.35 * ease(u, 7.9, 8.7)
    dv = 12 * c0 * amp
    dh = (12 * c0 + 26 * ease(u, 5.7, 6.7)) * amp
    fa = ease(u, 2.9, 3.4)
    band = ease(u, 11.5, 12.3)
    rr = ease(u, 13.9, 14.5)
    g = ease(u, 10.5, 11.2)
    pv = ease(u, 11.3, 12.6)
    ph = ease(u, 12.5, 14.4)
    fl = ease(u, 15.3, 16.3)
    glow = ease(u, 18.3, 19.1)
    pulse = 0.5 + 0.5 * sin(tau * cycle(u, 1.6))
    ang = [i * tau / 64 for i in range(64)]
    spk = [(-0.3, 0.2), (0.25, -0.35), (0.4, 0.3), (-0.1, -0.5), (0.05, 0.45), (-0.45, -0.1)]
    gy0 = 1066 + oy
    ox = 170
    oy0 = 1192
    cv = [(ox + 190 * pv * i / 40, oy0 - 272 * (pv * i / 40) ** 1.3) for i in range(41)]
    ch = [(ox + 600 * ph * i / 40, oy0 - 272 * (ph * i / 40) ** 1.3) for i in range(41)]
    bx = 540 + 230 * sh
    by = 1180 - 330 * sh
    with vector_layer(img) as d:
        d.rect('4a3222/2a1c13/150e09', 0, 0, 1080, 1920)
        d.shape('ffcf8a', (0, 0), (400, 0), (1080, 1180), (1080, 1720), a=0.07)
        d.shape('ffe2b0', (0, 0), (190, 0), (1080, 1480), (1080, 1620), a=0.05)
        d.rect('a06a3c/6e4526/3a2414', 0, gy0, 1080, 1922 - gy0)
        d.line('e8b070', 3, (0, gy0 + 1), (1080, gy0 + 1), a=0.45)
        for i in range(10):
            yy = gy0 + 34 + i * i * 9 + i * 22
            d.line('2a170b', 2, (0, yy), (360, yy - 6, 720, yy + 8, 1080, yy + 2), a=0.18)
        for k in range(2):
            hz = k
            ry = 72 if hz else 100
            rx = 88 if hz else 72
            dl = dh if hz else dv
            ft = -2 * ry + dl
            top = ft - lift
            cy = -ry + dl / 2
            e1 = 0 if hz else 0.12
            e2 = 0.1 if hz else 0
            pts = [(rx * cos(a) * (1 + e1 * sin(a)) * (1 + 0.3 * dl / ry), max(ft, min(0, cy + ry * sin(a) * (1 + e2 * cos(a)) * (1 - 0.25 * dl / ry)))) for a in ang]
            lit = [(-0.1 * rx + x * 0.84, cy - 0.05 * ry + (y - cy) * 0.84) for (x, y) in pts]
            with d.group(290 + 500 * k, 1010 + oy):
                d.oval('000000', 50, 66, 210, 16, a=0.45, k=3)
                d.rect('cfd1cc/8a8d89/4c4e4b', -183, -400, 16, 426, k=1)
                d.rect('cfd1cc/8a8d89/4c4e4b', 167, -400, 16, 426, k=1)
                d.rect('6a6e70/3e4244/24282a', -192, -424, 384, 46)
                d.line('c9ccc8', 2, (-190, -422), (190, -422), a=0.6)
                d.rect('eef0ec/a9aca8/676a66', -24, -380, 48, top - 30 + 380, k=1)
                d.rect('e0e2dd/a4a6a1/62645f', -115, top - 30, 230, 30)
                d.line('fff4e0', 2, (-115, top - 29), (115, top - 29), a=0.7)
                d.rect('d6d8d3/9a9c97/5a5c58', -115, 0, 230, 26)
                d.line('fff4e0', 2, (-115, 1), (115, 1), a=0.6)
                d.rect('50555a/30353a/1c2024', -196, 26, 392, 40)
                d.oval('000000', 14, -1, rx * 0.95, 5, a=0.35, k=3)
                d.shape('c49a6c/a37a50', *pts)
                d.shape('fdf0dc/f0d6b0/dcb688', *lit)
                d.oval('fffaf0', -0.35 * rx, cy - 0.35 * (ry - dl / 2), rx * 0.18, ry * 0.12, a=0.6, k=3)
                for (fx, fy) in spk:
                    d.oval('9c7650', fx * rx * 0.7, cy + fy * (ry - dl / 3) * 0.7, 2.6, a=0.45)
                if hz and glow > 0:
                    d.oval('ffd27a', 0, cy, rx * 0.85, ry * 0.7, a=0.45 * glow * (0.7 + 0.3 * pulse), k=3)
                d.line('f6e8cf', 2, *pts, pts[0], a=0.75)
                d.line('f3e6cc', 2.5, (122, 0), (164, 0))
                d.line('f3e6cc', 2.5, (122, top), (164, top))
                d.line('f3e6cc', 1.5, (143, top + 4), (143, -4), a=0.7)
                if hz and band > 0:
                    gy = -2 * ry + dv
                    d.rect('ffd27a', 122, gy, 42, top - gy, a=0.5 * band)
                    for i in range(8):
                        d.line('f3e6cc', 2, (-115 + i * 36, gy), (-95 + i * 36, gy), a=0.7 * band)
                if fa > 0:
                    tip = top - 36
                    d.line('2a1a0e', 13, (0, tip - 92), (0, tip - 14), a=0.6 * fa)
                    d.line('ffd27a', 8, (0, tip - 90), (0, tip - 16), a=fa)
                    d.shape('ffd27a', (-17, tip - 22), (17, tip - 22), (0, tip), a=fa)
                if rr > 0.05:
                    for sx in (-1, 1):
                        xa = sx * (22 + 22 * hz)
                        yt = ft + 52 - 40 * rr
                        d.line('b8501e', 5, (xa, ft + 52), (xa, yt + 10), a=rr)
                        d.shape('b8501e', (xa - 9, yt + 12), (xa + 9, yt + 12), (xa, yt), a=rr)
        if g > 0:
            d.rect('22160e/140c07', 110, 810, 860, 415, a=0.92 * g)
            d.line('f3e6cc', 2, (110, 810), (970, 810), (970, 1225), (110, 1225), (110, 810), a=0.3 * g)
            if fl > 0:
                d.shape('ffd27a', *ch, (ox + 600 * ph, oy0), a=(0.25 + 0.4 * glow) * fl * g)
                d.shape('8f877a', *cv, (ox + 190 * pv, oy0), a=0.45 * fl * g)
            for i in range(16):
                d.line('f3e6cc', 2, (ox + i * 48, 920), (ox + i * 48 + 24, 920), a=0.45 * g)
            d.line('f3e6cc', 3, (ox, 862), (ox, oy0), (945, oy0), a=g)
            d.shape('f3e6cc', (ox - 9, 868), (ox + 9, 868), (ox, 850), a=g)
            d.shape('f3e6cc', (940, oy0 - 9), (940, oy0 + 9), (958, oy0), a=g)
            if pv > 0.02:
                d.line('d6cfc2', 4, *cv, a=g)
                d.oval('d6cfc2', cv[-1][0], cv[-1][1], 7, a=g)
            if ph > 0.02:
                d.line('ffd27a', 5, *ch, a=g)
                d.oval('ffd27a', ch[-1][0], ch[-1][1], 8, a=g)
            if pv > 0.98:
                d.line('d6cfc2', 3, (ox + 190, oy0 - 10), (ox + 190, oy0 + 10), a=g)
            if ph > 0.98:
                d.line('ffd27a', 3, (ox + 600, oy0 - 10), (ox + 600, oy0 + 10), a=g)
            if glow > 0:
                d.oval('ffd27a', ox + 330, oy0 - 80, 330, 130, a=0.22 * glow * (0.7 + 0.3 * pulse), k=3)
    ly = int(1104 + oy)
    blit(img, text('DỰNG ĐỨNG', BV_XBOLD, 34, (243, 230, 204)), 290, ly)
    blit(img, text('NẰM NGANG', BV_XBOLD, 34, (255, 210, 122)), 790, ly)
    if g > 0.6:
        blit(img, text('Lực', BV_XBOLD, 30, (243, 230, 204)), 236, 862)
        blit(img, text('Độ lún', BV_XBOLD, 30, (243, 230, 204)), 880, 1166)
        blit(img, text('cùng lực', BV_XBOLD, 26, (243, 230, 204)), 870, 900)
        if pv > 0.98:
            blit(img, text('dựng đứng', BV_XBOLD, 24, (214, 207, 194)), 360, 1210)
        if ph > 0.98:
            blit(img, text('nằm ngang', BV_XBOLD, 24, (255, 210, 122)), 770, 1210)
