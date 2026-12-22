from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    night = 1 - ease(u, D * 0.12, D * 0.91)
    panel = 1
    glass = 1
    focus = ease(u, 0, D * 0.32) * (1 - ease(u, D * 0.47, D * 0.91))
    with vector_layer(img) as d:
        with d.group(540, 1580 - 423 * focus, s=1 + 1.67 * focus, anchor=(540, 1580)):
            d.rect('172F54/CE8057/F7C988', 0, 0, 1080, 1920)
            sy = 626 + 356 * night
            d.oval('FFBD75', 805, sy, 472, 510, k=3, a=0.9)
            d.oval('FFF0B9', 805, sy, 84)
            d.oval('FFFDD2', 805, sy, 58)
            d.shape('7B5459/C57D5D', (0, 796), (211, 730), (284, 669), (332, 699), (473, 618), (518, 679), (580, 709), (650, 782), (820, 875), (1080, 748), (1080, 1280), (0, 1280))
            for n in range(15):
                d.shape('603D47', (228 + n * 24, 778 - 45 * sin(n * 0.267)), (300 + n * 24, 823), (447 + n * 22, 950), (220 + n * 24, 911), a=0.16)
            d.shape('784E4F/462F3D', (0, 763), (110, 837), (158, 858), (202, 920), (367, 946), (391, 974), (691, 929), (787, 842), (843, 854), (998, 703), (1080, 723), (1080, 1156), (0, 1156))
            d.shape('D59F77/A2745B', (1080, 785), (940, 860), (790, 983), (859, 948), (1005, 908), a=0.6)
            d.rect('E6BC8D/C67A50/6F3E34', 0, 1010, 1080, 910)
            for j in range(28):
                v = 1019 + j * j * 0.8
                for n in range(9):
                    z = (n * 121 + j * 167) % 1240 - 68
                    d.line('F3D7A8', 2 + 0.07 * j, (z - 30, v), (z + 47, v - j * 0.23), (z + 91, v + 4), a=0.32)
            d.rect('07152E/102C49/0D2A49', 0, 0, 1080, 1920, a=0.86 * night)
            for n in range(38):
                d.oval('FFF1D4', (129 * n + 47 * n * n) % 1080, 124 + (57 * n + 82 * n * n) % 576, 1 + n % 3, a=0.75 * night)
            d.shape('C58F60/794739', (126, 1460), (945, 1460), (1222, 1694), (-103, 1694))
            d.rect('644438/342734', 0, 1693, 1080, 238)
            for n in range(12):
                y = 1469 + n * 19
                d.line('FBC084', 2, (148 - n * 12, y), (1004 + n * 12, y + 2), a=0.19)
            d.rect('142034', 0, 1460, 1080, 460, a=0.49 * night)
            d.oval('291827', 557, 1586, 402, 43, k=3, a=0.68)
            with d.group(540, 910 + 1480 * (1 - panel)):
                for sign in [-1, 1]:
                    x = sign * 281
                    d.rect('6D7278/CCD3D9/444B52', x - 10, 136, 23, 455, k=1)
                    d.rect('313039/808897', x - 34, 585, 68, 15)
                d.rect('D9DDE0/616F78/97B4C1', -311, -322, 622, 565, k=1)
                d.rect('252C3B/1A1B20', -292, -304, 584, 527)
                for j in range(10):
                    for n in range(11):
                        x = -256 + 51 * n
                        y = -271 + j * 51
                        rr = 20 + 4 * night
                        d.oval('4D5663/1C232A/0D1116', x, y, rr, rr * 0.94)
                        d.oval('CED5DC', x - 7, y - 9, rr * 0.49, rr * 0.3, k=3, a=0.53)
                d.shape('81BFDA', (-284, -299), (-90, -299), (-208, 222), (-285, 222), a=0.125)
                d.shape('DFFBFE', (154, -303), (214, -303), (101, 220), (42, 220), a=0.1)
                d.line('E0F4F8', 4, (-289, 210), (-289, -301), (290, -301), a=0.8)
                d.shape('9FA7AF/62626F', (-304, 220), (304, 220), (8, 279), (-8, 279))
                d.rect('373D45/BDC9D1/435562', -18, 264, 36, 63, k=1)
                d.oval('171D23', 0, 327, 18, 5)
                d.oval('FFE490', 239, -304, 197, 71, a=0.6 * (1 - night), k=3)
            with d.group(540, 1580, s=glass):
                d.oval('1D252F', 7, 17, 146, 22, k=3, a=0.65)
                d.oval('C3E8F6', 0, 0, 88, 17, a=0.45)
                d.shape('D6E7F9/638DA1/9DB3D1', (-114, -223), (-88, 0), (88, 0), (114, -223), a=0.24, k=1)
                d.line('D5FAFE', 6, (-114, -223), (-88, 0), (-74, 9, 74, 9, 88, 0), (114, -223), a=0.85)
                d.line('FFFFFF', 9, (-91, -200), (-72, -32), a=0.71)
                d.line('9CAAB6', 9, (97, -202), (78, -33), a=0.77)
                d.oval('D7EDF0', 0, -222, 115, 17, a=0.63)
                d.oval('63515A', 0, -222, 109, 12, a=0.82)
                d.line('FFFFED', 4, (-98, -229), (-37, -244, 42, -238, 76, -234))
        if u > D * 0.66:
            f = ease(u, D * 0.66, D * 0.98)
            d.shape('FFC46C', (972, 479), (1042, 557), (82, 1330), (-171, 1222), a=0.13 * f)
            d.oval('FFD579', 901 - 207 * f, 707 + 148 * f, 189, 110, k=3, a=0.64 * f)
            d.line('FFFFC1', 4, (880 - 211 * f, 691 + 141 * f), (947 - 211 * f, 719 + 141 * f), a=0.9 * f)
        d.oval('0E1E2F', 536, 1344, 580, 194, k=3, a=0.66 * ease(u, D * 0.42, D * 0.53))
