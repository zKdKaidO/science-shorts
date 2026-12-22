from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        bend = ease(u, 2.96, 9.2)
        angle = 0.65 * bend
        flash = 0
        with d.group(520, 573, s=0.81, anchor=(510, 816)):
            d.shape('699b48/325234/102328', (-30, 837), (300, 744, 700, 896, 1110, 784), (1100, 1490), (-10, 1520))
            d.shape('ffad66/b93637/511a2a', (-5, 840), (300, 753, 700, 901, 1090, 795), (1090, 1000), (520, 1160, 260, 928, -10, 1000))
            for i in range(22):
                x = i * 52 - 10
                d.oval('5d1321', x, 870 + 20 * sin(i * 0.4), 21, 13, a=0.8)
                d.oval('e57856', x, 867 + 20 * sin(i * 0.4), 17, 9)
                d.line('bedc84', 4, (x, 1130), (x - 20, 1210, x + 80, 1280, x + 65, 1400), a=0.38)
            d.oval('371725', 510, 839, 111, 32, k=2)
            d.oval('ffc77a/b86d39/6a1929', 510, 823, 83, 29, k=2)
            with d.group(510, 816, r=angle):
                d.shape('ffdf99/dda050/8b341a', (-40, 0), (-16, -93, -16, -163, -10, -234), (-4, -300, 0, -315, 2, -313), (12, -276, 10, -120, 36, 0), k=1)
                d.line('fff1bc', 3, (-19, -21), (-8, -151, 0, -300))
            d.oval('fff48f', 510, 824, 185, 110, k=3, a=0.8 * flash)
            d.oval('ffffb4', 510, 820, 24, 20, k=3, a=flash)
            touchX = 510 + 295 * sin(angle)
            touchY = 816 - 295 * cos(angle)
            slide = 145 * (1 - ease(u, 0.16000000000000014, 2.96))
            with d.group(touchX - slide - 5, touchY):
                d.rect('15282f/8da0a2/263c42', -671, -66, 451, 132)
                d.rect('36434a/effcff/647f8a', -309, -35, 167, 70)
                for i in range(7):
                    d.rect('303e4d', -285 + 17 * i, -33, 5, 66, a=0.7)
                d.shape('fafdf2/9eb9bf/344b4d', (-150, -28), (-25, -7), (0, 0), (-27, 8), (-150, 28))
                d.oval('d4f2f2', 0, 0, 6)
            d.line('f2dc8f', 3, (492, 515), (492, 806), a=0.6)
        for z in range(6):
            d.line('6ea588', 2, (107 + z * 173.2, 1389 - 113), (107 + z * 173.2, 1389 + 53), a=0.28)
        d.line('91ba9c', 2, (107, 1389), (973, 1389), a=0.55)
        adv = max(0.001, min(1, t))
        d.line('ffd561', 7, *[(107 + 866 * i * adv / 128, 1389 - 96 * max(0, 1 - abs(i * adv / 128 - 0.417) * 30) - 96 * max(0, 1 - abs(i * adv / 128 - 0.532) * 30) + 18 * max(0, 1 - abs(i * adv / 128 - 0.417 - 0.039) * 37) + 18 * max(0, 1 - abs(i * adv / 128 - 0.532 - 0.039) * 37)) for i in range(129)])
        d.oval('fff1a9', 107 + 866 * adv, 1389, 7)
        fold = ease(u, 15.24, 15.52)
        deflect = 0
        with d.group(525, 1098, s=0.57):
            for side in [-1, 1]:
                a = side * (1 - 0.735 * fold)
                d.shape('c6ec79/789f27/12472f', (0, -205), (a * 242, -217, a * 239, 151, 0, 198), (0, -205))
                d.shape('e9a651/b03835/5d1728', (0, -177), (a * 212, -179, a * 204, 127, 0, 177), (0, -177))
                for i in range(15):
                    r = pi * (i + 0.5) / 15
                    xx = a * 175 * sin(r)
                    yy = -201 * cos(r) - 11 * sin(r)
                    dx = side * 67 * sin(r) * (1 - 1.4 * fold)
                    dy = -56 * cos(r) + side * fold * 21
                    d.shape('d1ee77/6f9b29', (xx - side * 7, yy - 6), (xx + dx * 0.6, yy + dy * 0.2, xx + dx, yy + dy), (xx + side * 5, yy + 6))
                    d.line('ffbe87', 2, (0, yy * 0.8), (xx * 0.5, yy * 0.88, xx * 0.85, yy), a=0.39)
                    d.oval('ffd598', xx * 0.78, yy * 0.84, 3, 2, a=0.65)
                for i in range(3):
                    x = a * (54 + 25 * (i % 2))
                    y = 80 * i - 81
                    d.oval('602523', x, y, 11, 6)
                    d.line('ffdea0', 4, (x, y), (x + 8 * side + deflect * 31, y - 32), (x + side * 7 + 54 * deflect, y - 64))
                    d.oval('ffe7ab', x + side * 7 + 54 * deflect, y - 64, 4)
            d.line('c9dc72', 9, (0, -203), (0, 204))
            d.line('99bd41', 24, (0, 188), (-10, 221, 8, 239, 14, 247))
    blit(img, text('1', BV_XBOLD, 41, (255, 227, 145)), 468, 1248, ease(u, 7, 7.18))
    blit(img, text('2', BV_XBOLD, 41, (255, 227, 145)), 568, 1248, ease(u, 8.95, 9.13))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
