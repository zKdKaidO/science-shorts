from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        drift = -58 * u
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        reveal = ease(u, 3.65, 5.36)
        d.rect('050E24', 0, 0, 1080, 1920, a=0.83 * reveal)
        if reveal > 0.01:
            with d.group(514, 1016, s=reveal):
                d.oval('FFAB72', 0, 0, 486, k=3)
                d.oval('E69466/A63E26/592334', 0, 0, 333, k=2)
                for i in range(29):
                    d.oval('873021', 199 * cos(i * 2.09), 242 * sin(i * 0.73), 14 + 14 * (1 + sin(i)), 18, k=3, a=0.52)
                d.line('702F29', 18, (-211, -40), (-84, -2, -11, 31, 106, 0), (139, 17))
                d.oval('FFCC83', -87, -111, 288, 245, k=3, a=0.46)
        with d.group(516, 1123 + 172 * reveal, s=3.4 - 1.97 * reveal):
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
        for side in (-1, 1):
            op = ease(u, 1.8 + side * 0.36, 3.22 + side * 0.36)
            with d.group(512 + side * (181 + 65 * op), 909 - 56 * op + 590 * reveal, r=side * 0.156 * op, s=1.13 - 0.29 * reveal):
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
        caption = 405
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
