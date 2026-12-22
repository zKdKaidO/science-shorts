from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    lx = 960.0
    y0 = 300.0
    y1 = 1722.0
    p1 = min(max((u - 6.0) / 3.9, 0.0), 1.0)
    p2 = min(max((u - 9.9) / 3.9, 0.0), 1.0)
    g1 = min(max((u - 16.46) / 0.9, 0.0), 1.0)
    g2 = min(max((u - 18.22) / 0.9, 0.0), 1.0)
    ca = ease(u, 5.4, 6.0)
    cb = ease(u, 9.3, 9.9)
    tot = ease(u, 12.06, 12.5)
    fin = ease(u, 18.4, 19.0)
    es = min(max(0.0, 1.0 - abs(u - 6.0) / 0.4) + max(0.0, 1.0 - abs(u - 16.46) / 0.35) + max(0.0, 1.0 - abs(u - 13.8) / 0.5), 1.0)
    ee = min(max(0.0, 1.0 - abs(u - 9.9) / 0.5) + max(0.0, 1.0 - abs(u - 17.36) / 0.35) + max(0.0, 1.0 - abs(u - 18.22) / 0.35), 1.0)
    ha = 1.0 if 0.0 < p1 < 1.0 or 0.0 < g1 < 1.0 else 0.0
    hb = 1.0 if 0.0 < p2 < 1.0 or 0.0 < g2 < 1.0 else 0.0
    lp = tau * cycle(u, 2.4)
    px = 78.0 * sin(lp)
    py = 40.0 + 9.0 * sin(2.0 * lp)
    hx = -36.0 + 0.25 * px
    tw = 9.0 * sin(1.7 * lp)
    with vector_layer(img) as d:
        d.rect('070f22/0c1a38/122a50', 0, 0, 1080, 1920, k=0)
        d.oval('33468c', 320, 700, 560, 460, a=0.18, k=3)
        d.oval('4e3680', 900, 1150, 360, 560, a=0.1, k=3)
        for i in range(120):
            d.oval('e8f0ff', (i * 397 + 53) % 1080, (i * 733 + 91) % 1600, 1.0 + i % 3 * 0.6, a=0.3 + 0.25 * sin(tau * cycle(u, 2.2 + i % 7 * 0.4, i % 11 / 11.0)))
        with d.group(540, 2560):
            d.oval('7fd0ff', 0, 0, 960, a=0.2, k=3)
            d.oval('5cb2ee/2364ad/0a2552', 0, 0, 900, k=0)
            d.shape('6aa865/3c7444', (-330, -820), (-230, -855), (-90, -880), (10, -870), (-50, -835), (-180, -815), (-300, -800))
            d.shape('78b26c/447e48', (120, -878), (260, -850), (330, -812), (220, -805), (130, -840))
            d.oval('ffffff', -380, -790, 100, 12, a=0.3)
            d.oval('ffffff', 70, -855, 120, 10, a=0.28)
            d.oval('02081a', 560, -380, 560, 760, a=0.42, k=3)
            d.line('c8ecff', 5, *[(902 * cos(-pi / 2 - 0.8 + 1.6 * j / 40.0), 902 * sin(-pi / 2 - 0.8 + 1.6 * j / 40.0)) for j in range(41)], a=0.5)
        with d.group(lx, 1766):
            d.oval('02081a', 0, 4, 46, 9, a=0.5, k=3)
            d.rect('dfe5ee/9aa4b4', -30, -22, 60, 24, k=1)
            d.shape('f6f8fb/b9c2d0', (-30, -22), (-30, -44, -14, -52, 0, -52), (14, -52, 30, -44, 30, -22), k=1)
            d.rect('2a3448', -5, -52, 10, 22)
            d.oval('e2d4ff', 0, -44, 40, a=0.6 * ee, k=3)
        d.line('b79cff', 14, (lx, y0), (lx, y1), a=0.08)
        d.line('dccbff', 2.5, (lx, y0), (lx, y1), a=0.5)
        d.oval('02081a', 600, 1690, 190, 18, a=0.5, k=3)
        with d.group(600, 1590):
            d.oval('ffcf7a', 0, 10, 240, 110, a=0.16, k=3)
            d.rect('000000', -150, -82, 316, 190, a=0.35, k=3)
            d.rect('3a3e48/1c1f26/0e1014', -160, -98, 320, 196, k=0)
            d.rect('ffe7b0/f3b765/b0652a', -146, -86, 292, 172, k=0)
            d.oval('fff2c8', -100, -55, 80, 46, a=0.35, k=3)
            d.rect('9a4433/6a2a20', -140, -26, 280, 46, k=0)
            d.rect('b5513c/7a3024', -140, 16, 280, 44, k=0)
            d.oval('8a3a2c', -140, 30, 16, 36)
            d.oval('8a3a2c', 140, 30, 16, 36)
            d.line('e07a2c', 7, (-2, 22), (28.0, 4.0 + tw, 40.0, -16.0 + tw))
            d.oval('ffbb66/d97b2c/9a4c18', -28, 18, 38, 24, k=0)
            d.line('b85e1c', 3, (-48, 4), (-42, 16), a=0.7)
            d.line('b85e1c', 3, (-32, 0), (-28, 14), a=0.7)
            d.line('b85e1c', 3, (-16, 2), (-14, 14), a=0.7)
            d.oval('ffc27a/dd822f', hx, -12, 21, 18, k=0)
            d.shape('e0802f', (hx - 17, -22), (hx - 11, -41), (hx - 3, -28))
            d.shape('e0802f', (hx + 3, -28), (hx + 11, -41), (hx + 17, -22))
            d.oval('2a1a0a', hx - 7 + 0.04 * px, -14, 2.5)
            d.oval('2a1a0a', hx + 7 + 0.04 * px, -14, 2.5)
            d.oval('ff3030', px, py, 15, a=0.35, k=3)
            d.oval('ffeaea/ff2a2a', px, py, 4, k=2)
            d.shape('ffffff', (-146, -86), (-56, -86), (-138, 86), (-146, 86), a=0.07)
            d.line('6a6f7c', 2, (-158, -97), (158, -97), a=0.8)
        with d.group(900, 240):
            d.line('8a93a3', 4, (-300, 0), (300, 0))
            for j in range(5):
                d.rect('3a64c0/22408a/0f2150', -292 + j * 46, -28, 43, 56, k=0)
                d.rect('3a64c0/22408a/0f2150', 65 + j * 46, -28, 43, 56, k=0)
                d.line('8fb0ff', 1, (-292 + j * 46, 0), (-249 + j * 46, 0), a=0.35)
                d.line('8fb0ff', 1, (65 + j * 46, 0), (108 + j * 46, 0), a=0.35)
            d.rect('ffe896/dba23e/7a4a12', -50, -44, 100, 88, k=1)
            d.rect('fff0c0', -50, -44, 100, 88, a=0.18, k=4)
            d.line('fff6d8', 2, (-50, -44), (50, -44), a=0.8)
            d.line('c9ced8', 3, (0, -50), (0, -44))
            d.oval('f4f6fa/aeb6c4', 0, -58, 34, 10, k=0)
            d.rect('eef1f6/7d8696', 46, 30, 28, 30, k=1)
            d.oval('d9c4ff', 60, 62, 24, a=0.6 * es, k=3)
            d.oval('d9c4ff', 60, 62, 7, a=0.5 + 0.5 * es)
        dots = [(p1, 1.0 if 0.0 < p1 < 1.0 else 0.0, 'f3eaff/b48cff', 1.0), (1.0 - p2, 1.0 if 0.0 < p2 < 1.0 else 0.0, 'eafcff/72d0ff', -1.0), (g1, 0.75 if 0.0 < g1 < 1.0 else 0.0, 'f3eaff/b48cff', 1.0), (1.0 - g2, 0.75 if 0.0 < g2 < 1.0 else 0.0, 'eafcff/72d0ff', -1.0)]
        for (f, al, col, dr) in dots:
            if al > 0.0:
                yy = y0 + (y1 - y0) * f
                d.line(col, 6, (lx, min(max(yy - dr * 90.0, y0), y1)), (lx, yy), a=0.4 * al)
                d.oval(col, lx, yy, 30, a=0.3 * al, k=3)
                d.oval(col, lx, yy, 11, a=al, k=2)
        kp = (u - 13.8) / 0.9
        if 0.0 < kp < 1.0:
            d.line('bfeaff', 4, *[(lx + (30 + 110 * kp) * cos(tau * j / 48.0), y0 + (30 + 110 * kp) * sin(tau * j / 48.0)) for j in range(49)], a=1.0 - kp)
        clocks = [(190.0, 520.0, 82.0, 101.0 * p1 / 240.0, '9fd0ff', ca, ha), (190.0, 1080.0, 82.0, 101.0 * p2 / 240.0, '9fd0ff', cb, hb), (140.0, 1610.0, 60.0, 15.0 / 240.0, 'ffb84a', 1.0, fin), (300.0, 1610.0, 60.0, (101.0 * p1 + 101.0 * p2) / 240.0, '9fd0ff', tot, fin)]
        for (cx, cy, R, fr, col, al, hl) in clocks:
            if al > 0.01:
                d.oval(col, cx, cy, R + 22, a=0.35 * hl * al + 0.08 * al, k=3)
                d.oval('4a5c80/1e2a44', cx, cy, R + 6, a=al, k=0)
                d.oval('17284a/0b1428', cx, cy, R, a=al, k=2)
                if fr > 0.003:
                    d.shape(col, (cx, cy), *[(cx + R * 0.88 * cos(-pi / 2 + tau * fr * j / 40.0), cy + R * 0.88 * sin(-pi / 2 + tau * fr * j / 40.0)) for j in range(41)], a=0.4 * al)
                for j in range(12):
                    d.line('d8e8ff', 3.0 if j % 3 == 0 else 1.5, (cx + R * 0.74 * cos(tau * j / 12.0), cy + R * 0.74 * sin(tau * j / 12.0)), (cx + R * 0.92 * cos(tau * j / 12.0), cy + R * 0.92 * sin(tau * j / 12.0)), a=0.8 * al)
                d.line(col, 4.5, (cx, cy), (cx + R * 0.82 * cos(-pi / 2 + tau * fr), cy + R * 0.82 * sin(-pi / 2 + tau * fr)), a=al)
                d.oval('ffffff', cx, cy, 5, a=al)
    blit(img, text('Cùng khoảng cách', BV_XBOLD, 32, (200, 214, 240)), 298, 267)
    if ca > 0.5:
        blit(img, text('câu hỏi đi · 101 s' if p1 >= 1.0 else 'câu hỏi đi', BV_XBOLD, 38, (205, 185, 255)), 490, 520)
    if cb > 0.5:
        blit(img, text('câu trả lời về · 101 s' if p2 >= 1.0 else 'câu trả lời về', BV_XBOLD, 38, (159, 214, 255)), 510, 1080)
    blit(img, text('phim 15 s', BV_XBOLD, 28, (255, 190, 90)), 140, 1525)
    if tot > 0.5:
        blit(img, text('hỏi + đáp', BV_XBOLD, 28, (170, 216, 255)), 300, 1525)
    if u >= 12.06:
        draw_formula(img, '101\\,\\mathrm{s}+101\\,\\mathrm{s}=202\\,\\mathrm{s}', 600, 845, size=66, font='stix', color='#cfe4ff', box=(300, 775, 930, 915))
        blit(img, text('202 s = 3 phút 22 giây', BV_XBOLD, 40, (255, 214, 150)), 615, 960)
