from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 6.16
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('12899a', 421, 951, 734, 470, k=3, a=0.27)
        for i in range(16):
            d.line('437990', 1, (0, 578 + i * 48), (1080, 578 + i * 48), a=0.2)
        hit = ease(u, z - 0.23, z + 0.63)
        v = ease(t, 0.685, 0.79)
        b = ease(t, 0.78, 0.98)
        if b < 0.2:
            d.shape('91def4/0a263e/5acbde', (91, 958), (109, 757, 335, 656, 512, 817), (698, 973, 823, 840, 993, 735), (879, 904, 753, 917, 554, 961), (492, 981, 459, 1136, 316, 1151), (196, 1164, 85, 1077, 91, 958))
            d.oval('b4ffff', 288, 947, 175, 182, k=3, a=0.25)
            d.line('e2ffff', 12, (137, 917), (141, 851, 232, 773, 308, 780))
            d.line('80faff', 4, (160, 1070), (244, 1177, 395, 1133, 452, 1053))
            d.oval('dcffff', 182, 876, 17, 24)
            d.line('a5e9ff', 5, (424, 830), (592, 912, 750, 975, 961, 766))
            for i in range(14):
                x = 918 - i * 50
                y = 905 - max(0, x - 752) * 0.4 - max(0, x - 846) * 0.42 + 4 * cos(i * 3.5)
                h = ease(v, i / 17, (i + 1) / 17)
                w = 905 - max(0, x - 702) * 0.4 - max(0, x - 796) * 0.42 + 4 * cos((i - 1) * 3.5)
                d.line('fbfcff', 5, (x + 50, w), (x + 50 - h * 50, w + (y - w) * h))
                if i > 8:
                    for j in [-1, 1]:
                        a = ease(v, i / 17, (i + 3) / 17)
                        xx = x - 67 * a
                        yy = y + j * (18 + (i - 9) * 10) * a
                        d.line('e2fbff', 4, (x, y), (xx, yy), a=a)
                        for l in [-1, 1]:
                            d.line('c3effe', 3, (xx, yy), (xx - (25 + 16 * l) * a, yy + j * (35 - 15 * l) * a), a=a)
        with d.group(259, 636 + 62 * (1 - abs(2 * hit - 1)), r=0.16 * (1 - hit), s=0.71):
            d.rect('f4cc85/8e451e/4e2a1b', 93, -28, 523, 52)
            d.rect('a7bed4/f9fcfa/273043', -81, -89, 181, 189, k=1)
            d.rect('3c4856/bdc8d9', -93, 65, 207, 34)
            d.rect('435668', -25, -53, 67, 79)
        for i in range(131):
            a = i * 2.4
            x = 300 + (172 + 347 * b) * sin(a) * (i % 17) / 17 + 214 * b
            y = 930 + (190 + 156 * b) * cos(a) * (i * 37 % 19) / 19 + 31 * b * b
            if i % 4 == 0:
                x = 477 + i * 51 % 505 + 134 * b * sin(a)
                y = 921 - max(0, (x - 745) * 0.51) + b * 188 * cos(a)
            with d.group(x, y, r=a + 5 * b):
                d.shape('f6feff/3c9ebd/153a56', (-22, -7), (16, -14), (29, 7), (-7, 21), a=min(1, b * 12))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
