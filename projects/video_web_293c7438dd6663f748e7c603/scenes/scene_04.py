from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('030515/181338/050e21', 0, 0, 1080, 1920)
        z = 5.58
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(97):
            d.oval('c9e7ff', i * 427 % 1080, (i * 199 + 22 * t) % 1920, 1 + i % 3, a=0.56 + 0.26 * sin(u * 1.43 + i))
        d.oval('b672c7', 451, 812, 690, 480, k=3, a=0.12)
        progress = ease(t, 0.01, 0.89)
        points = [(0.1, 144), (0.3, 73), (0.5, 144), (0.7, 73), (0.9, 144), (0.235, 42), (0.56, 47), (0.797, 40)]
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
        for i in range(5):
            x = 178 + 179 * i
            d.rect('a8f3ff', x - 35, 978, 70, 276, a=0.16)
            d.line('86d9f5', 3, (x, 971), (x, 1004))
        for i in range(3):
            x = [301, 594, 807][i]
            h = ease(t, 0.31 + 0.24 * i, 0.36 + 0.24 * i)
            d.line('ffae59', 8, (x, 816), (x, 1024), a=h)
            d.shape('ffae59', (x, 1067), (x - 18, 1019), (x + 18, 1019), a=h)
            d.oval('ffae59', x, 1099, 74, k=3, a=h * 0.58)
    blit(img, text('Ngoài lịch', BV_XBOLD, 58, (255, 200, 126)), 540, 719, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
