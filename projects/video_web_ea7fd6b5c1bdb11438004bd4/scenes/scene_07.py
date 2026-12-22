from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 5.86
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('12899a', 421, 951, 734, 470, k=3, a=0.27)
        for i in range(16):
            d.line('437990', 1, (0, 578 + i * 48), (1080, 578 + i * 48), a=0.2)
        d.shape('91def4/0a263e/5acbde', (91, 958), (109, 757, 335, 656, 512, 817), (698, 973, 823, 840, 993, 735), (879, 904, 753, 917, 554, 961), (492, 981, 459, 1136, 316, 1151), (196, 1164, 85, 1077, 91, 958))
        d.oval('b4ffff', 288, 947, 175, 182, k=3, a=0.25)
        d.line('e2ffff', 12, (137, 917), (141, 851, 232, 773, 308, 780))
        d.line('80faff', 4, (160, 1070), (244, 1177, 395, 1133, 452, 1053))
        d.oval('dcffff', 182, 876, 17, 24)
        d.line('a5e9ff', 5, (424, 830), (592, 912, 750, 975, 961, 766))
        w = 1
        d.shape('ffda83/ff8a43/ae372f', (148, 968), (151, 820, 309, 719, 470, 868), (568, 935, 779, 909, 898, 823), (784, 932, 570, 922, 478, 969), (362, 1161, 164, 1117, 148, 968), a=w)
        for h in [-1, 1]:
            with d.group(300, 938, s=h, sy=1):
                d.line('fff9c9', 9, (13, 0), (93, 0), a=w)
                d.shape('fff9c9', (118, 0), (81, -22), (81, 22), a=w)
        v = ease(u, z - 0.84, z + 2.13)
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
        g = ease(t, 0.43, 0.54)
        if g > 0.01:
            with d.group(540, 931, s=g):
                d.rect('122337', -507, -320, 1014, 642)
                d.rect('acfbff/265a7c/157f9e', -441, -254, 882, 507)
                d.rect('ff794a/953237', -438, -189, 876, 374)
                for j in range(2):
                    y = 188 - j * 380
                    d.line('c9fbff', 5, (-438, y), (438, y))
                for i in range(24):
                    a = tau * i / 24
                    h = ease(t, 0.78 + 0.03 * sin(7 * i), 0.95)
                    x = 350 * cos(a) * h
                    y = 245 * sin(a) * h
                    d.line('f6fdff', 4, (0, 0), (x * 0.54 + 19, y * 0.57), (x, y), a=h)
                    d.line('f6fdff', 2, (x * 0.6, y * 0.6), (x * 0.75 + 53 * h, y * 0.77), a=h)
    blit(img, text('Mặt nén', BV_XBOLD, 39, (10, 32, 55)), 540, 710, ease(t, 0.54, 0.58))
    blit(img, text('Lõi kéo', BV_XBOLD, 48, (255, 248, 187)), 540, 986, ease(t, 0.54, 0.58) * (1 - ease(t, 0.75, 0.79)))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
