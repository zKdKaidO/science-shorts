from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        if u < 8.69:
            sea = 707
            bend = 1
            eat = 0.65
            d.rect('061B37/326995/FAE0BC', 0, 0, 1080, sea)
            d.oval('FFEDBB', 912, sea - 217, 101)
            d.oval('FFE388', 909, sea - 220, 323, k=3, a=0.43)
            d.rect('278EB1/07466E/04132D', 0, sea, 1080, 1920 - sea)
            d.rect('718BB2', 0, 0, 1080, 1920, k=4, a=0.11)
            for j in range(66):
                x = (j * 227 + u * 21) % 1200
                y = sea + 29 + j * 113 % 1022
                d.line('9EDDE0', 4, (x, y), (x - 75, y + 3), a=0.22)
            base = sea - 175
            d.shape('FFFFFF/9AD7EF/4596B0', (-52, base - 58), (142, base - 109), (333, base - 53), (462, base + 8, 538, base + 8, 689, base - 68 * bend), (710, base - 89 * bend), (713, sea - 65), (715 - 101 * eat, sea - 22, 717 - 122 * eat, sea + 48, 737, sea + 97), (824, sea + 321), (488, sea + 355), (207, sea + 319), (-52, sea + 381))
            d.line('EBFFFF', 13, (215, base - 81), (333, base - 53), (462, base + 8, 538, base + 8, 689, base - 68 * bend), (710, base - 89 * bend))
            d.shape('43CFF7/0875A8', (323, base - 54), (467, base + 11, 537, base + 13, 664, base - 54), (323, base - 54), a=bend)
            d.rect('125373/022C50', 0, sea, 1080, 1920 - sea, a=0.58)
            d.line('BAF8FF', 7, (1080, sea), (713 - 76 * eat, sea))
            for i in range(8):
                x = 80 * i + 28
                d.line('3687A6', 4, (x, sea + 126), (x + 45, sea + 188), (x + 68, sea + 244), a=0.49)
            for j in range(5):
                d.line('FCD476', 4, (784, base - 53 + j * 59), (823, base - 53 + j * 59), a=ease(u, 3.25, 5.41))
        else:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            g = ease(u, 10.65, 12.91)
            d.rect('99694C/482734', 0, 912, 1080, 1008)
            d.oval('382220', 554, 939, 491, 29)
            d.line('ADB7B5', 43, (121, 747), (157, 879), (928, 879), (964, 747))
            d.line('F8F6EB', 14, (129, 748), (166, 865), (920, 865), (952, 748))
            d.shape('63EAF2/096496', (540 - 378 * g, 857 - 67 * g), (540 + 378 * g, 857 - 67 * g), (540 + 366 * g, 855), (540 - 366 * g, 855), a=g)
            if 10.19 < u < 13.03:
                d.line('74E1F7', 28, (740, 301), (603, 332, 530, 479, 534, 852), a=ease(u, 10.19, 10.71) * (1 - ease(u, 12.45, 13)))
            for sg in (-1, 1):
                d.oval('FFE468', 540 + sg * 419, 760, 130, k=3, a=ease(u, 13.16, 14.35) * (0.53 + 0.31 * sin(u * 3)))
