from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    w = ease(u, 5.9, 7.300000000000001)
    if u < 11.629999999999999:
        with vector_layer(img) as d:
            d.rect('ffe9c4/f7c98f/d98f5f', 0, 0, 1080, 1920)
            d.oval('fff8e2', 820, 300, 520, a=0.8, k=3)
            for i in range(6):
                d.rect('ffffff', i * 200 - 30, 0, 10, 1920, a=0.1)
            if w > 0:
                y0 = 1960 - 1690 * w
                d.shape('58c8e6/1d86b4/0b4a78', *[(i * 54, y0 + 12 * sin(i * 0.9 + u * 2.1) + 7 * sin(i * 0.41 - u * 1.4)) for i in range(21)], (1080, 1920), (0, 1920), a=0.93)
                for i in range(8):
                    d.line('ffffff', 3, (i * 160 - 40, y0 + 60), (i * 160 - 40, 1920), a=0.13)
                    d.line('ffffff', 3, (0, y0 + 110 + i * 190), (1080, y0 + 110 + i * 190), a=0.13)
            ph = 8.6 * min(u, 6.2) + 2.6 * max(0, u - 6.2)
            A = 0.52 - 0.17 * w
            r = A * sin(ph)
            v = cos(ph)
            if w < 1:
                for i in range(7):
                    R = 560 + i * 58
                    P = [(540 + R * sin(r - v * 0.5 * j / 8 * (1 - w)), 1260 - R * cos(r - v * 0.5 * j / 8 * (1 - w))) for j in range(9)]
                    d.line('ffffff', [7 * (1 - j / 9) for j in range(9)], *P, a=0.55 * (1 - w) * abs(v))
            with d.group(540, 1260, r=r, s=1.12):
                d.shape('2d5f8a/1c4163', (-120, 900), (-84, 60), (0, 40, 84, 60), (120, 900))
                d.shape('9a5a3a', (-60, 84), (-66, -40, -58, -160), (0, -190, 58, -160), (68, -40, 60, 84), (0, 104, -60, 84))
                d.shape('ffd9b8/f0b58c/d08a62', (-55, 82), (-61, -40, -53, -160), (0, -186, 53, -160), (63, -40, 55, 82), (0, 100, -55, 82), k=1)
                F = [(-86, -372, -126, -560, 34), (-34, -392, -46, -634, 37), (22, -392, 36, -622, 36), (74, -368, 108, -540, 31)]
                for (x, y, a, b, h) in F:
                    d.line('9a5a3a', h * 2 + 9, (x, y), (a, b))
                    d.oval('9a5a3a', a, b, h + 4.5)
                    d.oval('9a5a3a', x, y, h + 4.5)
                d.line('9a5a3a', [82, 76, 62], (86, -240), (150, -318), (196, -420))
                d.oval('9a5a3a', 196, -420, 31)
                d.shape('9a5a3a', (-58, -150), (-128, -230, -124, -390), (0, -430, 112, -386), (124, -230, 58, -150))
                for (x, y, a, b, h) in F:
                    d.line('fbcfa9', h * 2, (x, y), (a, b))
                    d.oval('fbcfa9', a, b, h)
                    d.oval('ffe3cb', a - 6, b - 6, h * 0.7, a=0.7, k=3)
                    d.line('c98a63', 3, (x * 0.6 + a * 0.4 - h * 0.7, y * 0.6 + b * 0.4), (x * 0.6 + a * 0.4 + h * 0.7, y * 0.6 + b * 0.4), a=0.6)
                    d.line('c98a63', 3, (x * 0.25 + a * 0.75 - h * 0.7, y * 0.25 + b * 0.75), (x * 0.25 + a * 0.75 + h * 0.7, y * 0.25 + b * 0.75), a=0.5)
                d.line('f8c9a2', [74, 68, 54], (86, -240), (150, -318), (196, -420))
                d.oval('f8c9a2', 196, -420, 27)
                d.shape('ffddc0/fbcba4/eeb088', (-54, -146), (-123, -230, -119, -388), (0, -424, 107, -384), (118, -230, 54, -146))
                d.oval('ffe9d6', 66, -236, 58, 72, a=0.7, k=3)
                d.oval('ffe9d6', -66, -220, 46, 80, a=0.55, k=3)
                d.line('c98a63', 4, (98, -318), (20, -300, -2, -160), a=0.7)
                d.line('c98a63', 4, (-112, -300), (-20, -280, 80, -344), a=0.65)
                d.line('c98a63', 4, (-114, -340), (-40, -330, 20, -376), a=0.6)
            if w > 0:
                y0 = 1960 - 1690 * w
                mat = [(i * 54, y0 + 12 * sin(i * 0.9 + u * 2.1) + 7 * sin(i * 0.41 - u * 1.4)) for i in range(21)]
                d.shape('58c8e6/1d86b4/0b4a78', *mat, (1080, 1920), (0, 1920), a=0.24)
                d.line('f1fdff', 7, *mat, a=0.9)
                d.line('9fe6f7', 18, *[(x, y + 14) for (x, y) in mat], a=0.35)
                for i in range(8):
                    d.line('dffaff', 4, *[(j * 60 + 20 * sin(u + i), y0 + 170 + i * 150 + 18 * sin(j * 0.8 + u * 1.6 + i * 2)) for j in range(19)], a=0.1)
                k = w * max(0, abs(v) - 0.25) * (0.6 + 0.4 * ease(u, 10.46, 10.96))
                q = 1 if v > 0 else -1
                for i in range(5):
                    R = 330 + i * 105
                    x = 540 + R * sin(r) + q * (150 + 22 * i) * cos(r)
                    y = 1240 - R * cos(r) + q * 150 * sin(r)
                    d.line('ffffff', [3, 8, 11, 8, 3], (x - q * 22, y - 74), (x + q * 18, y - 40), (x + q * 32, y), (x + q * 18, y + 40), (x - q * 22, y + 74), a=0.75 * k)
                for i in range(12):
                    t = (u * 0.6 + i / 12) % 1
                    d.oval('ffffff', 540 + 520 * sin(r - q * 0.42) + q * -90 * t + 40 * sin(i * 7), 760 + i * 53 % 240 - 150 * t, 4 + 8 * t, a=0.6 * (1 - t) * w)
    else:
        with vector_layer(img) as d:
            d.rect('1d6f98/0b4870/062440', 0, 0, 1080, 1920)
            for i in range(7):
                x = 80 + i * 165 + 40 * sin(u * 0.35 + i * 1.7)
                for j in range(9):
                    f = 0.22 + 0.09 * j
                    d.shape('bfefff', (x, -20), (x + 46 + i % 3 * 22, -20), (x + 46 + i % 3 * 22 + (-296 + i % 2 * 90 - i % 3 * 22) * f, -20 + 1700 * f), (x - 400 * f, -20 + 1700 * f), a=(0.05 + 0.02 * sin(u * 0.6 + i * 2.1)) * 0.34 * (1.02 - f))
            for i in range(34):
                d.oval('d7f6ff', (i * 197.3 + 14 * sin(u * 0.5 + i)) % 1080, (i * 331.7 - u * (9 + i % 5 * 4)) % 1920, 2.2 + i % 3, a=0.16 + 0.05 * (i % 4))
            n = ease(u, 14.540000000000001, 15.94)
            ph = 5.4 * (u - 11.68) - 2.4 * max(0, u - 14.74)
            z = ease(u, 11.629999999999999, 12.28)
            with d.group(540, 760, r=0, s=1.12 - 0.08 * z, anchor=(540, 760)):
                d.shape('0c141b', (-160, 470), (330, 420, 620, 470), (700, 520, 700, 760), (690, 1010, 560, 1060), (240, 1080, -160, 1030))
                d.shape('41525f/2a3843/18222b', (-160, 482), (330, 434, 612, 482), (688, 530, 688, 760), (678, 1000, 556, 1047), (240, 1066, -160, 1018))
                d.shape('0f1820/16232d', (-160, 540), (330, 500, 580, 536), (634, 570, 634, 760), (624, 950, 530, 992), (250, 1010, -160, 972))
                d.rect('0b1116', -160, 620, 416, 262)
                d.rect('5c6d79/c4d2da/566773', -160, 628, 408, 246)
                d.rect('ff5a2a', -160, 628, 408, 246, a=0.62 * n)
                d.oval('ff6a2a', 170, 750, 270, a=0.55 * n, k=3)
                for i in range(7):
                    d.rect('26323b', -160, 652 + i * 30, 408, 8, a=0.55)
                d.rect('8fa1ad/eef4f6/7c8e9a', 246, 728, 110, 34)
                a0 = ph
                (cx, cy) = (404, 746)
                (px, py) = (cx + 72 * cos(a0), cy + 72 * sin(a0))
                d.oval('0b1116', cx, cy, 118)
                d.oval('8b9da9/d9e4e9/6f818d', cx, cy, 111)
                d.oval('5c6e7a', cx, cy, 84)
                d.oval('9aacb7/ccd8de/8294a0', cx, cy, 78)
                for i in range(16):
                    d.oval('4c5d69', cx + 98 * cos(a0 + i * tau / 16), cy + 98 * sin(a0 + i * tau / 16), 6)
                d.oval('2b3843', cx, cy, 20)
                d.oval('eef4f6', cx - 4, cy - 5, 8)
                b = -0.42 * sin(a0)
                (lx, ly) = (640 - 88 * cos(b), 640 - 88 * sin(b))
                d.line('0b1116', 34, (px, py), (lx, ly))
                d.line('d3a24a', 24, (px, py), (lx, ly))
                d.line('f7dc9a', 6, (px - 3, py - 4), (lx - 3, ly - 4), a=0.8)
                for (x, y) in [(px, py), (lx, ly)]:
                    d.oval('0b1116', x, y, 24)
                    d.oval('e6eef2/8b9da9', x, y, 19)
                    d.oval('33424d', x, y, 7)
                vv = -0.42 * cos(a0) * (1 - 0.5 * n)
                W = [(640 + i * 42 * cos(b + vv * (i / 9) ** 2 * 1.1), 640 + i * 42 * sin(b + vv * (i / 9) ** 2 * 1.1)) for i in range(10)]
                d.line('0b1116', 38, (lx, ly), (640, 640))
                d.line('9fb1bc', 28, (lx, ly), (640, 640))
                d.shape('dfe8ea/a9bcc6', *W, *[(W[i][0] - 6, W[i][1] + 96 - 6 * i) for i in (9, 8, 7, 6, 5, 4, 3, 2, 1, 0)], a=0.96)
                d.line('16212a', [26 - 2 * i for i in range(10)], *W)
                for i in (2, 4, 6, 8):
                    d.line('2b3843', 4, W[i], (W[i][0] - 6, W[i][1] + 96 - 6 * i), a=0.8)
                (x, y) = (W[9][0] - 2, W[9][1] + 4)
                d.oval('ffd84a', x, y, 46, a=0.55, k=3)
                d.oval('5a3d00', x, y, 19)
                d.oval('fff3b0/ffd326/e89a00', x, y, 17)
                d.oval('0b1116', 640, 640, 30)
                d.oval('e6eef2/8b9da9', 640, 640, 24)
                d.oval('33424d', 640, 640, 9)
                k = abs(cos(a0)) * (0.35 + 0.65 * n)
                q = 1 if cos(a0) < 0 else -1
                for i in range(4):
                    x = 760 + i * 74
                    y = W[2 + i * 2][1] + q * -1 * (70 if q > 0 else 130)
                    d.line('dffaff', [14, 12, 10, 1], (x, y + q * -64), (x, y + q * -34), (x, y + q * -10), (x, y + q * 14), a=0.85 * k)
                    d.shape('dffaff', (x - 20, y - q * 2), (x + 20, y - q * 2), (x, y + q * 26), a=0.85 * k)
