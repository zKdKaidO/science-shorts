from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('071b21/12372e/06151d', 0, 0, 1080, 1920)
        d.oval('83b972', 140, 760, 800, 650, k=3, a=0.18)
        for i in range(14):
            d.oval('b5d881', (i * 479 + 15 * sin(u * 0.4 + i)) % 1120, (173 * i + 1900 - 8 * u) % 1960, 10 + i % 5 * 12, k=3, a=0.14)
        angle = 0.42 * (ease(u, 4, 5.2) - ease(u, 5.2, 7.1))
        flash = ease(u, 7.12, 7.36) - ease(u, 8, 9)
        with d.group(530, 695, s=0.7, anchor=(510, 816)):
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
        for side in [-1, 1]:
            for i in range(22):
                e = abs(i - 21 * ease(u, 7.13, 9.06))
                x = 530 + side * i * 23
                d.oval('ffda68', x, 705 + 27 * sin(i * 0.4), 36, 34, a=flash * max(0, 1 - e / 7), k=3)
        for z in range(6):
            d.line('6ea588', 2, (115 + z * 169, 1320 - 113), (115 + z * 169, 1320 + 53), a=0.28)
        d.line('91ba9c', 2, (115, 1320), (960, 1320), a=0.55)
        adv = max(0.001, min(1, t))
        d.line('ffd561', 7, *[(115 + 845 * i * adv / 128, 1320 - 96 * max(0, 1 - abs(i * adv / 128 - 0.41) * 30) - 96 * max(0, 1 - abs(i * adv / 128 - 0.656) * 30) + 18 * max(0, 1 - abs(i * adv / 128 - 0.41 - 0.039) * 37) + 18 * max(0, 1 - abs(i * adv / 128 - 0.656 - 0.039) * 37)) for i in range(129)])
        d.oval('fff1a9', 115 + 845 * adv, 1320, 7)
    blit(img, text('Xung điện', BV_XBOLD, 39, (255, 222, 131)), 230, 1150, 1)
    blit(img, text('≈ 30 s', BV_XBOLD, 46, (255, 224, 138)), 811, 1154, ease(u, 10.6, 11.5))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
