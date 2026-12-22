from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    cut = 8.6
    with vector_layer(img) as d:
        if u < cut:
            th = -0.09 + 0.026 * min(u, 7.7)
            lin = max(0.0, min(1.0, (u - 7.7) / 0.9))
            p = lin * lin
            rb = 62.0
            sc = 2.1 + (420.0 / rb - 2.1) * p
            bx = 400.0 + 140.0 * p
            by = 790.0 + 210.0 * p
            rr = -0.62 + th
            lx = cos(rr) * 0.62 - sin(rr) * 0.78
            ly = -sin(rr) * 0.62 - cos(rr) * 0.78
            la = atan2(ly, lx)
            glint = 0.78 + 0.22 * ease(u, 5.0, 5.7)
            d.rect('7f8982/5c665f/343c38', 0, 0, 1080, 1920)
            d.rect('d2d8cf', 0, 0, 1080, 1920, a=0.07, k=4)
            with d.group(bx, by, r=th, s=sc):
                d.rect('e2bd3c/c59c27', -900, -262, 1800, 24, a=0.8)
                d.rect('2a312d', -900, -265, 1800, 3, a=0.5)
                for yy in (-150, 30, 210, 390):
                    d.line('2b332f', 3.5, (-900, yy), (900, yy))
                    d.line('9fa9a1', 1.4, (-900, yy + 3), (900, yy + 3), a=0.5)
                for (xx, yy) in ((-260, -150), (190, 30), (-120, 210), (330, 390)):
                    d.line('2b332f', 3, (xx, yy - 180), (xx, yy))
                d.oval('3e4642', 210, 150, 18, 13)
                d.oval('8b958e', 208, 147, 10, 7, a=0.8)
                d.line('c3cbc4', 1.2, (-200, 120), (-120, 108), a=0.3)
                d.line('c3cbc4', 1.0, (60, -90), (130, -96), a=0.25)
            d.oval('ffcf7a', 980, 150, 950, 900, a=0.2, k=3)
            sxo = -lx * 15.0
            syo = -ly * 15.0
            with d.group(bx, by, r=rr, s=sc):
                d.line('0a0c0b', 30, (240 + sxo, syo), (1100 + sxo, syo), a=0.32)
                d.line('0a0c0b', 64, (40 + sxo, syo), (310 + sxo, syo), a=0.38)
                d.oval('050605', sxo * 1.4, syo * 1.4, 84, 76, a=0.55, k=3)
                d.line('6c7479', 24, (300, 0), (1100, 0))
                d.line('2c3135', 5, (300, -ly * 8.5), (1100, -ly * 8.5), a=0.8)
                d.line('e4ebee', 3.5, (300, ly * 7.0), (1100, ly * 7.0), a=0.75)
                d.shape('f6eed8/dbcaa3/a48d69', (300, -30), (220, -31), (150, -33), (104, -39), (70, -50), (46, -30), (46, 30), (72, 49), (108, 41), (152, 35), (224, 32), (300, 30))
                d.line('fff7e4', 4, (110, ly * 20), (296, ly * 22), a=0.55)
                d.line('a8916a', 2.2, (132, -30), (120, -4, 134, 28), a=0.7)
                d.line('a8916a', 2.0, (104, -36), (90, 0, 106, 36), a=0.7)
                d.line('a8916a', 1.8, (160, -31), (154, 0, 162, 30), a=0.45)
                d.rect('5c646a/cdd4d8/565e63', 296, -34, 22, 68)
                blob = [(rb * (1 + 0.05 * sin(3 * a + 1) + 0.03 * sin(5 * a + 2) + 0.16 * max(0.0, -cos(a)) ** 4) * cos(a), rb * (1 + 0.05 * sin(3 * a + 1) + 0.03 * sin(5 * a + 2) + 0.16 * max(0.0, -cos(a)) ** 4) * sin(a)) for a in [tau * i / 72 for i in range(72)]]
                d.shape('fff5df/e6d2a6/a2865c', *blob, k=2)
                d.oval('6b5536', -lx * 24, -ly * 24, 46, 42, a=0.22, k=3)
                d.oval('c9ad7c', -6, 4, 40, 34, a=0.2, k=3)
                for (qx, qy, qr) in ((-18, -14, 5.0), (12, 20, 3.5), (-30, 16, 4.0), (20, -26, 3.0), (-44, -4, 2.5), (34, 6, 2.2)):
                    d.oval('fffbf2', qx, qy, qr, qr * 0.85, a=0.5)
                    d.oval('8a7150', qx + qr * 0.3, qy + qr * 0.4, qr * 0.6, qr * 0.3, a=0.3)
                rim = [((rb * (1 + 0.05 * sin(3 * a + 1) + 0.03 * sin(5 * a + 2) + 0.16 * max(0.0, -cos(a)) ** 4) - 3) * cos(a), (rb * (1 + 0.05 * sin(3 * a + 1) + 0.03 * sin(5 * a + 2) + 0.16 * max(0.0, -cos(a)) ** 4) - 3) * sin(a)) for a in [la - 1.1 + 2.2 * i / 24 for i in range(25)]]
                d.line('ffe186', 4.5, *rim, a=glint)
                d.oval('fffbe8', lx * 36, ly * 36, 8, 5, a=0.9)
                if p > 0:
                    ring = [(rb * cos(tau * i / 80), rb * sin(tau * i / 80)) for i in range(82)]
                    d.line('ffe186', 3.2 / sc, *ring, a=0.8 * p)
            d.oval('0e1210', 430, 1345, 540, 240, a=0.4 * (1.0 - p), k=3)
        else:
            R = 420.0 - 120.0 * ease(u, 8.6, 12.4)
            so = 1.0 + (R / 300.0 - 1.0) * 0.6
            cx = 540.0
            cy = 1000.0
            d.rect('02080d/04141d/010408', 0, 0, 1080, 1920)
            with d.group(cx, cy, s=so, anchor=(cx, cy)):
                d.oval('124c68', 520, 930, 420, 400, a=0.4, k=3)
                d.shape('ffd690', (140, 620), (290, 580), (920, 1180), (520, 1330), a=0.09)
                d.shape('20262a/0b0e10', (80, 1240), (300, 1205), (520, 1222), (760, 1198), (1000, 1225), (1000, 1520), (80, 1520))
                d.shape('2e2620/120e0b', (560, 1232), (572, 1150), (562, 1100), (590, 1040), (598, 1004), (640, 1004), (650, 1052), (676, 1110), (668, 1170), (690, 1234), k=1)
                d.oval('1a1410', 585, 1100, 22, 8)
                d.oval('1a1410', 660, 1140, 18, 7)
                d.line('d9b27a', 3, (572, 1150), (562, 1100), (590, 1040), (598, 1006), a=0.3)
                d.oval('ff8a3a', 619, 1000, 34, 14, a=0.6, k=3)
                for i in range(10):
                    f = cycle(u, 7.0, i / 10.0)
                    pr = 16 + f * 95
                    d.oval('1d1a17', 619 + f * 70 + 16 * sin(tau * f * 1.4 + i), 996 - f * 430, pr, pr * 0.82, a=0.6 * (1.0 - f) * min(1.0, f * 8.0), k=3)
                d.oval('ff9a4a', 621, 985, 22, 26, a=0.35, k=3)
                for i in range(28):
                    f = cycle(u, 11.0, i * 0.137 % 1.0)
                    d.oval('e6f0f2', 220 + i * 173 % 640 + 10 * sin(u * 0.4 + i), 1300 - f * 700, 2.2, 2.2, a=0.35 * min(1.0, (1.0 - f) * 4) * min(1.0, f * 4))
            W = 1200.0 - R
            Rp = (R + 1200.0) / 2.0
            hull = [(cx + Rp * cos(tau * i / 96), cy + Rp * sin(tau * i / 96)) for i in range(99)]
            d.line('161d22', W, *hull)
            d.line('2c3740', 170, *[(cx + (R + 140) * cos(a), cy + (R + 140) * sin(a)) for a in [-2.7 + 1.7 * i / 30 for i in range(31)]], a=0.55)
            d.line('3b2b1d', 230, *[(cx + (R + 230) * cos(a), cy + (R + 230) * sin(a)) for a in [0.5 + 2.1 * i / 30 for i in range(31)]], a=0.35)
            d.line('4d565d', 52, *[(cx + (R + 26) * cos(tau * i / 96), cy + (R + 26) * sin(tau * i / 96)) for i in range(99)])
            d.line('1f272d', 6, *[(cx + (R + 3) * cos(tau * i / 96), cy + (R + 3) * sin(tau * i / 96)) for i in range(99)])
            d.line('b6c0c7', 4, *[(cx + (R + 44) * cos(a), cy + (R + 44) * sin(a)) for a in [-2.6 + 1.4 * i / 24 for i in range(25)]], a=0.55)
            for i in range(16):
                a = tau * i / 16 + 0.1
                ox = cx + (R + 30) * cos(a)
                oy = cy + (R + 30) * sin(a)
                d.oval('2a3137', ox + 1.5, oy + 2, 8.5, 8.5)
                d.oval('8f989f', ox, oy, 7, 7)
                d.oval('d0d8dd', ox - 2, oy - 2, 2.5, 2.5, a=0.7)
            d.line('6fb3c6', 16, *[(cx + (R - 8) * cos(tau * i / 96), cy + (R - 8) * sin(tau * i / 96)) for i in range(99)], a=0.2)
            d.line('d6eef6', 10, *[(cx + (R - 42) * cos(a), cy + (R - 42) * sin(a)) for a in [-2.55 + 0.8 * i / 16 for i in range(17)]], a=0.14)
            mr = 1.0 - ease(u, 8.6, 9.5)
            if mr > 0:
                d.line('ffe186', 3.2, *[(cx + R * cos(tau * i / 96), cy + R * sin(tau * i / 96)) for i in range(99)], a=0.8 * mr)
    blit(img, text('Diễn họa', BV_XBOLD, 30, (228, 232, 226)), 936, 268)
