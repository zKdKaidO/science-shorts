from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 4.82
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        d.rect('dbb785/888645', 0, 632, 1080, 586)
        d.rect('59ccec/07679a', 99, 632, 882, 586, k=1)
        for j in range(39):
            x = 133 + j * 317 % 825
            y = 653 + (j * 97 + u * 87) % 492
            d.line('c9fff7', 6, (x, y), (x, y + 23), a=0.53)
        for j in range(2):
            y = 756 + j * 87
            d.rect('c2f2ee', 99, y - 94 + 94 * e, 882, 14, a=0.38 + 0.6 * e)
        d.rect('102d48', 136, 911, 808, 189, a=0.94)
        v = ease(t, 0.52, 0.93)
        for j in range(2):
            x = 226 + 342 * j
            d.rect('fff8d4', x, 1115, 286, 94)
            d.rect('164767', x + 6, 1121, 274, 82)
            h = min(1, max(0, 1.2 * v - j))
            if h > 0.001:
                d.rect('91ffe9/31b9ed', x + 6, 1203 - 82 * h, 274, 82 * h)
    blit(img, text('1 m', BV_XBOLD, 47, (16, 36, 60)), 542, 807, e)
    blit(img, text('10 m³ trong 1 giây', BV_XBOLD, 50, (255, 241, 203)), 540, 961, e)
    blit(img, text('600 m³ trong 1 phút', BV_XBOLD, 50, (255, 207, 103)), 540, 1046, f)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
