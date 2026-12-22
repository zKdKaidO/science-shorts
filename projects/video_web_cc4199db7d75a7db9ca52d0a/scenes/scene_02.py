from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        t = ease(u, 1.86, 4.5)
        with d.group(509 - 903 * t, 744, s=1.62):
            d.oval('020B15', 21, 161, 179, 42, k=3)
            d.shape('87C6D4/326378', (-77, -198), (-75, -106), (-132, -64, -137, -36, -137, 119), (-136, 185, 135, 185, 137, 119), (137, -39, 133, -63, 76, -106), (77, -198), a=0.76)
            d.shape('FFF5BA/E6C876/CE9147', (-119, -51), (-129, -17, -129, 56, -124, 123), (-119, 169, 117, 170, 124, 123), (129, 50, 129, -22, 119, -51))
            d.oval('FFF7CA/F2DA91', 0, -49, 119, 24)
            for j in range(21):
                d.oval('FFF3CF', 90 * sin(j * 13), -51 + 12 * cos(j), 4 + j % 7, 5)
            d.line('CDFAFF', 13, (-55, -168), (-55, -94), (-114, -48, -106, 13, -106, 99), a=0.62)
            d.oval('D2F3F9', 0, -197, 88, 21)
            d.oval('245267', 0, -197, 75, 15)
            d.line('E1F7EF', 6, (121, -23), (122, 123))
        with d.group(-369 + 1059 * t, 840 - 33 * ease(u, 5.4, 7.2), r=-0.16, s=0.93 + 0.68 * ease(u, 4.06, 7.06)):
            d.shape('FFD8AE/E99772/AE553F', (-1328, -76), (-645, -96, -389, -135, -155, -159), (163, -228, 277, -36, 105, 101), (-73, 222, -382, 148, -1328, 336))
            for i in range(11):
                d.line('BC694F', 3, (-56 + i * 8, 75 + i * 2), (154, 30, 119, -177, -47, -117 + i * 9), a=0.66)
            for i in range(3):
                d.line('AE523C', 5, (-351 + 12 * i, -87), (-317 + 12 * i, -36, -348 + 13 * i, 27), a=0.49)
            with d.group(-58, -200, s=0.68):
                d.oval('773516', 0, 34, 91, 19, k=3, a=0.87)
                d.shape('FFEE8C/FFBA1F/813211', (-67, 13), (-78, -21, -43, -49, -18, -47), (3, -65, 40, -48, 53, -26), (89, 3, 63, 39, 40, 39), (-24, 60, -57, 34, -67, 13))
                d.shape('BD6715', (-62, 13), (-31, -18), (-5, -6), (42, -23), (49, -17), (10, 14), (-14, 1), (-56, 24))
                d.oval('FFE48C', 29, 17, 21, 10)
                d.oval('FFC33F', -35, 18, 19, 11)
                d.oval('FFE687', -35, -19, 20, 14)
                d.oval('FFFED5', -41, -25, 10, 7)
                d.oval('FFF5AC', -6, -38, 12, 6)
                d.line('FFE38A', 4, (6, -13), (26, -39, 51, -24))
