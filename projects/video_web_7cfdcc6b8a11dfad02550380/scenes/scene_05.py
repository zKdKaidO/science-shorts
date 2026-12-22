from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 12.83:
            pull = ease(u, 3.2, 5.69)
            with d.group(540, 1073 - 204 * pull, s=6.69 - 4.62 * pull, r=0.17 * sin(u * 0.63)):
                d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                d.line('F0FDFE', 3, (-14, 3), (-14, 37))
            with d.group(540 if pull > 0.04 else -500, 1021, s=0.64 * pull + 0.019):
                for j in range(3):
                    with d.group(476 * j - 812, 0, s=0.63):
                        level = 535 + 212 * j
                        b1 = 1 if j > 0 else 0
                        b2 = 1 if j > 1 else 0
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
            for j in range(3):
                t = ease(u, 6.04 + j * 1.25, 6.78 + j * 1.25)
                d.oval('FFF4A5', 236 + j * 303, 1352, 158, k=3, a=0.57 * t)
        else:
            with d.group(531, 1108, r=0.1 * u, s=1.53):
                d.shape('919399/3D4045/12141E', *[(295 * (1 + 0.04 * sin(29 * i)) * cos(i * tau / 44), 286 * (1 + 0.053 * sin(11 * i)) * sin(i * tau / 44) * (1 - 0.25 * abs(cos(i * tau / 44)))) for i in range(44)])
                for i in range(147):
                    a = i * 2.3999
                    r = 278 * sqrt((i + 0.7) / 147)
                    x = r * cos(a)
                    y = r * sin(a) * (1 - 0.236 * abs(cos(a)))
                    w = 6 + 22 * sin(i * 27) ** 2
                    d.oval('11101B', x + w * 0.47, y + w * 0.43, w * 1.35, w * 0.73, a=0.61)
                    d.shape('AEADB0/555962/262937' if y < 49 else '66656C/383842/1B1D27', (x - w, y), (x - 0.34 * w, y - w * 0.84), (x + w * 0.58, y - w * 0.71), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
                    d.shape('2B2F38', (x + 0.42 * w, y - 0.68 * w), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
                d.oval('0B0618', -119, 166, 417, 376, k=3, a=0.66)
            x = 761 - 296 * ease(u, 13.15, 16.25)
            with d.group(x, 979):
                d.line('9A6738', 78, (136, 146), (414, 443))
                d.line('FFDB9D', 36, (136, 146), (414, 443))
                d.oval('DF9C58/FFDE9E/BD8446', 0, 0, 226)
                d.oval('39576B/273742', 0, 0, 199)
                for j in range(7):
                    with d.group(102 * cos(j * 2.4), 121 * sin(j * 2.4), r=j, s=0.84):
                        d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                        d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                        d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                        d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                        d.line('F0FDFE', 3, (-14, 3), (-14, 37))
                d.line('ECFCFF', 12, (-150, -60), (-131, -137, -67, -150))
