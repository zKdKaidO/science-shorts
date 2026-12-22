from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        drift = -254 * u + 9 * u * u
        d.rect('071630/205281/9BC3D0', 0, 0, 1080, 1920)
        d.oval('A8E2FA', 153, 683, 849, 992, k=3, a=0.32)
        d.rect('75A7C6', 0, 0, 1080, 1920, k=4, a=0.12)
        for j in range(13):
            x = (j * 317 - 17 * u) % 1542 - 217
            y = (j * 437 + drift) % 2421 - 285
            d.oval('FCEBD8', x, y, 241 + 103 * sin(j), 38 + j % 5 * 11, k=3, a=0.38)
            d.oval('CEDBEE', x + 60, y + 21, 343, 44, k=3, a=0.32)
        yard = ease(u, 8.55, 9.32)
        if yard < 1:
            with d.group(518 + 17 * sin(u * 1.36), 1182 + 245 * ease(u, 4.63, 5.92), r=0.046 * sin(u)):
                with d.group(s=1.12):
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
                if u < 5.93:
                    dt = max(0, u - 5)
                    with d.group(-501 * dt, -313 - 413 * dt, s=0.666, r=-0.49 * dt):
                        rings = False
                        inflate = 0.12 + 0.88 * ease(u, 0.12, 1.75)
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
                if u > 5.94:
                    deploy = ease(u, 5.94, 7.31)
                    with d.group(0, -515 * deploy, s=1.11, sy=1.11 * deploy):
                        rings = True
                        inflate = 0.15 + 0.85 * deploy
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
        d.rect('143147/186157/092B3F', 0, 0, 1080, 1920, a=yard)
        d.rect('A4D699', 0, 0, 1080, 1920, k=4, a=0.23 * yard)
        for j in range(17):
            d.rect('BDEAD3', j * 67, 0, 1, 1920, a=0.13 * yard)
            d.rect('BDEAD3', 0, j * 70 + 468, 1080, 1, a=0.13 * yard)
        for idx in range(2):
            radius = 129 if idx == 0 else 301
            cx = 213 if idx == 0 else 676
            cy = 895 if idx == 0 else 1100
            paint = ease(u, 8.82 + idx, 10 + idx)
            if paint > 0.001:
                d.oval('FFE48A' if idx == 0 else '5DDCDD', cx, cy, radius, radius, a=0.46 * ease(u, 13.91, 15.39))
                d.line('FBF2D2', 7, *[(cx + radius * cos(tau * j * paint / 108), cy + radius * sin(tau * j * paint / 108)) for j in range(109)])
                d.line('FFA657', 7, (cx - radius, cy), (cx + radius, cy), a=ease(u, 11.07, 11.63) * (1 - ease(u, 17.75, 18.12)))
            if u > 18.12:
                for j in range(169):
                    dx = 46 * (j % 13 - 6) + 6 * sin(u + j)
                    dy = 46 * (j // 13 - 6) + 9 * cos(2.3 * u + j * 0.9)
                    if dx * dx + dy * dy < (radius - 15) * (radius - 15):
                        d.oval('FAFFDA', cx + dx, cy + dy, 6.4, a=0.86 * ease(u, 18.12, 18.81))
        caption = 396
        d.oval('031831', 522, caption, 1030, 506, k=3, a=0.96)
    if 2.54 < u < 4.93:
        blit(img, text('15 m', BV_XBOLD, 58, (255, 246, 210)), 517, 665)
    if 7.25 < u < 8.76:
        blit(img, text('35 m', BV_XBOLD, 60, (255, 246, 210)), 196, 1212)
    if 11.6 < u < 18.12:
        blit(img, text('15 m', BV_XBOLD, 44, (255, 246, 210)), 216, 843)
        blit(img, text('35 m', BV_XBOLD, 52, (255, 246, 210)), 676, 1043)
    if 15.9 < u < 18.12:
        blit(img, text('Diện tích ≈ 5,44 lần', BV_XBOLD, 43, (255, 245, 181)), 666, 1190)
