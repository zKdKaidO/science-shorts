from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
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
        glow = ease(u, 11.88, 11.92) * (1 - ease(u, 11.92, 12.53))
        move = ease(u, 10.46, 11.92) - ease(u, 13.19, 13.68) - 0.065 * sin(23 * (u - 13.68)) * ease(u, 13.65, 13.76) * (1 - ease(u, 13.76, 14.53))
        live = False
        spring = ease(u, 7.58, 9.42)
        ball = 1 + 1.02 * (1 - ease(u, 7.06, 8.27))
        c = 1.45 - 0.5 * ease(u, 6.45, 9.69) + 0.17 * ease(u, 10.24, 11.75) - 0.22 * ease(u, 13, 16.4)
        z0 = ease(u, 7.12, 8.4) - ease(u, 8.48, 9.74)
        with d.group(540, (1118 - 399 * ease(u, 7.88, 9.66)) * (1 - z0) + 845 * z0 - 53 * ease(u, 10, 11.6) + 118 * ease(u, 13, 15.8), s=c * (1 - z0) + 0.68 * z0, anchor=(508 + 86 * ease(u, 10, 11.8), 756)):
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
            turn = 2
            with d.group(308, 1139, r=-0.11):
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
            if u > 9.02:
                with d.group(435 + 93 * move - 478 * (1 - ease(u, 9.02, 10.35)) - 580 * ease(u, 13.17, 13.72), 805, s=0.76, r=-0.13):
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
            if u > 14.19:
                for i in range(2):
                    g = ease(u, 14.19, 14.68) * (1 - ease(u, 15.56, 16.34))
                    with d.group(544 - i * 41, 605, s=0.7):
                        d.line('a5fff1', 10, (38, -18), (12, 5), (38, 32), a=g)
        if u < 1.25:
            with d.group(504, 877, s=1.11 - 0.41 * ease(u, 0, 1.25)):
                for i in [0, 1]:
                    x = 144 * i - 131
                    d.shape('fbf8d9', (x + 118, -94), (x, 0), (x + 118, 94), a=0.92)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_02', u, 1.25, 6.05, credit='Nguồn · Les Chatfield', fade=0.)
