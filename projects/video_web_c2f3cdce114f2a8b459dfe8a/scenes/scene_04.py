from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('B26844/743536/171929', 0, 0, 1080, 1920)
        d.rect('EFB472', 0, 0, 1080, 1920, k=4, a=0.24)
        for i in range(44):
            d.oval('602E30', i * 213 % 1080, i * 131 % 1000, 13 + i % 8, 9, a=0.6)
        with d.group(537, 483, r=-0.26):
            d.oval('261C24', 32, 21, 126, 82, k=3, a=0.85)
            for side in (-1, 1):
                for j in range(3):
                    d.rect('211922', j * 66 - 83, side * 64 - 18, 35, 36)
            d.rect('FFCE8D/996348', -84, -54, 171, 108)
            d.rect('432D29', -60, -48, 84, 97)
            for j in range(5):
                d.rect('AD8672', -56 + j * 16, -47, 5, 94)
            d.oval('F3D3AF', 53, 0, 28)
            d.oval('24343D', 67, 0, 18)
        cx = -241 + 1541 * ease(u, 0.05, 11.84)
        with d.group(cx, 479):
            for j in range(238):
                a = j * 6.963 + u * 2.8
                r = 353 + 56 * sin(j * 29 - 0.36 * u)
                d.oval('FFDB8F' if j % 3 else 'FFF0C9', r * cos(a), r * sin(a), 22 + j % 10, 18 + j % 7, k=3, a=0.73)
                d.line('FFD786', 4, (r * cos(a), r * sin(a)), (r * cos(a + 0.09), r * sin(a + 0.09)), a=0.63)
        d.oval('061B32', 533, 992, 996, 438, k=3, a=0.65)
        hidden = 0
        scan = 24 * ease(u, 2.27, 3.95) + 117 * ease(u, 4.02, 8.07) + 58 * ease(u, 8.07, 9.24) - 131 * ease(u, 9.31, 9.51) + 8 * ease(u, 9.52, 9.96) + 123 * ease(u, 10.2, 11.7)
        focus = [ease(u, m, m + 0.056) for m in (9.34, 9.54, 9.89)]
        with d.group(0, 999):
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
            for j in range(2):
                x = 168 + 617 * j
                d.line('FFFBC5', 6, (x, -166), (x, 156), a=ease(u, 10.56 + j, 11.6 + j))
            for j in range(3):
                d.oval('FFEC8E', 295 + 105 * j, -213, 89, k=3, a=0.76 * (ease(u, 15 + j * 0.43, 15.47 + j * 0.43) - ease(u, 17.84, 18.75)))
