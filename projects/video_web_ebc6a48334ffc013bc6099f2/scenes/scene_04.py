from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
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
        press = 1 - ease(u, 8.09, 8.65) + ease(u, 10.47, 10.91) - ease(u, 11.73, 12.15)
        move = 1 - ease(u, 8.26, 8.79) + ease(u, 10.86, 10.97) - ease(u, 11.88, 12.27)
        glow = ease(u, 10.94, 10.97) * (1 - ease(u, 10.97, 11.53))
        for h in [12.78, 13.3, 13.76, 14.16, 14.53, 14.88, 15.21]:
            press += ease(u, h - 0.168, h - 0.04) - ease(u, h + 0.026, h + 0.139)
            move += ease(u, h - 0.08, h) - ease(u, h + 0.06, h + 0.157)
            glow = max(glow, ease(u, h - 0.026, h) * (1 - ease(u, h, h + 0.216)))
        squash = 0.24 * (ease(u, 1.71, 2.26) - ease(u, 2.92, 3.64)) + 0.04 * press
        reach = 35 * (1 - press) + 65 * ease(u, 15.32, 16.24)
        dots = 0
        pan = -41 + 177 * ease(u, 7.1, 8.03)
        with d.group(540, 832, s=1 + 0.04 * sin(u * 0.59), anchor=(540, 832)):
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
            if 1.64 < u < 3.4:
                with d.group(135, 768 + pan):
                    for i in range(3):
                        m = ease(u, 1.64, 2.01) - ease(u, 2.55, 3.4)
                        d.line('ffce66', 8, (-105 + i * 63, -180), (-68 + i * 64, -122), a=m)
            if 4.77 < u < 7.82:
                with d.group(716, 944 + pan):
                    for i in range(3):
                        z = i * 28 + 19 * cycle(u, 0.8)
                        d.line('ffc25b', 8, (z, 0), (z + 17, 14), (z, 30), a=ease(u, 4.77, 5.17) - ease(u, 7.1, 7.82))
