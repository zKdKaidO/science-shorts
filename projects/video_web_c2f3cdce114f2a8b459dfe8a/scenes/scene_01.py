from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        with d.group(381, 859, r=-0.15, s=0.88):
            d.line('112033', 45, (0, 196), (0, 456))
            d.oval('182736', 0, 453, 198, 32)
            d.line('8B9CA7', 14, (-185, -66), (-185, 264, 185, 264, 185, -66))
            d.oval('A0BDC4/536979/162135', 0, -126, 142, 139, k=1)
            d.rect('A0BDC4/536979/162135', -142, -126, 284, 216, k=1)
            for j in range(17):
                yy = -242 + j * 16
                cap = 117 * sqrt(max(0, 1 - (min(0, yy + 126) / 134) ** 2))
                d.line('132739', 10, (-cap, yy), (0, yy + 13, cap, yy))
            d.oval('132338', 0, 93, 142, 55)
            d.rect('344958/192941/061221', -142, 39, 284, 57, k=1)
            d.rect('EABB79/FFE5AC/BC7737', -142, 33, 284, 13, k=1)
            d.oval('74F7C7', 0, 79, 10)
            for side in (-1, 1):
                d.oval('7FA3AF/182737', side * 172, -52, 31)
                d.oval('BCDAE3/375569', side * 172, -52, 18)
        pull = ease(u, 7.38, 8.29) - ease(u, 8.79, 9.39)
        with d.group(474, 873, r=0.15):
            d.line('101728', 47, (215 + 214 * pull, 0), (541, 2, 619, -310, 811, -306))
            with d.group(214 * pull, 0):
                d.rect('F2CD87/FFE9B3/B88246', 0, -15, 156, 30)
                d.rect('DAB366', 27, -17, 13, 34)
                d.rect('44546B/263B4B/0F1F35', 114, -48, 154, 96)
                for j in range(6):
                    d.rect('718896', 156 + 16 * j, -46, 5, 92, a=0.83)
            d.rect('25384E/101E29', -5, -48, 114, 96)
            d.rect('FFDC88/AB6F36', 93, -39, 16, 78)
        scan = 68 * ease(u, 0.07, 3.49) + 8 * ease(u, 3.51, 4.35) + 123 * ease(u, 4.36, 5.74)
        focus = [ease(u, m, m + 0.069) for m in (3.53, 3.73, 4.07)]
        hidden = 0
        with d.group(0, 1467):
            wave = [7, 5, 6, 7, 17, 7, 7, 7, 10, 6, 6, 20, 16, 18, 14, 30, 33, 17, 43, 8, 24, 17, 14, 10, 11, 16, 18, 11, 11, 7, 11, 11, 14, 5, 12, 11, 20, 12, 16, 15, 16, 28, 19, 26, 11, 11, 13, 8, 12, 9, 6, 10, 9, 17, 17, 12, 11, 8, 9, 7, 7, 8, 13, 42, 38, 13, 14, 30, 57, 28, 116, 32, 57, 116, 101, 19, 16, 7, 4, 4, 5, 5, 4, 4, 3, 3, 5, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 4, 3, 3, 9, 6, 5, 17, 42, 36, 9, 15, 12, 18, 11, 5, 4, 3, 3, 3, 3, 4, 11, 47, 54, 51, 55, 13, 6, 13, 12, 10, 12, 10, 49, 30, 89, 38, 46, 57, 32, 40, 35, 78, 67, 41, 62, 93, 80, 89, 60, 62, 93, 26, 35, 40, 29, 41, 60, 36, 24, 37, 35, 26, 37, 31, 41, 14, 49, 52, 13, 18, 26, 37, 41, 15, 12, 15, 15, 13, 11, 15, 17, 10, 15, 11, 9, 10, 11, 12, 7, 8, 9]
            d.rect('05172B', 42, -156, 996, 312, a=0.83)
            for i in range(7):
                d.line('6288A5', 2, (57, i * 41 - 123), (1021, i * 41 - 123), a=0.27)
            for i in range(200):
                x = 73 + 4.68 * i
                hit = 67 <= i <= 75
                y = wave[i] * (1 - hidden if hit else 1)
                d.line('FFC459' if hit else '81DFEE', 3, (x, -y - 0.4), (x, y + 0.4), a=0.33 + 0.67 * ease(scan, i - 3, i))
            for j in range(3):
                x = 73 + 4.68 * (68.33, 70.34, 73.87)[j]
                v = focus[0] if j == 0 else focus[1] if j == 1 else focus[2]
                a = v * (1 - hidden)
                xx = 295 + j * 105
                d.line('FFCF76', 3, (x, -65), (x, -144), (xx, -213), a=a)
                d.oval('FFDA81', xx, -213, 15, a=a)
                d.oval('FFCA4B', xx, -213, 51, k=3, a=a * 0.62)
            d.line('FFF8C4', 4, (73 + 4.68 * scan, -139), (73 + 4.68 * scan, 139), a=0.83)
