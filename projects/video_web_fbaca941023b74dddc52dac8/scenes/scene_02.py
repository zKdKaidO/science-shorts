from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        drift = ease(u, 2.8, 4.0)
        walk = ease(u, 5.8, 8.3)
        angle = 0.29 * (ease(u, 3.04, 3.56) - ease(u, 3.59, 4.3)) - 0.24 * (ease(u, 7.3, 7.8) - ease(u, 8.2, 9.2))
        flash = abs(angle) * 3
        with d.group(490, 1212, s=1 + 0.08 * t, anchor=(510, 816)):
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
            with d.group(180 + 359 * drift - 174 * ease(u, 3.45, 4.18), 142 + 643 * drift, r=2.85 * drift - 0.6):
                d.shape('eed27b/c68846/85562b', (-82, -3), (-25, -90, 55, -22, 94, 0), (42, 37, -10, 49, -82, -3))
                d.line('ffdd98', 4, (-76, 0), (80, -2))
                for i in range(5):
                    d.line('8c6438', 2, (-38 + 20 * i, 0), (-22 + 20 * i, -20))
            with d.group(1160 - 512 * walk, 760 + 3 * sin(25 * u)):
                for i in range(3):
                    for side in [-1, 1]:
                        xx = -33 + i * 31
                        d.line('241927', 7, (xx, 0), (xx + side * 18, side * 30), (xx + side * 44 + 10 * sin(u * 14 + i), 50))
                for (xx, yy, rad) in [(64, -8, 48), (0, 0, 25), (-48, -9, 26)]:
                    d.oval('1b1b21', xx, yy, rad, rad * 0.74)
                    d.oval('94594c/1a0e17', xx - 6, yy - 9, rad * 0.7, rad * 0.45, k=2)
                d.oval('fffac7', -58, -14, 4)
                for sy in [-1, 1]:
                    d.line('160e16', 4, (-67, -20), (-97, -47 + sy * 15), (-135, -30 + sy * 19))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
