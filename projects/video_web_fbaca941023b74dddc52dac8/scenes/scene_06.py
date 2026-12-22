from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        bend = ease(u, 7.52, 12.8)
        angle = 0.65 * bend
        flash = 0
        with d.group(520, 977, s=1.1, anchor=(510, 816)):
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
            slide = 145 * (1 - ease(u, 4.72, 7.52))
            with d.group(touchX - slide - 5, touchY):
                d.rect('15282f/8da0a2/263c42', -671, -66, 451, 132)
                d.rect('36434a/effcff/647f8a', -309, -35, 167, 70)
                for i in range(7):
                    d.rect('303e4d', -285 + 17 * i, -33, 5, 66, a=0.7)
                d.shape('fafdf2/9eb9bf/344b4d', (-150, -28), (-25, -7), (0, 0), (-27, 8), (-150, 28))
                d.oval('d4f2f2', 0, 0, 6)
            d.line('f2dc8f', 3, (492, 515), (492, 806), a=0.6)
        d.line('bad1bc', 3, (175, 1156), (900, 1156))
        for i in range(21):
            d.line('a8bea6', 3, (175 + i * 36, 1156), (175 + i * 36, 1169 + 9 * (i % 5 == 0)))
        d.oval('ffd15b', 175 + 723 * bend, 1156, 12)
    blit(img, text('Đầu dò', BV_XBOLD, 37, (213, 250, 243)), 220, 619, ease(u, 4.8, 5.5))
    blit(img, text('Một chuyển động', BV_XBOLD, 43, (255, 220, 144)), 540, 1069, ease(u, 8, 9))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
