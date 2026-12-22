from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 4.28
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        d.rect('dbb785/888645', 0, 632, 1080, 586)
        d.rect('59ccec/07679a', 99, 632, 882, 586, k=1)
        for j in range(39):
            x = 133 + j * 317 % 825
            y = 653 + (j * 97 + u * (172 if 275 < x < 805 else 65)) % 492
            d.line('c9fff7', 6, (x, y), (x, y + (39 if 275 < x < 805 else 17)), a=0.53)
        d.rect('abdcee', 99, 632, 176, 586, a=0.6)
        d.rect('abdcee', 805, 632, 176, 586, a=0.6)
        for x in [275, 805]:
            d.line('fdf7ca', 5, (x, 632), (x, 1218), a=e)
        d.rect('09304a', 296, 798, 490, 212, a=0.84)
    blit(img, text('6 m', BV_XBOLD, 56, (255, 247, 197)), 540, 728, e)
    blit(img, text('6 × 2 × 2', BV_XBOLD, 59, (188, 250, 255)), 542, 851, e)
    blit(img, text('24 m³/s', BV_XBOLD, 65, (255, 220, 97)), 542, 947, ease(t, 0.56, 0.69))
    blit(img, text('2 m', BV_XBOLD, 38, (24, 62, 86)), 191, 724, e)
    blit(img, text('2 m', BV_XBOLD, 38, (24, 62, 86)), 892, 724, e)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
