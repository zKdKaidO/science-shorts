from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 11.66:
            with d.group(540, 825, s=1.95):
                d.oval('030911', 15, 60, 267, 175, k=3, a=0.91)
                d.oval('E8FAFF/6A97A4/295069', 0, 13, 238, 149)
                d.oval('F7FEFF/BDD2D8/78A8B6', 0, -4, 238, 146)
                d.oval('83A3B1/DDECEE/F4FAFF', 0, -4, 217, 127)
                d.oval('E6F3F5/FFFFFF', 0, 2, 193, 111)
            dissolve = ease(u, 6.33, 9.66)
            spread = ease(u, 4.73, 6.72)
            for i in range(14):
                a = i * 2.4
                x = 540 + 278 * sqrt((i + 1) / 14) * cos(a)
                y = 839 + 134 * sqrt((i + 1) / 14) * sin(a)
                with d.group(x, y, r=a, s=0.001 + (1 - dissolve) * 1.24):
                    d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                    d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                    d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                    d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                    d.line('F0FDFE', 3, (-14, 3), (-14, 37))
            if u < 4.79:
                with d.group(532, 332 + 491 * ease(u, 3.96, 4.8), s=1.75):
                    d.oval('9CEFFF/337F90/96E4DB', 0, 0, 52, 55, a=0.87)
                    d.oval('143E4C/83C9BF', -3, -3, 46, 47, a=0.78)
                    d.line('ECFFFF', 7, (-38, -7), (-35, -32, -20, -38, -10, -37))
                    d.oval('F4FFFE', -7, -36, 5, 4)
                    d.line('CAFFF5', 3, (4, 41), (23, 39, 34, 25, 35, 15))
            d.oval('7FCADB/418FBC', 540, 820, 87 + 296 * spread, 80 + 137 * spread, a=0.49 * ease(u, 4.64, 4.93))
            d.oval('DDFAFF', 495, 712, 157, 23, a=0.42 * spread)
            for j in range(72):
                a = j * 2.399 + u * 0.15
                d.oval('E9FFFF', 538 + 336 * sqrt(j / 72) * cos(a), 821 + 187 * sqrt(j / 72) * sin(a), 6, a=0.8 * dissolve)
        else:
            rain = 1 - ease(u, 15.67, 16.64)
            d.rect('6A503D/0C1C2D', 0, 952, 1080, 968, a=rain)
            d.oval('A4CDD3/71818E', 540, 954, 418, 129, a=1 - rain)
            with d.group(520, 799, s=0.91):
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
            for j in range(46):
                x = (432 * j + 60 * sin(j)) % 1122
                y = (u * 1410 + 257 * j) % 1146
                d.line('DAFBFF', 5, (x, y), (x - 18, y + 79), a=0.59 * rain)
            with d.group(540, -899 + 1212 * ease(u, 16.16, 18.21)):
                d.rect('A8EDFA/5591AA/B8EAEC', -427, 0, 854, 646, k=1, a=0.22)
                d.oval('F3FDFF/9FC3CA/3B6578', 0, 0, 429, 138)
                d.oval('446477/ACC5D7', 0, -22, 344, 89)
                d.line('C9F5FF', 7, (-425, 0), (-425, 644), (0, 853, 425, 644), (425, 0))
