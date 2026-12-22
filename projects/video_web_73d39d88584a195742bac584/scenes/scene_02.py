from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0d1626/2d3544/0e1b23', 0, 0, 1080, 1920)
        z = 13.56
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('f1ab50', 540, 917, 660, 624, k=3, a=0.23)
        with d.group(0, 42, sy=0.9, s=1):
            for i in range(7):
                for j in range(5):
                    x = 57 + 161 * i
                    y = 711 + 119 * j + 58 * (i % 2)
                    d.shape('a86128/6e3a26', (x - 69, y), (x - 34, y - 55), (x + 34, y - 55), (x + 69, y), (x + 34, y + 55), (x - 34, y + 55), a=0.53)
                    d.line('edb448', 4, (x - 69, y), (x - 34, y - 55), (x + 34, y - 55), (x + 69, y), a=0.58)
            a = (u - z + 40) % 5
            v = min(1, a / 2.8)
            w = max(0, (a - 2.8) / 2.2)
            side = 1 - 2 * (int((u - z + 40) / 5) % 2)
            x = 540 + side * 244 * sin(pi * w)
            y = 1170 - v * 390 + 390 * (1 - cos(pi * w)) / 2
            for h in [-1, 1]:
                d.line('f8eed2', 9, (540, 780), (540 + h * 322, 711, 540 + h * 322, 1224, 540, 1170), a=0.54 - 0.4 * f)
            d.line('ffcc53', 12, (540, 1170), (540, 780))
            with d.group(x + 15 * sin(26 * u) * (1 - w), y, r=-pi / 2 + side * 2 * pi * w, s=0.8):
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
            for j in range(4):
                with d.group(174 + 715 * (j % 2), 740 + 412 * (j // 2), r=j * 1.5, s=0.64):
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
    blit(img, text('Minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
