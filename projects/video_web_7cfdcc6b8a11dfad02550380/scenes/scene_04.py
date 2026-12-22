from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        level = 477 + 211 * ease(u, 5.03, 10.66) + 234 * ease(u, 15.96, 19.85)
        b1 = ease(u, 10.44, 13.98)
        b2 = ease(u, 17.01, 20.29)
        d.oval('081322', 540, 1102, 433, 76, k=3, a=0.83)
        d.oval('5792B7', 540, 1081, 324, 45)
        d.rect('5792B7/143853/97BCC8', 216, 374, 648, 712, k=1, a=0.74)
        d.oval('C5F9FF', 540, 376, 326, 54)
        d.oval('23405B', 540, 376, 315, 45)
        d.rect('529ABE/1C669C', 230, level, 620, 1082 - level, a=0.92)
        d.oval('79E7F1/45B2CB', 540, level, 310, 36)
        for i in range(7):
            y = 450 + i * 84
            d.line('C2F3F7', 5, (230, y), (295 if i % 2 == 0 else 267, y))
        for side in (-1, 1):
            for i in range(27):
                f = b1 if side < 0 else b2
                a = i * 2.41 + u * (0.43 + 0.16 * cos(i * 9)) + side * 13.83
                g = ease(f, 0, 0.49 + i * 0.019)
                xx = 542 + 248 * sin(a + i * 11.91 + side * 0.9)
                yy = level + 39 + (1007 - level) * (0.5 + 0.48 * cos(a * 0.59 + i * 97.6 + u * 0.11 * side))
                x = xx * (1 - g) + (540 + side * 144 + 42 * (i % 6 - 2.5)) * g
                y = yy * (1 - g) + (1054 - 41 * (i // 6)) * g
                if g < 0.81:
                    d.oval('EDFEFF/A1DAE8' if side < 0 else 'FFE486/CC7934', x, y, 15 + 4 * cos(a) ** 2)
                elif side < 0:
                    with d.group(x, y, s=0.52):
                        d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                        d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                        d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                        d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                        d.line('F0FDFE', 3, (-14, 3), (-14, 37))
                else:
                    d.shape('FFEC9F/E48932', (x - 22, y), (x, y - 27), (x + 22, y), (x, y + 22))
                    d.shape('FFF7CF', (x - 22, y), (x, y - 27), (x - 5, y + 4))
        d.rect('BBEFF9', 316, 412, 21, 630, a=0.23)
        d.rect('D2F6FA', 779, 397, 32, 661, a=0.18)
        d.line('97D3ED', 6, (218, 377), (218, 1079), (222, 1138, 849, 1138, 862, 1078), (862, 377))
        for j in range(9):
            t = (u * 0.63 + j * 0.24) % 1
            d.oval('A3F5FC', 306 + j * 55 + 16 * sin(5 * t), level - 63 - 249 * t, 9, 13, a=0.75 * sin(pi * t) * (ease(u, 5.05, 6.33) - ease(u, 11.3, 12.07) + ease(u, 15.91, 16.83)))
