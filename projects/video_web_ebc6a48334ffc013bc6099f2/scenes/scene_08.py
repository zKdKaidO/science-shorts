from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('071827/214c50/101f30', 0, 0, 1080, 1920)
        d.oval('4eb6ae', 440, 845, 880, 960, 0.38, 3)
        for i in range(9):
            d.rect('82bbb6', i * 150 - 64, 0, 2, 1580, 0.07)
            d.rect('010f20', i * 150 - 59, 0, 10, 1580, 0.11)
        d.shape('fff5b6', (0, 0), (426, 0), (1080, 950), (1080, 1260), (929, 1260), (0, 118), a=0.059)
        d.shape('fff5b6', (511, 0), (588, 0), (1080, 701), (1080, 809), a=0.075)
        d.rect('946447/56372a/1e1d29', 0, 1485, 1080, 435)
        d.rect('ffce88', 0, 1485, 1080, 6, 0.58)
        for i in range(12):
            x = i * 146 - 270
            d.line('1d151e', 5, (x, 1487), (x + (x - 545) * 1.28, 1922), a=0.45)
            d.line('e4a16b', 2, (x + 5, 1487), (x + (x - 545) * 1.28 + 5, 1922), a=0.5)
        for i in range(20):
            x = 90 + (i * 417 + 7 * u) % 970
            y = 87 + (i * 273 + 18 * sin(u * 0.63 + i * 7)) % 1510
            d.oval('ffecb3', x, y, 1 + i % 4, a=0.2 + 0.16 * sin(u + i))
        coil = 1
        wind = 1
        offset = 0
        wires = 1
        split = 1
        raiseup = 1
        mount = 1
        tight = 1
        spring = 1
        ball = 1
        press = 1
        press = 1 - ease(u, 16.79, 17.24)
        move = 1 - ease(u, 0.57, 3.57) + ease(u, 5.57, 6.38) - ease(u, 6.72, 8.23)
        glow = ease(u, 6.34, 6.38) * (1 - ease(u, 6.38, 7.04))
        for h in [8.96, 9.65, 10.16, 10.56, 10.9, 11.18, 11.445, 11.71, 11.975, 12.24, 12.505, 12.77, 13.035, 13.3, 13.565, 13.83, 14.095, 14.36, 14.625, 14.89, 15.155, 15.42, 15.685, 15.95, 16.215, 16.48]:
            lag = 0.51 if h < 9 else 0.31 if h < 10 else 0.155 if h < 10.8 else 0.11
            move += ease(u, h - lag, h) - ease(u, h + 0.019, h + lag + 0.032)
            glow = max(glow, ease(u, h - 0.02, h) * (1 - ease(u, h, h + lag + 0.1)))
        live = move < 0.1 and u > 3.41 and (u < 16.81)
        v = ease(u, 0.88, 3.23) - ease(u, 4.31, 6.21)
        end = ease(u, 17.12, 18.42)
        z = 1 - ease(u, 0, 1.94)
        if 14.89 < u < 16.66:
            school = 255
            run = True
            with d.group(0, school):
                d.rect('17434c/34717b/cef1c6', 0, 282, 1080, 1030)
                for i in range(3):
                    with d.group(i * 393 - 34, 321):
                        d.rect('fff4b6', 0, 0, 362, 570)
                        d.rect('51b1ca/abecf5/fbe49b', 12, 14, 338, 543)
                        for h in range(3):
                            d.oval('fffbe9', 120 + h * 52, 134 - 30 * (h % 2), 76, 33 + 19 * (h % 2))
                        for h in range(5):
                            d.oval('72b981/287469', 48 + h * 61, 436 + 40 * sin(i + h), 72, 116)
                        d.rect('e2d5a2', 14, 317, 334, 11)
                        d.rect('ffe8a3', 172, 15, 12, 532)
                d.rect('de8d55/7c4030', 0, 875, 1080, 33)
                d.rect('496054/173448', 0, 907, 1080, 509)
                if run:
                    d.rect('fcd68a/c28b52/754739', 0, 1030, 1080, 440)
                    for z in range(7):
                        d.line('8a6546', 5, (z * 190, 1031), (z * 242 - 195, 1464))
                for i in range(3):
                    step = sin(u * 19 + i * 3)
                    look = ease(u, 7.3 + 0.22 * i, 8.09 + 0.22 * i)
                    xx = 148 + i * 353 + (u - 15.53) * 884 if run else 164 + i * 364
                    yy = 745 - 52 * abs(step) - i * 22 if run else 721 + look * 128 - 57 * (i % 2)
                    with d.group(xx, yy, s=0.72 if run else 1.01, r=0.19 if run else 0.13 * look * (i - 1)):
                        for z in [-1, 1]:
                            with d.group(54 * z, 263, r=z * step * 0.77 if run else 0):
                                d.rect('1b3351', -39, 1, 77, 159)
                                d.oval('fffce8', -1, 155, 41, 34)
                                d.oval('19334d', 23, 169, 73, 31)
                            with d.group(82 * z, 138, r=-z * step if run else -0.06 * z):
                                d.oval('efab7c', 0, 73, 28, 98)
                                d.rect('fff7d4', -37, -13, 76, 79)
                        d.shape('fffceb/b6dcde', (-104, 272), (-97, 142), (-87, 81, 83, 81, 94, 142), (106, 272))
                        d.shape('ef4836', (-57, 92), (53, 92), (6, 154), (27, 225), (-14, 195), (-4, 151))
                        d.rect('243750', -101, 262, 203, 60)
                        if i == 1:
                            d.oval('242138', -113, 2, 52, 89)
                            d.oval('242138', 117, 10, 55, 86)
                        d.oval('332031/172237', 0, -36, 136, 143)
                        d.oval('ffe4a3/ed965e', 0, 5, 124, 111)
                        d.oval('ef9c72', -119, 37, 23, 31)
                        d.oval('ef9c72', 119, 37, 23, 31)
                        d.shape('493040/142138', (-128, 13), (-128, -181, 100, -180, 131, -2), (77, -31), (53, -70), (11, -21), (-42, -4), (-18, -47), (-94, -14))
                        for e in [-1, 1]:
                            ex = 50 * e + (27 if run else 0)
                            d.oval('fffbe3', ex, 35, 28, 29)
                            d.oval('252338', ex + (13 if run else 0), 34 + 13 * look, 14, 18)
                            d.oval('ffffff', ex + 6, 29 + 13 * look, 5)
                            d.oval('ef755d', e * 83, 64, 19, 8, 0.71)
                        if run:
                            d.shape('702233', (-14, 69), (53, 61), (27, 119, -14, 69))
                        else:
                            d.oval('64313a', 3, 81, 11, 11 + 5 * look)
                if not run:
                    for i in range(3):
                        x = i * 362
                        d.rect('7f4733', x + 35, 1052, 25, 327)
                        d.rect('7f4733', x + 296, 1052, 25, 327)
                        d.rect('703428', x + 5, 1050, 349, 135)
                        d.rect('f8b45f/b65b32', x + 5, 1040, 349, 48)
                        d.rect('20506a', x + 64, 1014, 159, 27)
                        d.rect('fff3c6', x + 69, 1018, 153, 17)
                    if u > 8.04:
                        with d.group(525, 452, s=0.58 + 0.42 * ease(u, 8.04, 8.37)):
                            d.oval('fdf3cb', 0, 0, 183, 110)
                            d.oval('fdf3cb', 35, 126, 20)
                            d.oval('fdf3cb', 49, 160, 10)
                            with d.group(0, 0, r=-0.41):
                                d.line('526375', 28, (-117, 0), (66, 0))
                                d.line('b8dae6', 16, (-119, -5), (70, -5))
                                d.oval('456073', 75, 0, 59, 41)
                                d.oval('efffff/7b9fb9', 74, -2, 53, 35)
                                d.oval('476882/ceebea', 76, 0, 43, 27)
                    d.rect('0b2337', 0, 1177, 1080, 257, 0.94)
        else:
            close = ease(u, 10.43, 11.23) - ease(u, 11.84, 12.82)
            z0 = ease(u, 7.33, 8.2) - ease(u, 8.25, 8.98)
            with d.group(539, (718 - 124 * z - 123 * v + 294 * ease(u, 7.71, 8.33) + 63 * close + 151 * end) * (1 - z0) + 863 * z0, s=(0.96 + 0.196 * z + 0.26 * v + 0.43 * close + 1.205 * end) * (1 - z0) + 0.695 * z0, anchor=(542 - 68 * v + 95 * close - 100 * end, 806 - 57 * z - 75 * close)):
                d.rect('0a1e2a', 55, 431, 982, 824)
                d.rect('ffdb87/be7543/694133', 40, 408, 980, 823)
                d.rect('442827', 53, 422, 954, 795)
                d.rect('285a63/194252/0e273e', 60, 428, 940, 782)
                d.oval('3fb5af', 653, 805, 502, 404, 0.42, 3)
                for xx in [88, 970]:
                    for yy in [458, 1182]:
                        d.oval('0a2035', xx + 3, yy + 5, 17)
                        d.oval('ffe8a5/ba692b', xx, yy, 15)
                        d.line('724533', 5, (xx - 9, yy + 4), (xx + 9, yy - 4))
                for i in range(5):
                    d.line('eeecbf', 2, (110, 499 + i * 148), (943, 499 + i * 148), a=0.056)
                with d.group(819, 670):
                    d.oval('06121c', 18, 25, 211, 206, 0.75, 3)
                    d.oval('311e24', 0, 5, 186)
                    d.oval('fff3b7/c67e2d/66261d', 0, 0, 184)
                    d.oval('563020', 1, 1, 177)
                    d.oval('fff6ba/df953d/732913', 1, 0, 173, k=2)
                    d.oval('ffc54f/e49332/9c3d17', 0, -6, 167, 161)
                    d.oval('ffef9d/ffbc48/9e461a', -7, -12, 158, 152, k=2)
                    d.oval('ffffac', -66, -89, 115, 83, 0.82, 3)
                    d.line('fffacd', 11, *[(-148 * cos(0.22 + i * 0.048) - 2, -148 * sin(0.22 + i * 0.048) - 5) for i in range(24)], a=0.9)
                    d.line('ffe09a', 5, *[(155 * cos(i * 0.075), 152 * sin(i * 0.075) - 4) for i in range(18)], a=0.57)
                    d.line('fff5b6', 4, *[(173 * cos(i * 0.088), 173 * sin(i * 0.088)) for i in range(36)], a=0.61)
                    d.oval('fffbce', -77, -119, 19, 7, 0.77)
                    for (r, col) in [(60, 'fdb84c'), (57, '904622'), (51, 'fdcd65'), (46, '75371d'), (38, 'fbd88e'), (30, '301f25')]:
                        d.oval(col, 0, 0, r)
                    d.oval('fff8de/c2c0ae/475362', 0, -4, 25)
                    with d.group(0, -4, r=-0.55):
                        d.rect('374252', -20, -4, 40, 8)
                        d.rect('fdf7dc', -19, 4, 38, 2)
                    if glow > 0:
                        for i in range(3):
                            r = 202 + i * 27 + 25 * (1 - glow)
                            d.line('ffeb86', 9 - i * 2, *[(-r * cos(0.38 + t * 0.036), -r * sin(0.38 + t * 0.036)) for t in range(20)], a=glow)
                            d.line('fff3a9', 9 - i * 2, *[(r * cos(0.36 + t * 0.03), r * sin(0.36 + t * 0.03)) for t in range(20)], a=glow)
                if wires > 0:
                    leftx = 454 - 154 * split
                    lefty = 1078 - 262 * raiseup
                    corner = 213
                    ends = [[(826, 1146), (938, 1146), (938, 936), (792, 936)], [(644, 1146), (644, 1173), (260, 1173), (260, 1130)], [(260, 1097), (260, 1078), (leftx, 1078), (leftx, lefty)] if raiseup > 0.002 else [(260, 1097), (260, 1078), (leftx, 1078)], [(454, 1078), (568, 1078), (568, 966)]]
                    for (i, pts) in enumerate(ends):
                        d.line('0b1b2e', 22, *pts, a=wires)
                        d.line('ee6841' if i < 2 else '63c0e9', 14, *pts, a=wires)
                        d.line('ffef9c' if live else 'fff2c2', 7 if live else 2, *pts, a=wires * (1 if live else 0.4))
                    with d.group(736, 1146, s=max(0.01, wires)):
                        d.rect('a8b1a5/384d61', -103, -17, 208, 36)
                        d.rect('0e1a28', -93, -42, 184, 83)
                        d.rect('314359/192535/0c101e', -90, -39, 178, 76)
                        d.rect('ffe59e/ee8243/8d3823', 22, -39, 66, 76)
                        d.rect('f8f3dc', 15, -39, 8, 76)
                        d.rect('d7f8f2', -75, -4, 29, 7)
                        d.rect('fffad6', 38, -4, 31, 7)
                        d.rect('fffad6', 50, -16, 7, 31)
                        d.rect('fffad6', -88, -36, 175, 5, 0.68)
                    with d.group(260, 1113, s=0.43 * max(0.01, wires)):
                        px = -138 + 83 * press
                        d.rect('102735', 0, -145, 112, 290)
                        d.rect('88bcbc/317076/13384d', 4, -139, 107, 278)
                        d.rect('ffdda1/b47941/713e2b', 0, -147, 15, 294)
                        for yy in [-119, 119]:
                            d.oval('092537', 56, yy, 12)
                            d.oval('eddba3/63828e', 56, yy - 2, 10)
                            d.line('364b54', 3, (50, yy + 2), (62, yy - 6))
                        d.rect('34435a', -54, -56, 59, 112)
                        d.rect('fcffec/7393a1/2d4152', -54, -44, 55, 88)
                        d.rect('041824', -22, -80, 30, 160)
                        d.rect('fff8b8/c58c4d/73342b', -20, -76, 26, 152)
                        d.rect('fa4740/a5252b/4c1222', px, -84, -22 - px, 168)
                        d.oval('981c2e', px + 5, 0, 31, 84)
                        d.oval('ff5741/df2432/9d1231', px, 0, 30, 81)
                        d.line('ffb181', 6, (px - 21, -46), (px - 11, -81, px + 10, -77), (-28, -77))
                        d.rect('ff7151', px + 14, -64, -36 - px, 12, 0.9)
                        d.rect('672339', px + 10, 60, -32 - px, 15, 0.8)
                        if press > 0.96:
                            d.oval('ffd76d', -8, -79, 85, 75, 0.67, 3)
                            d.oval('fff9b0', 51, 0, 11)
                        with d.group(px - 30 - 242 * (1 - press), 0, s=1.18):
                            d.shape('713e34', (-470, -11), (-409, -105, -308, -95, -234, -65), (-63, -67), (22, -69, 30, 58, -43, 65), (-203, 72), (-218, 192, -325, 233, -466, 163))
                            d.shape('fff0b3/ffa779/c95843', (-461, -21), (-400, -105, -315, -88, -237, -60), (-65, -62), (18, -65, 22, 51, -45, 56), (-260, 66), (-324, 90, -372, 157, -461, 151))
                            for i in range(3):
                                with d.group(-382 - i * 37, 56 + i * 52, r=0.1 - 0.14 * i):
                                    d.oval('6a3033', 27, 21, 125 - i * 9, 50)
                                    d.oval('ffc48a/e37353/aa4941', 27, 16, 121 - i * 9, 48)
                                    d.line('ffc495', 4, (93, -9), (121, -1, 123, 19), a=0.72)
                            d.shape('834036', (-115, -52), (-55, -67, -13, -43, -18, -7), (-33, 17, -108, 17, -120, -6), (-127, -29, -115, -52))
                            d.shape('fff3cf/ffc5ac', (-111, -49), (-56, -62, -15, -41, -23, -7), (-52, 14, -104, 11, -114, -7), (-122, -29, -111, -49))
                            d.oval('ffffff', -72, -38, 31, 6, 0.72)
                            d.line('a05346', 4, (-184, -40), (-200, -16, -184, 8), a=0.54)
                            d.line('a05346', 3, (-171, -34), (-179, -18, -172, 3), a=0.43)
                            d.rect('27527d/246681/102641', -670, -70, 229, 278)
                            d.rect('e0fbfa/6ab0c6/1b445c', -501, -80, 69, 297)
                            d.oval('f5ceb0', -467, 156, 15)
                if mount > 0:
                    with d.group(300, 816, s=max(0.01, mount)):
                        d.rect('092333', -25, -57, 60, 122)
                        d.rect('748392/30456a', -23, -52, 49, 109)
                        for yy in [-32, 32]:
                            d.oval('d3fcfb/377080', 0, yy, 11)
                    with d.group(440 - 72 * (1 - tight), 816, s=mount):
                        turn = tight * 21
                        d.oval('0b0f1c', -73, 7, 101, 22, 0.42, 3)
                        d.rect('fff9b5/f7b447/914017', -145, -14, 145, 28)
                        for i in range(13):
                            x = -136 + i * 10
                            d.line('8a481c', 5, (x - 5, -14), (x + 2, 14))
                            d.line('ffffbe', 2, (x - 2, -14), (x + 5, 14))
                        d.oval('ffe494', -2, 0, 4, 14)
                        d.rect('76401f', -164, -30, 30, 60)
                        d.rect('fff9b0/f6af35/9d3f18', -166, -28, 26, 56)
                        d.oval('ffdf82', -165, 0, 13, 28)
                        d.oval('a44f27', -166, 0, 10, 24)
                        d.oval('fbd467', -167, -2, 9, 22)
                        d.line('73331a', 5, (-174, -19 * sin(turn)), (-159, 19 * sin(turn)))
                    if live:
                        d.line('fff67c', 6, (300, 816), (440, 816))
                        d.oval('ffdc63', 440, 816, 90, 90, 0.87, 3)
                if coil > 0:
                    with d.group(656 + offset, 929 + 40 * (1 - coil), s=max(0.02, coil), anchor=(656, 929)):
                        if live:
                            d.oval('ffb336', 659, 929, 339, 208, 0.64, 3)
                            for i in range(3):
                                rr = 66 + 15 * i + 3 * sin(6 * u)
                                d.line('80fff1', 3, *[(659 + (172 + 16 * i) * cos(t * 0.10472), 929 + rr * sin(t * 0.10472)) for t in range(61)], a=0.74 - i * 0.13)
                        d.rect('061c32', 518, 906, 318, 72)
                        d.rect('dee9ea/82a4b7/3f586f', 514, 900, 314, 57)
                        d.rect('fffcdc', 514, 900, 315, 6)
                        d.rect('6386a0', 514, 948, 311, 6)
                        d.rect('9baab2/617489/213451', 552, 867, 237, 124)
                        for xx in [548, 780]:
                            d.rect('0a1c2c', xx - 6, 852, 29, 157)
                            d.rect('bdcedc/47627d/304559', xx - 5, 849, 22, 154)
                            d.rect('ecfff8', xx - 4, 853, 19, 9)
                        for i in range(14):
                            a0 = min(1, max(0, wind * 14 - i))
                            x = 574 + 15 * i
                            if a0 > 0.01:
                                with d.group(x, 930, s=1, sy=a0):
                                    d.oval('5f2818', 0, 0, 13, 72)
                                    d.oval('ffd996/f07632/a53819', 0, -2, 10, 68)
                                    d.oval('fff1a0', 0, -35, 6, 12, 0.76)
                                    d.line('ff9a3f', 4, (-2, 23), (-1, 52), a=0.6)
                                    if live:
                                        d.oval('fffb80', 0, -12, 6, 52, 0.46 + 0.41 * cos(i * 0.8 - u * 8))
                if live:
                    for i in range(3):
                        with d.group(497 + 5 * sin(12 * u), 914 + 16 * i):
                            d.line('fff099', 4, (-6, -5), (0, 0), (-6, 5))
                hx = 454 + 134 * move
                path = [(454 + 134 * move * (3 - v / 16) * (v / 16) ** 2 * 0.5, 1078 - 408 * (v / 16)) for v in range(17)]
                if spring > 0:
                    with d.group(454, 1078, s=1, sy=max(0.01, spring), anchor=(454, 1078)):
                        d.line('0a1b2c', 43, *[(x + 7, y + 6) for (x, y) in path])
                        d.line('142236', 35, *path)
                        d.line('afdae7', 27, *path)
                        d.line('f8ffff', 6, *[(x - 9, y) for (x, y) in path])
                        d.line('5f859a', 8, *[(x + 8, y) for (x, y) in path])
                        if live:
                            d.line('fff479', 7, *path[:12])
                    d.rect('081628', 406, 1046, 100, 46)
                    d.rect('abbec1/52798b/233a59', 409, 1042, 90, 40)
                    for x in [426, 482]:
                        d.oval('eeddad/875035', x, 1062, 10)
                        d.line('2e333c', 4, (x - 5, 1066), (x + 5, 1058))
                with d.group(hx, 670, s=ball):
                    d.oval('07172b', 4, 6, 48, 48, 0.76)
                    d.oval('26364d', 0, 0, 47)
                    d.oval('f8ffff/91c1cc/2a455d', 0, -2, 44, k=2)
                    d.oval('e4fff8/8fc7d1/49677a', -4, -6, 38, k=2)
                    d.oval('f0ffff', -15, -20, 12, 8, 0.93)
                    d.oval('ffffff', 0, -27, 5, 3)
                    d.line('d3fcff', 3, *[(41 * cos(0.3 + 0.09 * i), 41 * sin(0.3 + 0.09 * i)) for i in range(14)], a=0.77)
                if u < 4.6 or u > 17:
                    rr = 74 - 34 * ease(u, 2.58, 3.75)
                    d.line('fff98c', 4, *[(440 + rr * cos(jj * pi / 30), 816 + rr * sin(jj * pi / 30)) for jj in range(61)], a=v + end)
                    d.oval('ffe47c', 440, 816, 106, 93, (end + v) * 0.52, 3)
                if 12.76 < u < 14.79:
                    d.line('feeb90', 7, *[(195 + 92 * cos(i * pi / 27), 1112 + 89 * sin(i * pi / 27)) for i in range(55)], a=0.77)
