from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    s = 1 + 0.07 * ease(u, 2.2, 6.3) + 0.025 * ease(u, 6.3, 13.4)
    pan = 60 * ease(u, 13.58, 14.35)
    sw = ease(u, 13.58, 14.3)
    p = ease(u, 13.75, 14.45)
    on = ease(u, 0.0, 1.6)
    hum = 0.95 + 0.05 * sin(tau * u * 1.3)
    W = 84
    H = 160
    T = 17
    S = [(0, W / 2, 0), (1, W, H / 4), (1, W, 3 * H / 4), (0, W / 2, H), (1, 0, 3 * H / 4), (1, 0, H / 4), (0, W / 2, H / 2)]
    digits = [(552, [1, 1, 1, 1, 0, 0, 1]), (670, [1, 1, 0, 1, 1, 0, 1]), (820, [1, 1, 1, 0, 0, 0, 0])]
    sa = 0.07 + 0.9 * p
    with vector_layer(img) as d:
        d.rect('0a1418/05090c/020304', 0, 0, 1080, 1920, k=0)
        with d.group(540 + pan * 0.5, 960, s=1 + (s - 1) * 0.5, anchor=(540, 960)):
            d.rect('12191d/0b1013', -40, 110, 1160, 200, a=0.8)
            for i in range(9):
                d.rect('1b2429/0e1417', -20 + i * 126, 128, 112, 160, a=0.7)
                d.line('2c373d', 2, (-12 + i * 126, 190), (84 + i * 126, 190), a=0.6)
                d.oval('3fd28c', 30 + i * 126, 150, 4, a=0.2 + 0.1 * sin(tau * (u * 0.4 + i * 0.37)))
            d.oval('ffb547', 725, 800, 540, 400, a=0.1 * on * hum, k=3)
        with d.group(725 + pan, 795, s=s, anchor=(725, 795)):
            d.rect('15100c/0b0807/050403', -200, 985, 1500, 1100, k=0)
            d.line('3a2a1c', 2, (-200, 986), (1300, 986), a=0.5)
            d.oval('000000', 730, 990, 300, 26, a=0.7, k=3)
            d.oval('ffb547', 730, 1040, 250, 44, a=0.16 * on * hum, k=3)
            d.rect('2c1a0e/1c1008/0e0804', 456, 606, 548, 380, a=0.6 + 0.4 * on)
            d.rect('4a443b/2e2a24/181612', 472, 622, 516, 348, a=0.55 + 0.45 * on)
            d.line('ffcf8a', 2, (472, 623), (988, 623), a=0.2 + 0.25 * on)
            d.line('ffcf8a', 2, (457, 607), (457, 985), a=0.12 + 0.15 * on)
            d.oval('ffb547', 730, 795, 340, 210, a=0.22 * on * hum, k=3)
            for (sx, sy) in [(486, 636), (974, 636), (486, 956), (974, 956)]:
                d.oval('6b655c/2a2621', sx, sy, 5, k=0)
            d.rect('0c0a08', 508, 682, 444, 222)
            d.rect('1d0904/0e0402/070201', 516, 690, 428, 206, k=0)
            for kx in (548, 618):
                d.oval('1a1714', kx, 940, 22)
                d.oval('8c857a/3a352f', kx - 2, 937, 17, k=0)
                d.oval('e8dcc4', kx - 7, 930, 3, a=0.5 * on)
            for j in range(4):
                d.rect('2a2621/16130f', 700 + j * 62, 926, 46, 24, k=0)
                d.line('9a8f7e', 1.5, (702 + j * 62, 927), (744 + j * 62, 927), a=0.4 * on)
            for (dx, m) in digits:
                with d.group(dx, 712):
                    for (k, (o, cx, cy)) in enumerate(S):
                        h = (W - 10) / 2 if o == 0 else (H / 2 - 10) / 2
                        t = T / 2
                        pts = [(cx - h, cy), (cx - h + t, cy - t), (cx + h - t, cy - t), (cx + h, cy), (cx + h - t, cy + t), (cx - h + t, cy + t)] if o == 0 else [(cx, cy - h), (cx + t, cy - h + t), (cx + t, cy + h - t), (cx, cy + h), (cx - t, cy + h - t), (cx - t, cy - h + t)]
                        pa = (cx - h, cy) if o == 0 else (cx, cy - h)
                        pb = (cx + h, cy) if o == 0 else (cx, cy + h)
                        if m[k]:
                            d.line('ff9a2a', T * 2.6, pa, pb, a=0.18 * hum)
                            d.shape('ffe6b0/ffb547/d27a1c', *pts, a=0.92 + 0.08 * hum)
                        else:
                            d.shape('2b1307', *pts, a=0.8)
            d.oval('ff9a2a', 787, 868, 20, a=0.2 * hum)
            d.oval('ffe6b0/ffb547', 787, 864, 9, k=0)
            d.shape('ffb547', (780, 870), (796, 866), (785, 892), (776, 890))
            d.shape('ffffff', (522, 694), (650, 694), (572, 900), (522, 900), a=0.04)
            for i in range(14):
                mx = 500 + i * 71 % 470
                my = 1000 - (i * 47 + u * (14 + i % 4 * 5)) % 420
                d.oval('ffcf8a', mx, my, 2 + i % 2, a=0.22 * on)
            d.oval('ffcf8a', 330, 1080, 230, 95, a=0.25 * p, k=3)
            d.line('1c1c1e/2e2e31', 14, (70, 1037), (10, 1070, -10, 1230, 110, 1400), (230, 1560, 300, 1760, 430, 1940), a=0.55 + 0.35 * p)
            d.rect('2a2a2c/141416/060607', 70, 1021, 110, 32, a=sa, k=0)
            for j in range(6):
                d.line('3c3c40', 2, (82 + j * 16, 1023), (82 + j * 16, 1051), a=sa)
            d.rect('e6eaec/8c949a/30363b', 180, 1027, 124, 22, a=sa, k=0)
            d.line('ffffff', 2, (182, 1029), (302, 1029), a=0.6 * p)
            d.rect('e8dcc0/a8936a/5e4a2c', 298, 1023, 14, 30, a=p, k=0)
            d.shape('f3e8cb/cdb88e/7a6140', (308, 1023), (350, 1013, 395, 1021, 418, 1053), (434, 1077, 428, 1105, 421, 1125), (416, 1137, 402, 1136, 399, 1123), (395, 1105, 384, 1087, 360, 1079), (336, 1071, 318, 1061, 308, 1051), a=p, k=0)
            d.oval('6b4220', 392, 1065, 26, 18, a=0.5 * p, k=3)
            d.line('fff8e6', 3, (316, 1020), (350, 1010, 392, 1018, 412, 1046), a=0.7 * p)
            d.oval('e9dab5/a88f63', 409, 1143, 9, 12, a=p, k=0)
            d.oval('fff8e6', 406, 1138, 2.5, a=0.6 * p)
        bx = 1150 - 1000 * sw
        aa = 4 * sw * (1 - sw)
        d.shape('ffe2a8', (bx + 180, 0), (bx + 330, 0), (bx - 170, 1920), (bx - 320, 1920), a=0.1 * aa)
        d.shape('fff3d6', (bx + 230, 0), (bx + 280, 0), (bx - 220, 1920), (bx - 270, 1920), a=0.14 * aa)
    blit(img, text('°C', BV_XBOLD, 34, (214, 150, 60)), int(725 + (924 - 725) * s + pan), int(795 + (656 - 795) * s))
    blit(img, text('Số liệu: WHOI', BV_XBOLD, 28, (140, 128, 108)), 220, 1600)
