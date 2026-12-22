from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0d1626/2d3544/0e1b23', 0, 0, 1080, 1920)
        z = 7.34
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('f1ab50', 540, 917, 660, 624, k=3, a=0.23)
        for x in [282, 794]:
            d.oval('3b3026/88653b' if x == 282 else '1c423c/204137', x, 943, 232)
            d.line('fff2b3', 3, (x, 943), (x, 704))
            with d.group(x, 943, r=pi * e / 2):
                d.line('ffce50', 14, (0, 0), (0, -165))
                d.shape('ffce50', (-28, -143), (0, -198), (28, -143))
            d.oval('fff3d2', x, 943, 14)
        d.oval('ffeeac', 794, 661, 94, k=3)
        d.oval('ffda63', 794, 661, 45)
        with d.group(282 + 102 * sin(e * pi / 2), 943 - 102 * cos(e * pi / 2), r=pi * (e - 1) / 2, s=0.54):
            d.oval('140d1c', 0, 18, 126, 65, k=3, a=0.55)
            for h in [-1, 1]:
                for j in range(3):
                    xx = -31 + 32 * j
                    d.line('2b1922', 5, (xx, 0), (xx - 12, h * 36), (xx - 34, h * 54))
            with d.group(0, 0, r=0.23 * sin(29 * u)):
                d.oval('fce597/f49c22/7e3518', -43, 0, 68, 41)
                for i in range(3):
                    d.oval('3a1e23/181526', -27 - 27 * i, 0, 10, 41 - i * i * 2)
            d.oval('efab35/8a4621/251326', 17, 0, 42, 42)
            for h in [-1, 1]:
                d.line('211323', 4, (68, 0), (98, h * 35), (109, h * 32))
                with d.group(18, 0, r=h * (0.51 + 0.15 * sin(38 * u))):
                    d.oval('b5f2ff/faffef', -58, 0, 69, 25, a=0.78)
                    d.line('fffde1', 2, (-114, 0), (0, 0), a=0.84)
                    d.line('f5edcf', 2, (-78, 0), (-102, h * 17))
            d.oval('3e322e/160f16', 65, 0, 32, 34)
            for h in [-1, 1]:
                d.oval('6b9aaa/060c13', 73, h * 19, 14, 11)
                d.oval('ffffff', 76, h * 17, 4)
    blit(img, text('Trong tổ', BV_XBOLD, 48, (255, 244, 221)), 283, 1240, 1)
    blit(img, text('Ngoài trời', BV_XBOLD, 48, (255, 244, 221)), 794, 1240, 1)
    blit(img, text('Minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
