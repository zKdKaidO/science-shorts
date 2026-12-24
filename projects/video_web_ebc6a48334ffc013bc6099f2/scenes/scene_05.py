from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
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
        press = ease(u, 5.32, 5.99) - ease(u, 7.04, 7.61)
        move = ease(u, 5.92, 6.52) - ease(u, 7.5, 8.22)
        glow = ease(u, 6.45, 6.52) * (1 - ease(u, 6.52, 7.16))
        squash = 0.08 * press
        reach = 9 * (1 - press)
        dots = ease(u, 1.65, 1.98)
        pan = 128
        if u < 9.58:
            with d.group(540, 900, s=0.98 + 0.04 * ease(u, 0, 3.3), anchor=(540, 900)):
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
        else:
            spring = 1
            ball = 1
            mount = 0
            tight = 0
            coil = 1
            wind = 1
            offset = 0
            wires = 1
            live = False
            split = 0
            raiseup = 0
            z = ease(u, 9.6, 11.83) - ease(u, 14.75, 16.87)
            with d.group(523, 729 - 82 * z, s=0.964 + 0.382 * z, anchor=(538 - 69 * z, 811 + 19 * z)):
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
                v = ease(u, 10.2, 13.64)
                y = 670 + 146 * v
                d.oval('39fcd3', 450, y, 89, 89, 0.78, 3)
                d.oval('e7ffff', 451, y, 12)
                if u > 13.56:
                    w = ease(u, 13.56, 14.31)
                    d.line('fcffdc', 5, (357, 816), (427, 816), a=w)
                    d.line('fcffdc', 5, (409, 801), (427, 816), (409, 831), a=w)
