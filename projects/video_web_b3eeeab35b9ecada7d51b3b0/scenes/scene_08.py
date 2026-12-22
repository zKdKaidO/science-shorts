from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    tap = ease(u, 2.95, 3.86)
    contact = ease(u, 4.8, 5.72)
    transition = ease(u, 9.91, 11.69)
    turn = ease(u, 14.31, 15.18)
    fall = min(1, max(0, (u - 15.26) / 1.21))
    squish = ease(u, 16.47, 16.69) * (1 - ease(u, 17.32, 18.07))
    outline = ((-108, 0), (-108, -46, -60, -80, -4, -80), (58, -80, 100, -36, 100, 0), (100, 36, 58, 80, -4, 80), (-60, 80, -108, 46, -108, 0))
    ybase = 1110
    with vector_layer(img) as d:
        d.rect('583f2c/332319/171218', 0, 0, 1080, 1920, k=0)
        d.oval('dda659', 110, 545, 660, 650, k=3, a=0.38)
        d.rect('fad287/bd8043', -160, 40, 475, 210, k=0, a=0.46)
        d.line('462917', 11, (132, 40), (132, 250))
        d.line('462917', 11, (-15, 135), (315, 135))
        d.shape('ffd497', (-10, 250), (306, 250), (1144, 1600), (407, 1575), a=0.075)
        for i in range(22):
            d.oval('ffdf98', 60 + i * 137 % 980 + 12 * sin(u + i), 710 + i * 71 % 604 - 6 * u, 1 + i % 4, a=0.28)
        if transition < 1:
            with d.group(0, transition * 1200):
                d.shape('477180/173747/10223b', (438, 1084), (1043, 1084), (1030, 1290, 968, 1382, 871, 1462), (620, 1462), (502, 1400, 467, 1333, 438, 1084), k=1)
                d.oval('52788c', 742, 1089, 306, 87)
                d.oval('e0e8d9', 742, 1086, 305, 83)
                d.oval('254453/557782', 742, 1085, 285, 66, k=0)
                d.line('afc8c2', 9, (460, 1193), (690, 1307, 986, 1221))
                d.line('86a59d', 5, (466, 1224), (690, 1331, 980, 1254))
                d.oval('fdf9df', 541, 1138, 11, 5)
                with d.group(443, 742 + 182 * tap, r=0, s=2.0):
                    d.shape('f7e6c8/dcb98e/9a6e45', *outline, k=0)
                    d.oval('fff7dd', -38, -38, 48, 21, k=3, a=0.94)
                    for i in range(44):
                        d.oval('915732', sin(i * 36) * 73, cos(i * 57) * 48, 0.7 + i % 3 * 0.53, a=0.38)
                if tap > 0.95:
                    d.oval('f7b854', 439, 1083, 52 + 9 * sin(u * 4), 31, k=3, a=0.87)
                    d.oval('fff0bf', 439, 1083, 10, 5)
                if contact > 0:
                    d.line('ffe186', 5, (429, 1080), (327, 1164), (176, 1164), a=contact)
                    for i in range(3):
                        x = 416 + i * 24
                        d.line('ffa848', 4, (x, 1141), (x, 1105), a=contact)
                        d.shape('ffca60', (x - 7, 1108), (x + 7, 1108), (x, 1090), a=contact)
                    d.line('6c3c27', 5, (440, 1083), (420, 1056), (436, 1032), (405, 1002), a=contact)
        if transition > 0:
            with d.group(1110 * (1 - transition), 0):
                d.rect('a77953/452c21/251916', 0, ybase, 1080, 835, k=0)
                d.line('f6c989', 7, (0, ybase), (1080, ybase))
                for i in range(8):
                    d.line('402417', 3, (i * 180 - 100, ybase + 6), (i * 290 - 490, 1910), a=0.34)
                d.oval('321c11', 540, ybase + 8, 113 + 155 * fall, 25 + 13 * fall, a=0.33 + 0.52 * fall, k=3)
                angle = (1 - turn) * pi * 0.5
                y = 802 + (ybase - 160 - 802) * fall * fall + 20 * squish
                with d.group(540, y, r=angle, s=2):
                    egg2 = [(pt[0] * (1 + 0.06 * squish), pt[1] * (1 - 0.125 * squish)) if len(pt) == 2 else (pt[0] * (1 + 0.06 * squish), pt[1] * (1 - 0.125 * squish), pt[2] * (1 + 0.06 * squish), pt[3] * (1 - 0.125 * squish), pt[4] * (1 + 0.06 * squish), pt[5] * (1 - 0.125 * squish)) for pt in outline]
                    d.shape('f7e6c8/dcb98e/9a6e45', *egg2, k=0)
                    for i in range(44):
                        d.oval('915732', sin(i * 36) * 73, cos(i * 57) * 48, 0.7 + i % 3 * 0.53, a=0.38)
                d.oval('fff5dc', 478, y - 66, 68, 35, k=3, a=0.84)
                if squish > 0:
                    d.oval('ffe888', 540, ybase, 150, 12, k=3, a=squish)
    if 5.9 < u < 10.03:
        blit(img, text('Mép hẹp', BV_XBOLD, 46, (255, 225, 134)), 248, 1220)
