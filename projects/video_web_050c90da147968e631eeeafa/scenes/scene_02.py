from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 15.66
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        with d.group(462 + t * 186, 893, s=1.11):
            d.line('739f41', 46, (-112, 0), (-301, 9, -277, -118, -418, -45))
            d.line('9cb34a', 18, (-393, -56), (-441, -36), (-493, 20))
            for h in [-1, 1]:
                for j in [-1, 1]:
                    xx = 151 * j + 28 * sin(6 * u + j * h * 1.57)
                    yy = h * 165
                    d.line('74a452', 53, (j * 83, 0), (91 * j - 51, 111 * h), (xx, yy))
                    for i in range(5):
                        a = i * 0.64 - 1.44
                        x = xx + 71 * sin(a)
                        y = yy + h * 70 * cos(a)
                        d.line('9dcc66', 14, (xx, yy), (x, y))
                        d.oval('d8ed82', x, y, 15, 23)
                        for l in range(3):
                            d.line('649552', 2, (x - 11, y - 7 + 7 * l), (x + 11, y - 7 + 7 * l))
            d.oval('cdea64/629c48/326748', -5, 0, 206, 88)
            d.oval('d6df66/6f9d41/458655', 189, 0, 123, 98)
            for h in [-1, 1]:
                d.oval('294d31', 220, 51 * h, 38, 30)
                d.oval('dcba47/915927', 221, 51 * h, 28, 24)
                d.oval('131913', 225, 51 * h, 6, 23)
                d.oval('ffffff', 229, 44 * h, 5)
            for i in range(35):
                d.oval('396c4a', i * 47 % 312 - 155, 47 * sin(i * 14), 4 + i % 9, a=0.83)
            d.line('354133', 5, (282, -32), (305, 0, 282, 32))
            d.oval('fcfc8d', -154, 188, 149, k=3, a=e)
            d.oval('e6ff80', -154, 188, 10, a=e)
    blit(img, text('Ngón sau', BV_XBOLD, 43, (227, 255, 140)), 334, 1206, e)
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
