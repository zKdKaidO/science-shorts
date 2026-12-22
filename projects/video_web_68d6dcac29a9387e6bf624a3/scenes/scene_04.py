from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    cut = 10.06
    dawn = ease(u, 3.6, 5.4)
    look = ease(u, 4.4, 5.1) * (1 - ease(u, 6.2, 7.2))
    segs = [(0, 0, 1, 0), (1, 0, 1, 0.5), (1, 0.5, 1, 1), (0, 1, 1, 1), (0, 0.5, 0, 1), (0, 0, 0, 0.5), (0, 0.5, 1, 0.5)]
    with vector_layer(img) as d:
        if u < cut:
            d.rect('040b16/0a1d31/10294a', 0, 0, 1080, 1920)
            d.rect('7fa9c4/a9cfe6/c9e6fa', 0, 0, 1080, 1920, a=0.5 * dawn)
            d.oval('e9f6ff', 860, 1260, 430, 170, a=0.2 * dawn, k=3)
            d.oval('06101c', 515, 440, 520, 170, a=0.25 + 0.3 * dawn, k=3)
            d.shape('0a1925/07121b', (0, 1400), (200, 1340, 430, 1370, 610, 1335), (800, 1300, 950, 1345, 1080, 1320), (1080, 1920), (0, 1920))
            d.shape('2a4256/1c2f3e', (0, 1400), (200, 1340, 430, 1370, 610, 1335), (800, 1300, 950, 1345, 1080, 1320), (1080, 1920), (0, 1920), a=0.6 * dawn)
            d.rect('15293a/0b1824', 0, 1496, 1080, 424)
            d.rect('5d7f97/3b5a70', 0, 1496, 1080, 424, a=0.45 * dawn)
            for i in range(80):
                ph = cycle(u, 0.5 + i % 7 * 0.035, i * 0.618034)
                x = i * 157.3 % 1140 - 40 + ph * 70
                y = ph * 2150 - 180
                d.line('b9ddf8', 2, (x, y), (x + 16, y + 78), a=0.3 - 0.12 * dawn)
            d.oval('2f6a93/16364f', 390, 1502, 200, 24, a=0.7, k=2)
            for i in range(3):
                ph = cycle(u, 1.2, i / 3.0)
                d.line('cfeaff', 2, *[(390 + (70 + 130 * ph) * cos(tau * k / 32.0), 1502 + (9 + 15 * ph) * sin(tau * k / 32.0)) for k in range(33)], a=0.55 * (1 - ph))
            d.oval('000000', 390, 1500, 110, 12, a=0.5, k=3)
            d.rect('dbeeff', 330, 630, 120, 840, a=0.08)
            d.rect('245f8c/3f8fc4/1e507a', 333, 632, 114, 836, a=0.62, k=1)
            d.rect('9fd2f5', 333, 632, 114, 836, a=0.08 + 0.1 * dawn, k=4)
            d.oval('7fc0ea', 390, 630, 58, 11, a=0.8)
            d.oval('e4f4ff', 384, 627, 40, 5, a=0.45)
            for j in range(17):
                y = 640 + j * 50
                hi = look if j == 0 else 0
                d.line('eaf6ff', 3 + 2 * hi, (334, y), (334 + (36 if j % 5 == 0 else 18) + 40 * hi, y), a=0.65 + 0.35 * hi)
            d.line('d8efff', 3, (331, 624), (331, 1470), a=0.7)
            d.line('d8efff', 3, (449, 624), (449, 1470), a=0.7)
            d.line('ffffff', 7, (347, 660), (347, 1450), a=0.28 + 0.12 * dawn)
            d.line('ffffff', 3, (437, 680), (437, 1440), a=0.18)
            d.line('e6f5ff', 4, *[(390 + 61 * cos(tau * k / 32.0), 626 + 12 * sin(tau * k / 32.0)) for k in range(33)], a=0.75)
            for side in (-1, 1):
                xs = 390 + side * 61
                pts = [(xs + side * (3 + 3 * sin(tau * (cycle(u, 0.7) - k * 0.09)) + k * 0.15), 630 + k * 54) for k in range(16)]
                d.line('8fcdf3', 6, *pts, a=0.5)
                d.line('ffffff', 2, *pts, a=0.35)
                d.line('bfe3ff', 6, (390 + side * 50, 622), (390 + side * 62, 614, 390 + side * 66, 628), a=0.7)
                for i in range(6):
                    ph = cycle(u, 0.9, i / 6.0 + (side + 1) * 0.08)
                    d.oval('d6eeff', xs + side * (8 + 30 * ph), 640 + ph * 850, 4, 6, a=0.7 * (1 - ph * 0.4))
            for i in range(5):
                ph = cycle(u, 0.45, i * 0.21)
                d.oval('e8f6ff', 352 + i * 19, 624 - 30 * sin(pi * ph), 3, a=0.8 * (1 - ph))
            d.rect('24384a/101c26', 312, 1466, 156, 32)
            d.line('6f8fa8', 2, (312, 1467), (468, 1467), a=0.7)
            g = ease(u, 9.2, 9.9)
            for k in range(9):
                d.line('ffb347', 3, (468 + k * 34, 640), (486 + k * 34, 640), a=0.7 * g)
        else:
            m = ease(u, 10.95, 11.4)
            mv = ease(u, 11.4, 11.66)
            fd = ease(u, 11.0, 11.5)
            d.rect('03070c/06111c/0a1a28', 0, 0, 1080, 1920)
            d.rect('0f2238/2a4c68/6f9cba', 0, 0, 1080, 1010, a=fd)
            d.oval('fff1d8', 840, 1000, 380, 110, a=0.45 * fd, k=3)
            d.oval('07121e', 505, 846, 520, 150, a=0.45 * fd, k=3)
            d.rect('3d6a86/24465c', 0, 1000, 1080, 90, a=fd)
            for i in range(14):
                ph = cycle(u, 4.0, i * 0.071)
                x = ph * 1240 - 80
                y = 1012 + i * 37 % 60
                d.line('e2f1fb', 2, (x, y), (x + 50, y), a=0.35 * fd)
            d.shape('8a98a2/66737c/3b454d', (0, 1150), (1080, 1090), (1080, 1920), (0, 1920), a=fd)
            for i in range(1, 12):
                x0 = i * 98
                xt = 540 + (x0 - 540) * 0.55
                d.line('2f3940', 3, (xt, 1154 - 60 * xt / 1080.0), (540 + (x0 - 540) * 1.6, 1920), a=0.5 * fd)
            for j in range(5):
                y = 1230 + j * j * 34
                d.line('2f3940', 2, (0, y), (1080, y - 24 + j * 4), a=0.35 * fd)
            for i in range(10):
                x = i * 120
                d.line('aab6bd', 6, (x, 1150 - 60 * x / 1080.0), (x, 1080 - 60 * x / 1080.0), a=fd)
            d.line('c9d4da', 8, (0, 1080), (1080, 1020), a=fd)
            d.line('ffffff', 2, (0, 1077), (1080, 1017), a=0.5 * fd)
            p = ease(u, 12.75, 13.6)
            tx = 1260 - 640 * p
            ty = 1360 - 70 * sin(pi * p)
            d.oval('000000', tx + 10, 1392, 220 * (0.6 + 0.4 * p), 22, a=0.45 * fd * (0.4 + 0.6 * p), k=3)
            with d.group(tx, ty, r=-0.05 * (1 - p), s=1.35):
                d.rect('dfe6eb/9aa6af/58646d', -200, -18, 140, 36)
                d.line('ffffff', 3, (-196, -12), (-64, -12), a=0.6)
                d.rect('3a444c', -66, -20, 8, 40)
                d.shape('f6eed8/dccb9e/a5884f', (-58, -16), (40, -16), (90, -14, 128, -2, 146, 22), (158, 44, 140, 62, 118, 56), (96, 50, 78, 30, 56, 18), (-58, 16), a=0.93)
                d.oval('ead8aa/c2a56c', 126, 46, 22, 15, a=0.9, k=2)
                d.line('8d6f3d', 2, (60, -6), (88, -2, 108, 8, 120, 24), a=0.55)
                d.line('8d6f3d', 2, (40, 6), (70, 10, 92, 22, 104, 38), a=0.45)
                d.line('ffffff', 3, (-52, -11), (30, -11, 80, -8, 112, 4), a=0.6)
            ring = ease(u, 15.3, 15.85)
            if ring > 0.05:
                d.line('bfe3ff', 5, *[(640 + 300 * cos(tau * k / 64.0 - pi / 2), 1380 + 112 * sin(tau * k / 64.0 - pi / 2)) for k in range(65) if k <= 64 * ring], a=0.85)
            warm = ease(u, 16.3, 16.9)
            if warm > 0:
                d.line('ffb347', 3, *[(640 + 326 * cos(tau * k / 64.0), 1380 + 126 * sin(tau * k / 64.0)) for k in range(65)], a=0.6 * warm)
            sc = 1 - 0.52 * m
            hit = 1 - ease(u, cut, cut + 0.5)
            with d.group(390 - 140 * mv, 640 - 340 * mv, s=sc):
                d.rect('000000', -250, -66, 800, 920, a=0.5, k=3)
                d.rect('2a3540/141c24/0b1116', -240, -80, 780, 900)
                d.rect('050806/0a0f0a', -216, -56, 732, 852)
                d.rect('1a1206', -60, 0, 120, 800)
                d.rect('ffc061/ff9a2e/c2640f', -60, 0, 120, 800, k=1)
                flick = 0.5 + 0.5 * sin(tau * cycle(u, 0.4))
                d.rect('fff0c8', -60, 0, 120, 24, a=0.25 + 0.35 * flick)
                for j in range(17):
                    d.line('ffd9a0', 3, (-96, j * 50), (-96 + (26 if j % 5 == 0 else 14), j * 50), a=0.8)
                d.rect('14181c', -60, -50, 120, 44)
                for k in range(5):
                    d.line('3a4148', 3, (-60 + k * 24, -6), (-36 + k * 24, -50), a=0.8)
                d.line('ff5a36', 7, (-110, -3), (78, -3))
                d.rect('fff0c8', -60, -8, 120, 12, a=0.85 * hit)
                bump = abs(sin(tau * cycle(u, 0.32)))
                d.shape('ffe0a8', (70, -3 - 6 * bump), (96, -16 - 6 * bump), (96, 10 - 6 * bump))
                for (mask, ox) in (('1111001', 140), ('1101101', 250), ('1110000', 400)):
                    for (q, on) in zip(segs, mask):
                        d.line('2e1c08', 12, (ox + q[0] * 80, 300 + q[1] * 150), (ox + q[2] * 80, 300 + q[3] * 150))
                        if on == '1':
                            d.line('ffb347', 26, (ox + q[0] * 80, 300 + q[1] * 150), (ox + q[2] * 80, 300 + q[3] * 150), a=0.18)
                            d.line('ffc061', 12, (ox + q[0] * 80, 300 + q[1] * 150), (ox + q[2] * 80, 300 + q[3] * 150))
                d.oval('ffc061', 362, 452, 7)
                for k in range(40):
                    d.line('000000', 2, (-216, -56 + k * 21.3), (516, -56 + k * 21.3), a=0.16)
                d.shape('ffffff', (-216, -56), (140, -56), (-216, 300), a=0.05)
    blit(img, text('Minh họa' if u < cut else 'Diễn họa', BV_XBOLD, 32, (191, 227, 255)), 200, 1590)
