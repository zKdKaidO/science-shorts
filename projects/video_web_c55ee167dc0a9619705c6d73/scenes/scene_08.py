from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    g = 110 * (1 - ease(u, 4.6, 8.0))
    cam = 150 * ease(u, 6.0, 17.7)
    yf = -455 + 76 * ease(u, 5.5, 7.5) - 310 * ease(u, 8.8, 11.38) + 26 * ease(u, 15.1, 17.74)
    yw = yf + 1
    land = ease(u, 16.84, 17.7)
    ba = ease(u, 15.9, 16.7)
    drop = 103 * (1 - land)
    rp = max(0.0, min(1.0, (18.7 - u) / 1.0)) * (u > 17.7)
    dp = ease(u, 17.7, 18.4)
    sa = min(1.0, g / 40.0)
    lab = 4.4 < u < 11.36
    bx = 832
    by = 1815 - drop
    with vector_layer(img) as d:
        d.rect('1e1a16', 0, 0, 1080, 1920)
        with d.group(0, yf):
            d.rect('51463c/6b5e51/86786a', -20, 1200, 1120, 1500)
            d.rect('2a231d', -20, 1200, 1120, 46, a=0.45)
            for i in range(70):
                px = sin(i * 12.9898) * 43758.5453 % 1 * 1080
                py = 1260 + sin(i * 78.233) * 43758.5453 % 1 * 720
                pr = sin(i * 3.1 + 0.7) * 9631.7 % 1
                d.oval('3e352e', px, py, 2 + 4 * pr, 1.5 + 2 * pr, a=0.5)
                d.oval('a3937f', px - 1.5, py - 1.5, 1 + 1.5 * pr, 1 + pr, a=0.35)
            d.oval('1b1612', 500, 1824, 360, 42, a=0.6, k=3)
            d.shape('a99e8f/7e7366/4a433b', (140, 1820), (260, 1730, 370, 1688, 440, 1690), (520, 1692, 650, 1740, 760, 1820))
            d.shape('d8c7a8', (150, 1815), (250, 1735, 360, 1694, 440, 1692), (330, 1712, 240, 1760, 190, 1815), a=0.22)
            for i in range(150):
                r1 = sin(i * 12.9898 + 1.3) * 43758.5453 % 1
                r2 = sin(i * 78.233 + 4.1) * 24634.6345 % 1
                r3 = sin(i * 39.425 + 2.7) * 15731.743 % 1
                gx = 165 + 570 * r1
                yt = 1690 + 130 * ((gx - 440) / 300) ** 2
                gy = yt + 6 + max(0.0, 1818 - yt - 6) * r2 * 0.9
                d.oval(['958a7b', '70675c', 'aa9f8f', '575048'][int(r3 * 4)], gx, gy, 2.5 + 5 * r3, 2 + 3.5 * r2)
            for i in range(10):
                r1 = sin(i * 21.17 + 5.3) * 43758.5453 % 1
                r2 = sin(i * 63.71 + 1.9) * 24634.6345 % 1
                r3 = sin(i * 17.93 + 8.2) * 15731.743 % 1
                tx = 200 + 500 * r1
                yt = 1690 + 130 * ((tx - 440) / 300) ** 2
                ty = yt + 10 + max(0.0, 1810 - yt - 10) * r2 * 0.8
                d.shape('c26d45/7a3a21', (tx, ty), (tx + 14 + 8 * r3, ty + 3), (tx + 5, ty + 11 + 4 * r3))
            for i in range(18):
                r1 = sin(i * 45.13 + 2.2) * 43758.5453 % 1
                r2 = sin(i * 91.37 + 6.6) * 24634.6345 % 1
                r3 = sin(i * 27.51 + 3.4) * 15731.743 % 1
                lx = 200 + 480 * r1
                yt = 1690 + 130 * ((lx - 440) / 300) ** 2
                ly = yt + 8 + max(0.0, 1805 - yt - 8) * r2 * 0.85
                ls = 6 + 9 * r3
                d.oval('241d17', lx + 3, ly + 4, ls, ls * 0.7, a=0.5, k=3)
                d.oval('fdf8ec/ece2ca/b8ad94', lx, ly, ls, ls * 0.75, k=2)
                d.oval('ffffff', lx - ls * 0.3, ly - ls * 0.3, ls * 0.3, ls * 0.2, a=0.6)
            d.oval('241d17', 335, 1740, 22, 15, a=0.55, k=3)
            d.shape('fdf8ec/ece2ca/b3a88f', (312, 1736), (316, 1720), (334, 1714), (350, 1722), (352, 1740), (336, 1750), (318, 1748), k=2)
            d.oval('ffffff', 324, 1724, 8, 4, a=0.6)
            d.line('f2ead6', 3, (318, 1652), (328, 1712), a=0.9 * lab)
            d.oval('120e0b', bx + 40, 1818, 95 * (0.6 + 0.4 * land), 15, a=0.6 * ba * (0.3 + 0.7 * land), k=3)
            with d.group(bx, by):
                d.shape('a5743f/7a5230/3e2614', (-64, 0), (-78, -165), (78, -165), (64, 0), a=ba, k=1)
                for s in range(1, 6):
                    d.line('2e1a0d', 2, (-64 + 128 * s / 6, 0), (-78 + 156 * s / 6, -165), a=0.6 * ba)
                for (hy, hw) in ((-22, 66), (-140, 76)):
                    d.line('3a3532', 7, (-hw, hy), (0, hy + 9, hw, hy), a=ba)
                    d.line('9c8f82', 2, (-hw, hy - 3), (0, hy + 6, hw * 0.2, hy + 5), a=0.6 * ba)
                d.oval('6b4526', 0, -165, 78, 15, a=ba)
                d.oval('4f6f78/27404a', 0, -163, 70, 11, a=ba, k=2)
                d.oval('f2d9a0', -22, -166, 18, 3, a=0.5 * ba)
                rr = 10 + 55 * (1 - rp)
                d.line('bcd6d8', 2, *[(rr * cos(k * tau / 24), -163 + rr * 0.16 * sin(k * tau / 24)) for k in range(25)], a=0.55 * rp * ba)
                d.rect('3a3532', -82, -158, 8, 16, a=ba)
                d.rect('3a3532', 74, -158, 8, 16, a=ba)
                d.line('2f2925', 5, (-78, -150), (-70, -255, 70, -255, 78, -150), a=ba)
            for i in range(7):
                d.oval('8d8070', bx + (i - 3) * 30 * (0.5 + dp), 1810 - 10 * dp, 10 + 16 * dp, 6 + 8 * dp, a=0.35 * (1 - dp) * (u > 17.7), k=3)
            d.line('e8c48a', 3, (0, 1201), (1080, 1201), a=0.7 * sa)
        with d.group(0, yw):
            d.rect('211b17/3a2d24/8e6238', -20, -700, 1120, 1900)
            d.oval('ffcf8a', -60, 880, 460, a=0.35, k=3)
            d.shape('5e4838/4a392d', (420, 1010), (640, 930, 760, 870, 830, 868), (900, 866, 1000, 930, 1100, 1000), (1100, 1010))
            d.rect('c8925a', -20, 960, 1120, 60, a=0.15)
            d.rect('4f4034/3c3128', -20, 1000, 1120, 200)
            d.shape('b9a384/9c8667/6a5947', (90, 1200), (90, 700), (380, 700), (380, 790), (620, 790), (620, 870), (820, 870), (820, 950), (990, 950), (990, 1200), k=1)
            for j in range(21):
                d.rect('b8653f/8a4529', 92, 704 + j * 24, 72 - 26 * (j % 2), 19)
                d.rect('f0b48a', 92, 704 + j * 24, 72 - 26 * (j % 2), 3, a=0.35)
            for j in range(11):
                for i in range(11):
                    r1 = sin(i * 12.9898 + j * 78.233) * 43758.5453 % 1
                    r2 = sin(i * 39.346 + j * 11.135) * 24634.6345 % 1
                    r3 = sin(i * 73.156 + j * 52.235) * 15731.743 % 1
                    r4 = sin(i * 93.989 + j * 67.345) * 35791.271 % 1
                    cx = 110 + i * 86 + j % 2 * 43 + (r1 - 0.5) * 22
                    cy = 1172 - j * 46 + (r2 - 0.5) * 12
                    tp = 700 + 90 * (cx > 380) + 80 * (cx > 620) + 80 * (cx > 820)
                    rx = 34 + 10 * r3
                    ry = 18 + 5 * r4
                    if cy - ry > tp + 8 and cx - rx > 172 and (cx + rx < 984):
                        m = [0.82 + 0.3 * (sin(k * 5.3 + i * 1.7 + j * 9.1) * 4375.5 % 1) for k in range(7)]
                        pts = [(cx + rx * cos(k * tau / 7) * f, cy + ry * sin(k * tau / 7) * f) for (k, f) in enumerate(m)]
                        with d.group(4, 5):
                            d.shape('2b231c', *pts, a=0.45)
                        d.shape(['5e5650/4a433e', 'b29872/8f7656', '877a6a/6a5e51', 'a6876a/7f644c'][int(r4 * 4)], *pts)
                        d.oval('fff0cf', cx - rx * 0.3, cy - ry * 0.35, rx * 0.45, ry * 0.3, a=0.22)
            for (sx, ya, yb) in ((380, 700, 790), (620, 790, 870), (820, 870, 950)):
                d.rect('3d3128', sx, ya, 12, yb - ya, a=0.55)
            for (xa, xb, ty) in ((90, 380, 700), (380, 620, 790), (620, 820, 870), (820, 990, 950)):
                d.rect('e7cf9f', xa, ty, xb - xa, 7, a=0.6)
            d.shape('5a4a3d/3e3229', (990, 950), (1020, 940), (1020, 1190), (990, 1200), k=1)
            d.shape('a39d92/7d776d', (822, 950), (842, 936), (984, 936), (990, 950))
            d.oval('2b231c', 694, 866, 34, 8, a=0.5, k=3)
            d.shape('9a8a74/6e604f', (660, 870), (668, 848), (700, 842), (722, 852), (720, 870))
            d.shape('b29872/7f644c', (880, 938), (890, 920), (920, 916), (936, 928), (930, 938))
            d.line('e8c48a', 3, (0, 1199), (1080, 1199), a=0.7 * sa)
        d.oval('251B16', 513, 421, 739, 281, k=3, a=0.72 * (1 - ease(u, 11.2, 11.53)))
        d.oval('180F08', 523, 1343, 711, 246, k=3, a=0.55 * ease(u, 11.2, 11.53))
    if lab:
        blit(img, text('mảnh vôi sống', BV_XBOLD, 49, (255, 241, 196)), 300, int(1625 + yf))
