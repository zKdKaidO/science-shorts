from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('0d1626/2d3544/0e1b23', 0, 0, 1080, 1920)
        z = 6.28
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('f1ab50', 540, 917, 660, 624, k=3, a=0.23)
        d.line('fff4cb', 4, (137, 1196), (943, 1196))
        for j in range(13):
            d.rect('fff4cb', 135 + j * 67, 1194, 4, 21 + 13 * (j % 2 == 0))
        for j in range(2):
            y = 762 + 296 * j
            for h in [-1, 1]:
                y1 = y + 103 * h
                d.rect('fce8be', 136, y1 - 27, 808, 54)
                v = j
                for i in range(14):
                    d.rect('101624', 135 + i * 58, y1 - 27, 28, 54, a=1 - v)
                d.rect('101624', 136, y1 - 9, 808, 18, a=v)
            d.oval('fff1d7/9f806e', 949, y, 75, 29)
            d.oval('ffc940/b34d19', 949, y - 10, 55, 14)
            d.line('fbbb46', 10, (129, y), (129 + (740 - j * 556) * e, y))
            with d.group(185 + 640 * ease(t, 0.08, 0.83), y + 10 * sin(5 * u), r=0, s=0.63):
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
    blit(img, text('6 m', BV_XBOLD, 45, (255, 244, 221)), 540, 1270, 1)
    blit(img, text('Đoạn lắc dài', BV_XBOLD, 44, (255, 230, 158)), 535, 585, e)
    blit(img, text('Ngắn', BV_XBOLD, 40, (255, 230, 158)), 450, 1057, e)
    blit(img, text('Minh họa', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
