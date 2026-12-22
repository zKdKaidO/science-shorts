from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        drift = -189 * u
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        zoom = ease(u, 0, 3.22)
        op = ease(u, 4.49, 5.76)
        pilot = ease(u, 5.62, 7.6)
        pull = ease(u, 7.05, 12.93)
        openD = ease(u, 13.04, 15.97)
        with d.group(507, 778 + 172 * zoom, r=0.04 * sin(u * 1.3), s=0.46 + 0.64 * zoom):
            with d.group(0, 99, s=1.71):
                d.oval('081A2F', 0, 46, 79, 22, k=3)
                d.shape('CDD0C4/50617B', (-75, 15), (-45, -43), (45, -43), (75, 15))
                d.rect('FF945A/E1371F/982E24', -82, 11, 164, 26)
                d.shape('526783/132A45', (-79, 37), (79, 37), (58, 54, -58, 54, -79, 37))
                d.oval('CAD0C5/525F72', 0, -42, 46, 11)
                d.rect('283448', -16, -63, 32, 21)
                for n in range(8):
                    d.oval('F7D9AB', -69 + 19 * n, 24, 2.6)
                d.rect('233958', -32, -25, 49, 26)
                d.rect('84D2E0', -26, -20, 36, 16)
            with d.group(0, -48, s=0.74 * (1 - 0.85 * pull)):
                d.rect('2C3F59', -174, -117, 348, 244)
                d.rect('D69254/98442C/552935', -168, -111, 336, 231)
                d.rect('DF7232/A9492A', -151, -96, 302, 192)
                for i in range(8):
                    yy = -77 + 20 * i
                    d.line('FFE5B0' if i % 3 else 'FF7839', 18, (-114, yy), (-78, yy - 19, 43, yy + 22, 114, yy))
                for side in (-1, 1):
                    with d.group(s=side, sy=1):
                        d.shape('CD5532/8A2A23/692232', (166, -112), (166, 119), (12 + 99 * op, 96), (12 + 99 * op, -86))
                        d.line('E48637', 6, (161, -107), (17 + 99 * op, -79), (17 + 99 * op, 88), (161, 106))
                        for i in range(12):
                            d.rect('FFD89D', 43 + 10 * i, -102 + i % 2, 4, 3)
                        d.rect('4E4641/928169/403940', 99 + 34 * op, -117, 25, 244)
                        d.rect('C5D6DE/5B6872', 91 + 34 * op, 11, 41, 41)
                        d.rect('565447', 97 + 34 * op, 19, 29, 20)
            if pilot > 0.001:
                h = -69 - 269 * pilot - 421 * pull
                d.line('F9EAD6', 5, (0, h + 123), (0, -41 - 429 * pull - 204 * (0.13 + 0.87 * pull) * (0.41 + 0.59 * (0.041 + 0.956 * openD))))
                with d.group(0, h, s=0.3 * pilot):
                    inflate = 0.28 + 0.72 * pilot
                    rings = False
                    with d.group(0, 0, s=inflate, sy=0.41 + 0.59 * inflate):
                        for i in range(15):
                            x = (i - 7) / 7
                            y = 44 * x * x
                            d.line('F0DEBE', 3.2, (x * 286, y), (x * 69, 327), (x * 32, 423))
                        for i in range(14):
                            a = pi * i / 14
                            b = pi * (i + 1) / 14
                            x = 286 * cos(a)
                            y = 44 * cos(a) * cos(a)
                            z = 286 * cos(b)
                            w = 44 * cos(b) * cos(b)
                            col = 'FFAE55/F35523/982318' if i % 3 == 1 or i == 0 or i == 13 else 'FFFDEC/FFE7B9/C39074'
                            d.shape(col, (x, y), (x + 4, y - 221 * sin(a), 23 * cos(a), -207), (23 * cos(b), -207), (z - 4, w - 221 * sin(b), z, w), (0.5 * (x + z), 0.5 * (y + w) + 18, x, y))
                        d.oval('703526', 0, -206, 24, 6)
                        if rings:
                            for m in range(2):
                                d.line('436287', 8, *[(t * (223 + 49 * m), -156 + 69 * m + (112 - 44 * m) * t * t) for t in [(i - 30) / 30 for i in range(61)]], a=0.92)
            d.line('F9EAD6', 7, (0, -53), (0, 29))
            if pull > 0.002:
                with d.group(0, -36 - 429 * pull, s=0.999, sy=0.13 + 0.87 * pull):
                    inflate = 0.041 + 0.956 * openD
                    rings = True
                    with d.group(0, 0, s=inflate, sy=0.41 + 0.59 * inflate):
                        for i in range(15):
                            x = (i - 7) / 7
                            y = 44 * x * x
                            d.line('F0DEBE', 3.2, (x * 286, y), (x * 69, 327), (x * 32, 423))
                        for i in range(14):
                            a = pi * i / 14
                            b = pi * (i + 1) / 14
                            x = 286 * cos(a)
                            y = 44 * cos(a) * cos(a)
                            z = 286 * cos(b)
                            w = 44 * cos(b) * cos(b)
                            col = 'FFAE55/F35523/982318' if i % 3 == 1 or i == 0 or i == 13 else 'FFFDEC/FFE7B9/C39074'
                            d.shape(col, (x, y), (x + 4, y - 221 * sin(a), 23 * cos(a), -207), (23 * cos(b), -207), (z - 4, w - 221 * sin(b), z, w), (0.5 * (x + z), 0.5 * (y + w) + 18, x, y))
                        d.oval('703526', 0, -206, 24, 6)
                        if rings:
                            for m in range(2):
                                d.line('436287', 8, *[(t * (223 + 49 * m), -156 + 69 * m + (112 - 44 * m) * t * t) for t in [(i - 30) / 30 for i in range(61)]], a=0.92)
                    if openD < 0.92:
                        for j in range(14):
                            x = (j - 6.5) * 7.4
                            d.line('FFEAC9', 3, (x, -9), (x + 69 * (1 - pull), 131, x - 56 * (1 - pull), 282, x * 0.53, 428), a=0.94 * (1 - openD))
        caption = 1342
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
    if 11.47 < u < 14.77:
        blit(img, text('Tổng dây > 4 km', BV_XBOLD, 40, (252, 241, 188)), 254, 771)
