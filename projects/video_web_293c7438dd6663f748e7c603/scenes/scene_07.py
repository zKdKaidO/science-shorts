from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 8.94
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        progress = ease(t, 0.01, 0.89)
        points = [(0.26, 132), (0.729, 132)]
        d.rect('062136', 80, 1002, 920, 244, a=0.87)
        for j in range(4):
            d.line('95aeb8', 2, (96, 1033 + j * 54), (986, 1033 + j * 54), a=0.23)
        for i in range(179):
            a = i / 180
            b = (i + 1) / 180
            x = 90 + i * 5
            y = 1068
            yy = 1068
            slope = 32
            for (v, h) in points:
                y = y + h * max(0, 1 - abs(v - a) * slope)
                yy = yy + h * max(0, 1 - abs(v - b) * slope)
            if a <= progress:
                d.line('89ffec', 6, (x, y), (x + 5, yy))
        d.line('ffda8d', 3, (90 + 895 * progress, 1004), (90 + 895 * progress, 1235))
        d.line('ffbb88', 6, (682, 961), (682, 1240))
        d.line('fff6bd', 6, (682, 956), (682 + 52 * e, 956), a=e)
        d.oval('fcbd72', 324, 790, 138)
        d.oval('27213a', 324, 790, 124)
        for j in range(12):
            d.oval('fedb9c', 324 + 110 * cos(j * pi / 6), 790 + 110 * sin(j * pi / 6), 6)
        d.line('ffe19b', 10, (324, 790), (324 + 98 * sin(3 * tau * t), 790 - 98 * cos(3 * tau * t)))
        d.oval('fad79e/b3663e/47213a', 766, 794, 134, a=f)
        for j in range(5):
            y = 712 + 43 * j
            d.line('edbb7c', 8, (664, y), (765, y + 23, 865, y), a=f * 0.6)
    blit(img, text('Độ lệch phóng đại', BV_XBOLD, 42, (255, 220, 148)), 549, 588, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
