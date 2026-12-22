from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        if u < 12.89:
            hidden = ease(u, 6.17, 8.31) - ease(u, 10.67, 12.32)
            scan = 199 * ease(u, 0.41, 3.18) - 132 * ease(u, 3.2, 3.86) + 9 * ease(u, 3.86, 4.62) + 121 * ease(u, 4.65, 5.63)
            focus = [ease(u, m, m + 0.084) for m in (3.91, 4.11, 4.46)]
            with d.group(0, 784, sy=1.51):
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
                d.rect('BDDFF9', 389, -125, 58, 253, a=0.23 * hidden)
        else:
            dist = 1 - ease(u, 13.32, 15.43) + 0.37 * ease(u, 15.57, 16.36)
            val = ease(u, 15.52, 15.86)
            with d.group(0, -346):
                for side in (-1, 1):
                    with d.group(537 + side * (71 + 265 * dist), 1096 - 152 * side * dist, r=side * 0.4 * dist):
                        d.shape('FFD589/9B5132', (-71, 4), (-56, -44), (-18, -61), (31, -53), (68, -11), (54, 45), (-20, 60), (-50, 34))
                        d.shape('C77842', (-71, 4), (-10, 13), (31, -53), (68, -11), (54, 45), (-20, 60))
                        d.line('FFE18D', 5, (-46, -44), (-16, -56), (25, -51))
                        d.line('FFFFFF', 10, (-22, 0), (22, 0), a=val)
                        if side > 0:
                            d.line('FFFFFF', 10, (0, -22), (0, 22), a=val)
            with d.group(541, 754, r=-0.52, s=1.85):
                glow = max(0, 1 - abs(u - 16.94) * 3.67) + max(0, 1 - abs(u - 17.29) * 3.2)
                d.oval('7DDFFF', 0, 0, 140, k=3, a=0.63 * glow)
                for (size, col) in ((17, '80D8FF'), (6, 'FFFFFF')):
                    d.line(col, size, (-63, 0), (-26, -9), (-34, 8), (0, -2), (26, -18), (12, 4), (56, -4), a=glow)
    if u < 12.89:
        blit(img, text('SuperCam   ·   12.10.2024', BV_XBOLD, 46, (179, 229, 240)), 540, 316)
