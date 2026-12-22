from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        d.line('73b780', 2, (540, 564), (540, 1216), a=0.35)
        for side in [0, 1]:
            x0 = 281 + 518 * side
            fold = ease(u, 7, 7.29) if side == 1 else 0
            deflect = ease(u, 4.8, 6.6) - fold if side == 1 else ease(u, 1, 1.3) - ease(u, 1.3800000000000001, 1.6400000000000001) + ease(u, 3.3000000000000003, 3.6) - ease(u, 3.68, 3.94)
            with d.group(x0, 801, r=0.06 * sin(0.37 * u + side), s=0.94):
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
            d.line('97b6bc/eafcf3', 11, (x0 - 110 + 54 * deflect, 535), (x0 + 80 + 54 * deflect - 47 * fold, 741), a=1 - fold)
            d.oval('fdf5b9', x0 + 80 + 54 * deflect - 47 * fold, 741, 11, a=1 - fold)
        for z in range(6):
            d.line('6ea588', 2, (102 + z * 69, 1164 - 113), (102 + z * 69, 1164 + 53), a=0.28)
        d.line('91ba9c', 2, (102, 1164), (447, 1164), a=0.55)
        adv = max(0.001, min(1, u / 5))
        d.line('ffd561', 7, *[(102 + 345 * i * adv / 128, 1164 - 96 * max(0, 1 - abs(i * adv / 128 - 0.26) * 30) - 96 * max(0, 1 - abs(i * adv / 128 - 0.72) * 30) + 18 * max(0, 1 - abs(i * adv / 128 - 0.26 - 0.039) * 37) + 18 * max(0, 1 - abs(i * adv / 128 - 0.72 - 0.039) * 37)) for i in range(129)])
        d.oval('fff1a9', 102 + 345 * adv, 1164, 7)
        for z in range(6):
            d.line('6ea588', 2, (626 + z * 69, 1164 - 113), (626 + z * 69, 1164 + 53), a=0.28)
        d.line('91ba9c', 2, (626, 1164), (971, 1164), a=0.55)
        adv = max(0.001, min(1, (u - 4.6) / 3.2))
        d.line('ffd561', 7, *[(626 + 345 * i * adv / 128, 1164 - 96 * max(0, 1 - abs(i * adv / 128 - 0.36) * 30) - 96 * max(0, 1 - abs(i * adv / 128 - 0.69) * 30) + 18 * max(0, 1 - abs(i * adv / 128 - 0.36 - 0.039) * 37) + 18 * max(0, 1 - abs(i * adv / 128 - 0.69 - 0.039) * 37)) for i in range(129)])
        d.oval('fff1a9', 626 + 345 * adv, 1164, 7)
    blit(img, text('Cách xa', BV_XBOLD, 32, (255, 244, 221)), 270, 1061, 1)
    blit(img, text('Sát nhau', BV_XBOLD, 32, (255, 244, 221)), 793, 1061, 1)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
