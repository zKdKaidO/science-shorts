from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('070b1a/0c283a/080817', 0, 0, 1080, 1920)
        z = 10.72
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
        d.oval('fff19c', 954, 789, 155, k=3, a=e)
        d.line('f7c16a', 7, (140, 1210), (941, 1210), a=e)
        d.rect('ffcf81', 940, 1178, 7, 63, a=e)
        d.rect('ffcf81', 137, 1178, 7, 63, a=e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
