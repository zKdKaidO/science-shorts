from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 6.98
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
        w = e
        d.shape('ffda83/ff8a43/ae372f', (148, 968), (151, 820, 309, 719, 470, 868), (568, 935, 779, 909, 898, 823), (784, 932, 570, 922, 478, 969), (362, 1161, 164, 1117, 148, 968), a=w)
        for h in [-1, 1]:
            with d.group(300, 938, s=h, sy=1):
                d.line('fff9c9', 9, (13, 0), (93, 0), a=w)
                d.shape('fff9c9', (118, 0), (81, -22), (81, 22), a=w)
        hit = 0.21
        if e < 0.999:
            with d.group(260 * e, 620 * e, s=1 - e):
                with d.group(259, 589 + 78 * (1 - abs(2 * hit - 1)), r=0.17 * (1 - hit)):
                    d.rect('f4cc85/8e451e/4e2a1b', 93, -28, 523, 52)
                    d.rect('a7bed4/f9fcfa/273043', -81, -89, 181, 189, k=1)
                    d.rect('3c4856/bdc8d9', -93, 65, 207, 34)
                    d.rect('435668', -25, -53, 67, 79)
    blit(img, text('Nén', BV_XBOLD, 41, (171, 250, 255)), 301, 1179, e)
    blit(img, text('Kéo', BV_XBOLD, 40, (255, 241, 205)), 297, 873, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
