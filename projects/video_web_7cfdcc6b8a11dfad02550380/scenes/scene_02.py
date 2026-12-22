from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        d.rect('8EAEB7/DAE5E5/577D86', 48, 394, 978, 723)
        d.rect('5C8391/C3D2D4/748C96', 79, 427, 915, 658)
        for i in range(14):
            x = 129 + i * 69
            y = 939 + 64 * sin(i * 42)
            d.oval('48586A', x + 20, y + 18, 56, 27)
            with d.group(x, y, r=2 * i):
                d.shape('939099/383B45/141522', (-47, 7), (-21, -33), (25, -25), (46, 10), (4, 32), (-32, 22))
                d.shape('6C6976', (-42, 3), (-19, -34), (23, -25), (-22, 1))
        lift = ease(u, 2.79, 4.91)
        turn = ease(u, 3.97, 6.25)
        d.oval('172333', 528, 865, 195 + 126 * lift, 81, k=3, a=0.83 - 0.57 * lift)
        with d.group(516 + 45 * lift, 821 - 202 * lift, r=-0.19 + turn * 1.42, s=0.46 + 0.17 * lift):
            d.shape('919399/3D4045/12141E', *[(295 * (1 + 0.04 * sin(29 * i)) * cos(i * tau / 44), 286 * (1 + 0.053 * sin(11 * i)) * sin(i * tau / 44) * (1 - 0.25 * abs(cos(i * tau / 44)))) for i in range(44)])
            for i in range(147):
                a = i * 2.3999
                r = 278 * sqrt((i + 0.7) / 147)
                x = r * cos(a)
                y = r * sin(a) * (1 - 0.236 * abs(cos(a)))
                w = 6 + 22 * sin(i * 27) ** 2
                d.oval('11101B', x + w * 0.47, y + w * 0.43, w * 1.35, w * 0.73, a=0.61)
                d.shape('AEADB0/555962/262937' if y < 49 else '66656C/383842/1B1D27', (x - w, y), (x - 0.34 * w, y - w * 0.84), (x + w * 0.58, y - w * 0.71), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
                d.shape('2B2F38', (x + 0.42 * w, y - 0.68 * w), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
            d.oval('0B0618', -119, 166, 417, 376, k=3, a=0.66)
        for side in (-1, 1):
            x = 516 + 45 * lift + side * (154 + 41 * lift + 114 * (1 - ease(u, 1.53, 2.94)))
            y = 821 - 202 * lift
            d.line('3B576D', 32, (648 + 24 * side, -5), (x + 58, 384), (x, y))
            d.line('F2FCFF', 14, (644 + 24 * side, -5), (x + 50, 380), (x - 4, y))
            d.oval('BDD4DF', x, y, 17, 13)
