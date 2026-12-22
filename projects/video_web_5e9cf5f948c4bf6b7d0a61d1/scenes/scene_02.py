from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    eA = ease(u, 0.0, 0.9)
    eB = ease(u, 7.3, 8.1)
    eC = ease(u, 8.56, 9.8)
    z = 2.571 - 0.904 * eA - 0.191 * eB - 0.476 * eC
    py = 900 - 103 * eA - 222 * eB - 37 * eC
    p = min(1.0, max(0.0, (u - 4.02) / 3.1))
    sec = min(101, int(101 * p + 0.001))
    dg = '0123456789'
    lab = (dg[sec // 100] if sec > 99 else '') + (dg[sec // 10 % 10] if sec > 9 else '') + dg[sec % 10] + ' s'
    fl = max(0.0, 1.0 - abs(u - 7.25) / 0.45)
    blueA = ease(u, 2.4, 3.6)
    bA = ease(u, 3.8, 4.2) * (1.0 - ease(u, 7.3, 7.9))
    st = [ease(u, 8.75 + 0.13 * i, 9.35 + 0.13 * i) for i in range(5)]
    st2 = [ease(u, 9.0 + 0.22 * i, 9.6 + 0.22 * i) for i in range(2)]
    ch = 0.5 + 0.5 * sin(tau * cycle(u, 0.62))
    dx = 560 + 95 * sin(u * 2.3)
    dy = 300 + 28 * sin(u * 3.7 + 1.0)
    bob = 5 * sin(u * 4.6)
    hx = 440 + 0.08 * (dx - 440)
    pwx = 405 + 0.35 * (dx - 405)
    pwy = 272 + 0.35 * (dy - 272)
    ex = max(-1.0, min(1.0, (dx - hx) / 200.0))
    q = ease(u, 7.12, 7.9)
    rx = 540 + 224 * z
    ry = py - 40 * z
    sx0 = 1080
    sy0 = ry + 260
    with vector_layer(img) as d:
        d.rect('070c16', 0, 0, 1080, 1920)
        with d.group(540, py, s=z, anchor=(540, 538)):
            d.rect('0c1828/122339/0b1422', 0, 0, 1080, 1100)
            d.rect('060a13/0c1727', 0, 0, 1080, 250)
            for x in (180, 420, 660, 900):
                d.oval('cfe6ff', x, 205, 90, 10, a=0.22, k=3)
            for i in range(9):
                d.line('1b2e48', 2, (60 + 120 * i, 270), (60 + 120 * i, 1060), a=0.5)
            d.rect('0b2a3f/08192a', 70, 470, 210, 130)
            d.line('4fd1c5', 3, *[(85 + 10 * i, 535 + 22 * sin(0.9 * i + 3 * u)) for i in range(19)], a=0.85)
            d.rect('0b2a3f/08192a', 800, 470, 210, 130)
            for i in range(6):
                h = 25 + 18 * (0.5 + 0.5 * sin(1.7 * i + 2 * u))
                d.rect('3e7fb0', 822 + 28 * i, 562 - h, 18, h, a=0.8)
            d.rect('1a2c40', 820, 578, 170, 10)
            if p > 0.01:
                d.rect('9fe3ff', 820, 578, 170 * p, 10)
            d.oval('ffb86b', 540, 545, 360, 240, a=0.24, k=3)
            d.rect('04070c/0b1018', 316, 406, 448, 264)
            with d.group(330, 420, s=0.6):
                d.rect('f6c983/e3954f/8a4520', 0, 0, 700, 394)
                d.oval('fff1c8', 560, 70, 180, 120, a=0.35, k=3)
                d.shape('8a3f2c/5a2419', (0, 170), (40, 150, 660, 150, 700, 170), (700, 394), (0, 394))
                d.shape('a24e34/6b2b1b', (0, 282), (350, 262, 700, 282), (700, 394), (0, 394))
                d.oval('2a0e06', 330, 302, 150, 18, a=0.4, k=3)
                with d.group(0, bob):
                    d.line('c9702f', 16, (215, 268), (140, 250, 165, 175))
                    d.oval('f2a756/cf7330/7f3712', 320, 250, 125, 58)
                    for i in range(4):
                        d.line('8a3a12', 7, (265 + 32 * i, 198), (255 + 32 * i, 232, 268 + 32 * i, 262), a=0.7)
                    d.oval('e08c3e', 238, 286, 42, 24)
                    d.line('e9964a', 18, (405, 272), (pwx, pwy))
                    d.oval('f9c48a', pwx, pwy, 12, 9)
                    d.shape('e5913f', (hx - 42, 188), (hx - 30, 142), (hx - 8, 172))
                    d.shape('e5913f', (hx + 8, 170), (hx + 34, 140), (hx + 44, 186))
                    d.oval('f4b060/d57a33', hx, 206, 52, 46)
                    d.oval('cfe08a', hx - 16, 200, 8, 9)
                    d.oval('cfe08a', hx + 18, 200, 8, 9)
                    d.oval('1a1208', hx - 16 + 3 * ex, 200, 2.5, 7)
                    d.oval('1a1208', hx + 18 + 3 * ex, 200, 2.5, 7)
                    d.oval('ffe3c0', hx + 4, 224, 18, 12)
                    d.oval('c0505a', hx + 4, 216, 5, 3.5)
                d.oval('ff6b6b', dx, dy, 22, a=0.35, k=3)
                d.oval('ff3b3b', dx, dy, 7)
                d.rect('2a1a10', 0, 376, 700, 10, a=0.6)
                d.rect('ffc35a', 0, 376, 700, 10)
                d.shape('ffffff', (420, 0), (560, 0), (380, 394), (240, 394), a=0.05)
            d.line('9fe3ff', 6, (316, 406), (764, 406), (764, 670), (316, 670), (316, 406), a=0.9 * fl)
            d.rect('0b131f/060a12', 0, 1100, 1080, 820)
            for (i, x) in enumerate((250, 400, 560, 710, 850)):
                hy = 1030 - 65 * st[i]
                d.shape('1c283b/0e1522', (x - 54, hy + 170), (x - 46, hy + 54), (x - 18, hy + 34), (x + 18, hy + 34), (x + 46, hy + 54), (x + 54, hy + 170))
                d.oval('243147/111926', x, hy, 22, 26)
                d.line('e3aa6a', 3, *[(x + 22 * cos(-2.7 + 0.11 * j), hy + 26 * sin(-2.7 + 0.11 * j)) for j in range(20)], a=0.45)
                if i % 2 == 0 and st[i] > 0.02:
                    d.line('1c283b', 13, (x + 40, hy + 52), (x + 58, hy + 20), (x + 60, hy + 48 - 66 * st[i] - 8 * ch * st[i]))
            d.shape('2c3d56/18243a', (70, 1060), (1010, 1060), (1060, 1150), (20, 1150))
            d.rect('10182a/0a101b', 20, 1150, 1040, 90)
            for x in (325, 480, 635, 780):
                d.rect('0a111c', x - 34, 1004, 68, 52)
                d.line('4fa3ff', 3, (x - 30, 1004), (x + 30, 1004), a=0.6)
            for (j, x) in enumerate((770, 950)):
                hy = 1440 - 80 * st2[j]
                d.shape('151f30/0a101b', (x - 120, hy + 260), (x - 100, hy + 110), (x - 40, hy + 72), (x + 40, hy + 72), (x + 100, hy + 110), (x + 120, hy + 260))
                d.oval('1d283c/0d1420', x, hy, 46, 54)
                d.line('e3aa6a', 4, *[(x + 46 * cos(-2.7 + 0.11 * m), hy + 54 * sin(-2.7 + 0.11 * m)) for m in range(20)], a=0.4)
                if st2[j] > 0.02:
                    d.line('151f30', 26, (x - 86, hy + 100), (x - 118, hy + 40), (x - 112, hy + 90 - 150 * st2[j] - 12 * ch * st2[j]))
            d.shape('24344b/101826', (0, 1520), (1080, 1520), (1080, 1600), (0, 1600))
            d.rect('0c121e/05080e', 0, 1600, 1080, 320)
        if bA > 0.01:
            d.line('b48cff', 3, (sx0, sy0), (rx, ry), a=0.45 * bA)
            if p < 1.0:
                d.oval('f2e8ff/b48cff', sx0 + (rx - sx0) * p, sy0 + (ry - sy0) * p, 16, a=bA, k=2)
        d.oval('16202f/0a0f19', 230, 1290, 128, a=0.92, k=2)
        d.line('ffc35a', 10, *[(230 + 100 * cos(tau * i / 72), 1290 + 100 * sin(tau * i / 72)) for i in range(73)])
        for i in range(15):
            g = -pi / 2 + tau * i / 15
            d.line('ffe2a6', 3, (230 + 78 * cos(g), 1290 + 78 * sin(g)), (230 + 90 * cos(g), 1290 + 90 * sin(g)))
        d.line('ffc35a', 6, (230, 1290), (230, 1208))
        d.oval('ffc35a', 230, 1290, 9)
        if blueA > 0.01:
            d.oval('16202f/0a0f19', 490, 1290, 128, a=0.92 * blueA, k=2)
            d.line('2b4a63', 10, *[(490 + 100 * cos(tau * i / 72), 1290 + 100 * sin(tau * i / 72)) for i in range(73)], a=blueA)
            for m in range(11):
                g = -pi / 2 + tau * m * 10 / 101
                d.line('cfeeff', 3, (490 + 76 * cos(g), 1290 + 76 * sin(g)), (490 + 90 * cos(g), 1290 + 90 * sin(g)), a=blueA)
            if p > 0.02:
                d.line('9fe3ff', 10, *[(490 + 100 * cos(-pi / 2 + tau * p * i / 60), 1290 + 100 * sin(-pi / 2 + tau * p * i / 60)) for i in range(61)])
            ha = -pi / 2 + tau * p
            d.line('9fe3ff', 6, (490, 1290), (490 + 82 * cos(ha), 1290 + 82 * sin(ha)), a=blueA)
            d.oval('9fe3ff', 490, 1290, 9, a=blueA)
            if q > 0.0 and q < 1.0:
                d.line('9fe3ff', 4, *[(490 + (100 + 70 * q) * cos(tau * i / 72), 1290 + (100 + 70 * q) * sin(tau * i / 72)) for i in range(73)], a=0.8 * (1.0 - q))
    blit(img, text('15 s', BV_XBOLD, 40, (255, 195, 90)), 230, 1335)
    blit(img, text('thời lượng phim', BV_XBOLD, 28, (255, 214, 150)), 230, 1445)
    if blueA > 0.5:
        blit(img, text(lab, BV_XBOLD, 40, (159, 227, 255)), 490, 1335)
        blit(img, text('ánh sáng đi', BV_XBOLD, 28, (175, 228, 255)), 490, 1445)
        blit(img, text('≈ 30 triệu km', BV_XBOLD, 28, (175, 228, 255)), 490, 1480)
