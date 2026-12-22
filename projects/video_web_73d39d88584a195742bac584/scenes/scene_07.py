from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0d1626/2d3544/0e1b23', 0, 0, 1080, 1920)
        z = 2.88
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('f1ab50', 540, 917, 660, 624, k=3, a=0.23)
        with d.group(0, 42, sy=0.9, s=1):
            d.rect('b99763/ffeeb9', 0, 605, 1080, 692)
            d.shape('edc787/ae875d', (0, 1297), (474, 997), (608, 997), (1080, 1297))
            v = e
            for h in [-1, 1]:
                with d.group(540, 943, s=h, sy=1):
                    d.shape('fff6d7', (56, -55), (540, -338), (540, 354), (56, 55))
                    for i in range(14):
                        a = (i + u * 1.86 % 1) / 14
                        x = 56 + 484 * a * a
                        y = 55 + 283 * a * a
                        w = 4 + 34 * a
                        d.shape('151e26', (x, -y), (x + w, -y - w * 0.58), (x + w, y + w * 0.58), (x, y), a=1 - v)
                    for i in range(6):
                        a = i * 2 - 5
                        d.shape('151e26', (55, a * 9), (540, a * 56), (540, (a + 1) * 56), (55, (a + 1) * 9), a=v)
            d.rect('182625', 481, 883, 119, 120)
            d.oval('fffde3', 540, 983, 52, 14)
            d.oval('fab333', 540, 973, 40, 10)
            with d.group(540 + 14 * cos(u), 1143 + 26 * sin(2 * u), r=-pi / 2, s=0.74):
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
    blit(img, text('6 m', BV_XBOLD, 49, (44, 37, 28)), 540, 690, 1)
    blit(img, text('Minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
