from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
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
        if u < 6.62:
            glow = ease(u, 4.145, 4.18) * (1 - ease(u, 4.18, 4.8))
            press = ease(u, 3.72, 4.11)
            move = ease(u, 4.065, 4.18)
            reach = 150 * (1 - ease(u, 0.85, 3.52)) + 6 * sin(u * 4) * (1 - press)
            squash = 0.15 * press
            pan = 30 - 45 * ease(u, 0.1, 3.8)
            dots = 0
            with d.group(540, 831, s=1.13 - 0.15 * ease(u, 0, 2.65) + 0.055 * ease(u, 3.5, 4.16), anchor=(540, 848)):
                with d.group(0, pan):
                    d.rect('0b2030/17445a/132435', 0, 495, 1080, 713)
                    d.rect('113b4b/286c72/105061', 0, 510, 474, 683)
                    d.rect('316e71/133349', 488, 510, 592, 683)
                    d.rect('c2faee', 480, 540, 2, 603, 0.5)
                    for y in [518, 1185]:
                        d.rect('ffce80', 0, y, 1080, 3, 0.56)
                    d.oval('62ffdd', 846, 789, 423, 391, 0.18, 3)
                    with d.group(969, 804, s=1.115):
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
                    with d.group(0, 0):
                        hx = 564 + 147 * move
                        d.line('061a2d', 44, (564, 1190), (564, 957, hx, 804))
                        d.line('bbdce2', 32, (564, 1190), (564, 957, hx, 804))
                        d.line('f4ffff', 6, (553, 1190), (553, 957, hx - 11, 804))
                        d.rect('1b2a3a', 508, 1072, 112, 120)
                        d.rect('347180/17394e', 512, 1078, 104, 113)
                        d.oval('bae1e8/436172', 563, 1129, 23)
                        d.line('172337', 6, (549, 1135), (577, 1123))
                        with d.group(hx, 804, s=1.13):
                            d.oval('07172b', 4, 6, 48, 48, 0.76)
                            d.oval('26364d', 0, 0, 47)
                            d.oval('f8ffff/91c1cc/2a455d', 0, -2, 44, k=2)
                            d.oval('e4fff8/8fc7d1/49677a', -4, -6, 38, k=2)
                            d.oval('f0ffff', -15, -20, 12, 8, 0.93)
                            d.oval('ffffff', 0, -27, 5, 3)
                            d.line('d3fcff', 3, *[(41 * cos(0.3 + 0.09 * i), 41 * sin(0.3 + 0.09 * i)) for i in range(14)], a=0.77)
                    px = -138 + 83 * press
                    with d.group(353, 804):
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
                    with d.group(353 + px - 30 - reach, 804, s=1.32, sy=1.32 + squash):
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
                    if dots > 0:
                        for (z, x) in enumerate([px + 222 - reach, hx]):
                            if u > 1.9 + z * 1.69:
                                d.oval('69ffeb', x, 804, 56, 56, dots * 0.94, 3)
                                d.oval('052238', x, 804, 22, a=dots)
                                d.oval('faffef', x, 804, 15, a=dots)
                                d.line('fefff0', 4, (x, 770), (x, 710), a=dots * 0.75)
                                d.shape('fff398', (x, 694), (x - 16, 666), (x + 16, 666), a=dots)
        elif u < 9.51:
            run = False
            school = 0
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
            g = ease(u, 9.52, 11.48)
            with d.group(540, 834 - 88 * g, s=1.04 - 0.27 * g):
                glow = 0
                with d.group(102, -9, s=1.24):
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
                with d.group(-225, 2, s=1.79):
                    d.oval('07172b', 4, 6, 48, 48, 0.76)
                    d.oval('26364d', 0, 0, 47)
                    d.oval('f8ffff/91c1cc/2a455d', 0, -2, 44, k=2)
                    d.oval('e4fff8/8fc7d1/49677a', -4, -6, 38, k=2)
                    d.oval('f0ffff', -15, -20, 12, 8, 0.93)
                    d.oval('ffffff', 0, -27, 5, 3)
                    d.line('d3fcff', 3, *[(41 * cos(0.3 + 0.09 * i), 41 * sin(0.3 + 0.09 * i)) for i in range(14)], a=0.77)
            with d.group(0, 1286 - 418 * g):
                d.rect('a76940/c08047/4e3027', 0, 0, 1080, 1150)
                d.rect('ffe2a2', 0, 2, 1080, 8)
                for i in range(8):
                    y = 72 + i * 142
                    d.line('6a321f', 5, (-6, y), (1080, y + 53), a=0.47)
                    d.line('f1b877', 4, (-6, y + 4), (1080, y + 57), a=0.62)
                    d.line('f1b877', 3, (0, y + 27), (470, y + 84, 606, y - 7, 1081, y + 92), a=0.35)
                d.shape('fae8aa', (52, 0), (524, 0), (982, 545), (378, 491), a=0.18)
                for i in range(2):
                    with d.group(720 + 221 * i, 576 + 24 * i, r=-0.32 - 0.08 * i):
                        d.rect('8c442b', -14, -174, 29, 417)
                        d.rect('fbbb3c' if i else '39b6bc', -16, -163, 25, 402)
                        d.shape('ffe3ab', (-16, -163), (9, -163), (-4, -239))
                        d.shape('1e2837', (-9, -212), (-4, -239), (-1, -212))
                travel = ease(u, 11.35, 13.49)
                turn = travel * 13.8
                with d.group(1330 - 627 * travel, 235 + 21 * travel, s=2.47, r=0.2 - 0.32 * travel):
                    d.oval('542420', -91, 27, 135, 28, 0.67, 3)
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
            if u >= 11.29:
                with d.group(190 - 329 * (1 - ease(u, 11.36, 13.39)) + 15 * sin(u * 2), 1118, s=1.14):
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
