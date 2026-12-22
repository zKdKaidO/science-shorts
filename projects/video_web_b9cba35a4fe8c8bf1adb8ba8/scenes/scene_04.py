from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        drift = -133 * u
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        temp = ease(u, 10.76, 11.67)
        d.rect('641F25/B96040/89381D', 533, 0, 547, 1920, a=0.85 * temp)
        d.rect('99DFEE', 528, 532, 3, 919, a=0.61)
        for side in (-1, 1):
            with d.group(529 + side * 251, 935):
                for i in range(48):
                    a = 1 if side < 0 or i % 7 == 0 else 1 - ease(u, 4.08, 6.13)
                    z = (i * 157 - 181 * u) % 894 - 431
                    x = 41 + 107 * i % 153
                    h = 194 - x
                    y = (1 if i % 2 else -1) * (x + h * ease(-z, -156, 44))
                    d.oval('DBFFFF', y, z, 6, 7, a=0.71 * a * (1 - ease(u, 11, 11.55)))
                with d.group(s=0.566):
                    rings = False
                    inflate = 1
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
                    with d.group(0, 470, s=0.86):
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
                if 8.35 < u < 11.6:
                    with d.group(0, -132, r=-pi / 2):
                        col = '80F1E8'
                        sz = (208 if side < 0 else 78) * (0.75 + 0.25 * ease(u, 8.35, 9.24))
                        d.line(col, 15, (0, 0), (sz - 20, 0))
                        d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                        d.oval('FCF8D7', 0, 0, 11)
        d.oval('123A54', 251, 1478, 425, 252, k=3, a=0.92 * temp)
        d.oval('4A2130', 783, 1478, 425, 252, k=3, a=0.92 * temp)
        caption = 414
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
    if u > 14.37:
        blit(img, text('Trái Đất', BV_XBOLD, 48, (224, 249, 255)), 268, 1388)
        blit(img, text('Sao Hỏa', BV_XBOLD, 48, (255, 240, 199)), 775, 1388)
        blit(img, text('100%', BV_XBOLD, 63, (224, 249, 255)), 268, 1463)
        blit(img, text('≈ 1%', BV_XBOLD, 63, (255, 216, 133)), 775, 1463)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate04.png', u, 11.57, 14.39, credit='Nguồn · NASA / USGS · Viking 1', fade=0.)
