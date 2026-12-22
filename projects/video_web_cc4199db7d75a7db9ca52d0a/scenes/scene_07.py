from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 7.94:
            d.oval('EB6A29', 559, 1061, 561, 383, k=3, a=0.63 * (1 - ease(u, 4.63, 6.77)))
            f = ease(u, 4.04, 5.92)
            for j in range(47):
                z = 332 * sqrt((j + 1) / 47) * (1 - f)
                a = j * 2.399 + f * 0.67
                with d.group(540 + z * cos(a), 1101 + z * 0.71 * sin(a), r=a, s=1 - 0.92 * f):
                    d.shape('FFF6A5/EAA21A', (0, -26), (38, 8), (10, 42), (-36, -6))
            with d.group(540, 1081, s=0.02 + 2.48 * f, r=-0.08 * u):
                d.oval('773516', 0, 34, 91, 19, k=3, a=0.87)
                d.shape('FFEE8C/FFBA1F/813211', (-67, 13), (-78, -21, -43, -49, -18, -47), (3, -65, 40, -48, 53, -26), (89, 3, 63, 39, 40, 39), (-24, 60, -57, 34, -67, 13))
                d.shape('BD6715', (-62, 13), (-31, -18), (-5, -6), (42, -23), (49, -17), (10, 14), (-14, 1), (-56, 24))
                d.oval('FFE48C', 29, 17, 21, 10)
                d.oval('FFC33F', -35, 18, 19, 11)
                d.oval('FFE687', -35, -19, 20, 14)
                d.oval('FFFED5', -41, -25, 10, 7)
                d.oval('FFF5AC', -6, -38, 12, 6)
                d.line('FFE38A', 4, (6, -13), (26, -39, 51, -24))
        else:
            d.oval('020B12', 539, 1422, 449, 114, k=3)
            d.rect('AAB8BD/475662/152333', 155, 961, 770, 452)
            d.oval('F3F1E5/667481/20323E', 540, 961, 385, 102)
            d.rect('243743/0A1121', 216, 1125, 642, 231)
            d.rect('8EE8CF/45B99B', 250, 1158, 574, 162)
            d.rect('B0B7B5/677475', 231, 886, 618, 113)
            d.oval('E9E2C5/646E7D', 540, 994, 309, 51)
            d.oval('F7F3DA/798994', 540, 885, 309, 75)
            d.oval('8FA1AD/DBE0DB', 540, 885, 287, 62)
            d.line('E9F1E3', 8, (312, 885), (432, 832, 636, 822, 767, 880))
            with d.group(540, 843, s=1.13):
                d.oval('773516', 0, 34, 91, 19, k=3, a=0.87)
                d.shape('FFEE8C/FFBA1F/813211', (-67, 13), (-78, -21, -43, -49, -18, -47), (3, -65, 40, -48, 53, -26), (89, 3, 63, 39, 40, 39), (-24, 60, -57, 34, -67, 13))
                d.shape('BD6715', (-62, 13), (-31, -18), (-5, -6), (42, -23), (49, -17), (10, 14), (-14, 1), (-56, 24))
                d.oval('FFE48C', 29, 17, 21, 10)
                d.oval('FFC33F', -35, 18, 19, 11)
                d.oval('FFE687', -35, -19, 20, 14)
                d.oval('FFFED5', -41, -25, 10, 7)
                d.oval('FFF5AC', -6, -38, 12, 6)
                d.line('FFE38A', 4, (6, -13), (26, -39, 51, -24))
            g = ease(u, 11.74, 13.03)
            d.rect('FBD663/DA8F17', 140, 1497, 728 * g + 1, 54, a=g)
            d.rect('E99162/B65137', 868, 1497, 72, 54, a=ease(u, 14.89, 15.61))
    if u > 8.94:
        blit(img, text('450 mg', BV_XBOLD, 87, (13, 51, 42)), 540, 1237)
    if 12.08 < u < 16.78:
        blit(img, text('91% vàng', BV_XBOLD, 53, (255, 222, 111)), 393, 1436)
    if 15.02 < u < 16.78:
        blit(img, text('Đồng', BV_XBOLD, 42, (247, 176, 121)), 891, 1436)
    if u >= 16.78:
        blit(img, text('450 × 91% ≈ 410 mg vàng', BV_XBOLD, 53, (255, 229, 132)), 526, 1436)
