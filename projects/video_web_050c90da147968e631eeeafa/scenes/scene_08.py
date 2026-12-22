from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('061820/123d41/071a27', 0, 0, 1080, 1920)
        z = 4.32
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('68dbbe', 410, 891, 750, 560, k=3, a=0.22)
        for i in range(17):
            d.line('7fd2bd', 1, (i * 70, 579), (i * 70, 1281), a=0.09)
        d.rect('468487/b4fff6', 0, 645, 1080, 101)
        for h in [-1, 1]:
            lift = e if h == 1 else 0
            with d.group(540 + (234 + 585 * ease(t, 0.48, 0.65)) * h, 926):
                d.rect('354d60/86abad', -82, 138, 169, 128)
                d.oval('8fcdb1/47758a', 0, 67, 128, 124)
                for j in range(5):
                    x = (j - 2) * 58
                    b = lift * (j + 1) / 5
                    d.line('8fc7b3', 49, (x * 0.69, 73), (x, -48), (x + 41 * b, -141 + 79 * b))
                    d.oval('cdff85/5fc87a', x + 41 * b, -147 + 79 * b, 29, 33)
                    d.oval('d3ff68', x, -180, 63, 19, k=3, a=1 - b)
        with d.group(-411 + 1776 * ease(t, 0.576, 1), 909, s=0.62):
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
    blit(img, text('Bám · Đổi góc · Nhả', BV_XBOLD, 46, (200, 255, 121)), 540, 1130, ease(t, 0.78, 0.9))
    blit(img, text('Mô phỏng', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
