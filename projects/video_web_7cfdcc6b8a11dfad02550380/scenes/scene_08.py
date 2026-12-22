from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        if u < 10.53:
            d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
            for j in range(97):
                d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
            d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
            with d.group(540, 1100, s=1.08 + 0.27 * ease(u, 1.24, 5.11) + 0.76 * ease(u, 7.52, 10.49), r=0.09 * u):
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
            for i in range(4):
                x = 399 + 83 * i
                y = 1174 + 33 * sin(i * 3.7)
                with d.group(x, y, r=4 * i, s=0.001 + ease(u, 7.81 + 0.3 * i, 9.52 + 0.3 * i)):
                    d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                    d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                    d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                    d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                    d.line('F0FDFE', 3, (-14, 3), (-14, 37))
        elif u < 15.16:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            level = 654 + 333 * ease(u, 11.23, 14.89)
            b1 = ease(u, 10.7, 12.61)
            b2 = ease(u, 13.06, 14.76)
            with d.group(0, 307):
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
        else:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            tilt = 0.21 * sin(u * 2.07)
            dry = lit = 1
            left = right = 0
            sweep = 155 * sin(u * 2)
            for side in (-1, 1):
                with d.group(540 + side * 254, 1066 + 51 * side * tilt, r=tilt * side * 0.24, s=0.97):
                    d.oval('030911', 15, 60, 267, 175, k=3, a=0.91)
                    d.oval('E8FAFF/6A97A4/295069', 0, 13, 238, 149)
                    d.oval('F7FEFF/BDD2D8/78A8B6', 0, -4, 238, 146)
                    d.oval('83A3B1/DDECEE/F4FAFF', 0, -4, 217, 127)
                    d.oval('E6F3F5/FFFFFF', 0, 2, 193, 111)
                    amount = left if side == -1 else right
                    d.oval('ACE6FC/53ACDC/7BC4DE', 0, 0, 1 + amount * 181, 1 + amount * 96, a=0.83 * min(1, amount * 6))
                    d.oval('EFFFFF', -42 * amount, -42 * amount, 75 * amount + 1, 7 * amount + 1, a=0.79 * min(1, amount * 7))
                    if side > 0 and dry > 0.025:
                        for i in range(26):
                            a = i * 2.399
                            x = 150 * sqrt((i + 1) / 26) * cos(a)
                            y = 83 * sqrt((i + 1) / 26) * sin(a)
                            with d.group(x, y, r=a, s=(0.26 + 0.18 * cos(i) ** 2) * dry):
                                d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                                d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                                d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                                d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                                d.line('F0FDFE', 3, (-14, 3), (-14, 37))
                            w = lit * max(0, 1 - abs(x - sweep) / 43)
                            d.oval('FFC25D', x, y, 51, k=3, a=w)
                            d.line('FFFEEC', 5, (x - 21, y), (x + 21, y), a=w)
                            d.line('FFFFFF', 5, (x, y - 38), (x, y + 38), a=w)
            with d.group(548, 1480, r=-0.07 * u, s=0.56):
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
