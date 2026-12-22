from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    p = ease(u, 0.65, 5.36)
    s = 0.55 + 0.55 * p
    ax = 600 + 80 * p
    ay = 708 + 845 * p
    hy = 960 + s * (820 - ay)
    sf = 0.9 + 0.1 * p
    fx = 560 - 20 * p
    sn = s * 1.1
    walls = [(-760, 660, 440, 410), (-250, 700, 400, 370), (230, 640, 330, 440), (640, 690, 360, 390), (1090, 650, 400, 420), (1560, 700, 380, 370)]
    clasts = ((560, 1700, 13), (615, 1610, 16), (690, 1660, 12), (760, 1570, 15), (840, 1680, 14), (905, 1735, 11), (600, 1755, 10), (735, 1740, 17), (815, 1625, 12), (680, 1555, 10), (880, 1640, 10))
    with vector_layer(img) as d:
        d.rect('5f88aa/93b2c2/e8d4ae', 0, 0, 1080, 1920)
        d.oval('fff0c4', 30, 40, 340, 300, a=0.45, k=3)
        with d.group(540, hy, s=sf, anchor=(fx, 820)):
            d.shape('a39aa6/857b8c/5f5568', (-400, 820), (-60, 760), (140, 690), (260, 620), (330, 572), (380, 562), (440, 566), (500, 596), (560, 640), (620, 628), (680, 606), (730, 616), (790, 598), (860, 624), (960, 668), (1140, 740), (1500, 820), k=1)
            d.shape('4b4256', (440, 566), (500, 596), (560, 640), (520, 700), (430, 760), (400, 660), a=0.38)
            d.shape('4b4256', (790, 598), (860, 624), (960, 668), (1140, 740), (1000, 760), (860, 700), a=0.32)
            d.line('ece2d2', 3, (140, 690), (260, 620), (330, 572), (380, 562), a=0.55)
            [d.line('5a5064', 2, (300 + i * 34, 590 + i * 3), (240 + i * 46, 760 - i * 6), a=0.4) for i in range(5)]
            [d.line('d8cfc0', 2, (620 + i * 40, 630 - i * 2), (590 + i * 52, 720), a=0.3) for i in range(4)]
            d.rect('dccbab', -400, 730, 2000, 90, a=0.38)
            [d.oval('5b6a45/3e4a30', -380 + i * 97, 812 - i * 13 % 9, 30 + i * 11 % 20, 10 + i * 7 % 6, a=0.7) for i in range(20)]
        with d.group(540, 960, s=s, anchor=(ax, ay)):
            d.rect('bfa985/9d8767/76634c', -900, 820, 3000, 1900)
            d.rect('6f6252', -900, 820, 3000, 1900, a=0.22, k=4)
            d.rect('d8c7a6', -900, 820, 3000, 40, a=0.4)
            [d.shape('a58a6a/86705a', (x, 852), (x, 852 - h), (x + 36, 848 - h), (x + 76, 856 - h), (x + 76, 852), a=0.85) for i in range(18) for x in [-860 + i * 170] for h in [16 + i * 29 % 30]]
            [d.line('3b2c22', 6, (x, 850), (x + 6, 790)) for x in (-420, 120, 1300)]
            [d.oval('3d4a2c/2c3720', x + 6, 782, 62, 20) for x in (-420, 120, 1300)]
            [d.oval('6a7a46', x - 10, 776, 36, 8, a=0.6) for x in (-420, 120, 1300)]
            d.rect('c6b08c/ae9774', -900, 1066, 3000, 40)
            d.rect('2f2b28', -900, 1106, 3000, 106)
            [d.shape('6b6660/4a4642/34312e', (x + 4, y0 + 2), (x + 50, y0), (x + 92, y0 + 4), (x + 88, y0 + 44), (x + 40, y0 + 47), (x + 2, y0 + 42)) for rr in range(2) for i in range(32) for x in [-900 + i * 96 + rr * 48] for y0 in [1110 + rr * 50]]
            [d.line('a39c92', 2, (x + 8, y0 + 4), (x + 50, y0 + 2), a=0.4) for rr in range(2) for i in range(32) for x in [-900 + i * 96 + rr * 48] for y0 in [1110 + rr * 50]]
            [d.line('201d1b', 5, (-900, y), (2100, y + 6), a=0.45) for y in (1136, 1184)]
            d.rect('c2ad89/9a8566', -900, 1208, 3000, 12)
            for (wx, wy, ww, wh) in walls:
                b = wy + wh
                d.shape('3d2c1f', (wx, b), (wx + ww, b), (wx + ww + 1.17 * wh, b + 0.52 * wh), (wx + 1.17 * wh, b + 0.52 * wh), a=0.4)
            d.shape('3d2c1f', (168, 1100), (228, 1100), (228 + 128, 1100 + 55), (168 + 128, 1100 + 55), a=0.36)
            for (wx, wy, ww, wh) in walls:
                b = wy + wh
                tops = [(wx + ww * i / 10, wy + (i * 37 + int(wx)) % 7 * 5) for i in range(11)]
                d.shape('4a3626/2e2117', (wx + ww, tops[10][1]), (wx + ww + 22, tops[10][1] + 10), (wx + ww + 22, b + 4), (wx + ww, b))
                d.shape('e2c497/c9a679/9c7b57', (wx, b), *tops, (wx + ww, b), k=1)
                [d.shape(('d8b88c', 'c4a37a', 'ad8c66')[(rr * 5 + c * 3) % 3], (x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y), a=0.62) for rr in range(32) for c in range(16) for x in [wx + 62 + c * 28 + rr % 2 * 14] for y in [wy + 48 + rr * 14] if x + 12 < wx + ww - 50 and y + 12 < b - 56]
                [d.line('9c5a3a', 6, (wx, y), (wx + ww, y), a=0.85) for y in (b - 20, b - 33, b - 46)]
                [d.rect('b8704a/8f4f30', wx, y, 30 + 16 * (j % 2), 12, a=0.9) for j in range(32) for y in [wy + 40 + j * 14] if y + 12 < b - 50]
                [d.rect('a5603b/7e4429', wx + ww - 30 - 16 * (j % 2), y, 30 + 16 * (j % 2), 12, a=0.9) for j in range(32) for y in [wy + 40 + j * 14] if y + 12 < b - 50]
                d.rect('6a5038', wx, wy + 30, ww, wh - 30, a=0.14, k=4)
                d.shape('f0d9ae/d6b48a', *tops, *[(q[0], q[1] + 10) for q in tops[::-1]])
                d.rect('3a2a1f', wx, b - 8, ww, 8, a=0.4)
            d.rect('2a1e16/150e09', 760, 870, 84, 210)
            d.rect('c08a5c', 834, 870, 10, 210, a=0.45)
            d.rect('b06a42/8c4e2f', 748, 856, 108, 16)
            d.rect('cdbf9f/a89a7c', 156, 1080, 84, 20, k=1)
            d.rect('efe3c8/d8c8a6/a6967a', 168, 920, 60, 162, k=1)
            [d.line('9b8b6f', 2, (176 + i * 10, 926), (176 + i * 10, 1078), a=0.45) for i in range(5)]
            d.shape('e4d6b8', (166, 924), (182, 906), (198, 916), (212, 902), (230, 918), (230, 926), (166, 926))
            [d.shape('b3a089/9c8a74', (x, y), (x + 30, y - 8), (x + 62, y - 2), (x + 46, y + 11), (x + 7, y + 9), a=0.5) for i in range(18) for x in [-600 + i * 211 % 2300] for y in [1240 + i * 137 % 1300]]
            [d.oval('8a7d6e/6e6255', -600 + i * 157 % 2300, 1230 + i * 89 % 1400, 4 + i * 7 % 8, 3 + i * 5 % 4) for i in range(70)]
            [d.line('6f7a4a', 3, (x, y), (x + 5 + 3 * sin(tau * u / 2.6 + i), y - 16), a=0.55) for i in range(24) for x in [-500 + i * 173 % 2200] for y in [1240 + i * 97 % 1300]]
            d.oval('2b231c', 735, 1795, 300, 30, a=0.5, k=3)
            d.shape('2b231c', (760, 1792), (995, 1792), (1080, 1836), (840, 1836), a=0.3)
            d.shape('cfc9be/a29c92/6a655d', (460, 1790), (500, 1660, 580, 1540, 700, 1505), (790, 1488, 930, 1620, 990, 1790), k=1)
            d.shape('6e695f', (460, 1790), (500, 1660, 580, 1540, 700, 1505), (790, 1488, 930, 1620, 990, 1790), a=0.28, k=4)
            [d.oval('5b564f', 728 + (i * 67 % 200 - 100) / 100 * hw * 0.8, y + 3, 12 + i * 7 % 13, 8 + i * 5 % 6, a=0.4) for i in range(34) for y in [1545 + i * 31 % 225] for hw in [60 + (y - 1500) * 0.85]]
            [d.oval('aaa397/77726a', 725 + (i * 67 % 200 - 100) / 100 * hw * 0.8, y, 12 + i * 7 % 13, 8 + i * 5 % 6) for i in range(34) for y in [1545 + i * 31 % 225] for hw in [60 + (y - 1500) * 0.85]]
            [d.oval('4a443c', c[0] + 4, c[1] + 4, c[2], c[2] * 0.72, a=0.45) for c in clasts]
            [d.oval('f6f1e3/d8d0bd', c[0], c[1], c[2], c[2] * 0.76) for c in clasts]
            [d.oval('ffffff', c[0] - c[2] * 0.3, c[1] - c[2] * 0.3, c[2] * 0.3, a=0.55) for c in clasts]
            d.oval('2b231c', 378, 1740, 52, 11, a=0.5, k=3)
            d.shape('2b231c', (395, 1738), (430, 1738), (490, 1768), (455, 1768), a=0.3)
            d.shape('b07a46/8a5a30/5a3a1e', (330, 1640), (410, 1640), (404, 1736), (336, 1736), k=1)
            [d.line('5a3a1e', 2, (342 + i * 14, 1644), (344 + i * 13, 1732), a=0.5) for i in range(5)]
            [d.line('3f3f3c', 4, (330 + 6 * (y - 1640) / 96, y), (410 - 6 * (y - 1640) / 96, y)) for y in (1656, 1716)]
            d.oval('5a3b22', 370, 1640, 41, 10)
            d.oval('7b9a9a/52716f', 370, 1641, 35, 8)
            d.oval('eaf4ef', 360, 1639, 10, 2.2, a=0.6)
            for n in range(24):
                rx = 430 + n * 23 + 12 * sin(n * 3.16)
                ry = 1798 + 66 * sin(n * 1.871) + 34 * cos(n * 2)
                radius = 2 + n * 17 % 7
                d.oval('553E29', rx + 4, ry + 5, radius * 1.3, radius * 0.68, a=0.42)
                d.shape('CBBBA1/907964', (rx - radius, ry), (rx - radius * 0.7, ry - radius * 0.8), (rx + radius * 0.65, ry - radius), (rx + radius, ry + radius * 0.32), (rx, ry + radius * 0.5))
            for n in range(15):
                rx = 550 + n * 61 % 312
                ry = 1650 + 91 * sin(n * 1.16) + 40 * cos(n * 2)
                radius = 4 + n % 5
                d.shape('FFF3D7/CFC1A4', (rx - radius, ry), (rx - radius * 0.4, ry - radius), (rx + radius * 0.6, ry - radius * 0.5), (rx + radius, ry + radius * 0.38), (rx, ry + radius * 0.7))
        d.shape('fff0c8', (0, 0), (420, 0), (1080, 820), (1080, 1250), a=0.05)
        [d.oval('fff1cf', (i * 137 + u * 14) % 1080, 600 + (i * 83 + u * 6) % 640, 2 + i % 3, a=0.16) for i in range(24)]
        d.oval('241807', 490, 413, 710, 280, a=0.68 * ease(u, 2.1, 3.4) * (1 - ease(u, 5.26, 5.57)), k=3)
        d.oval('281B11', 471, 1343, 618, 170, a=0.64 * ease(u, 5.0, 5.36), k=3)
