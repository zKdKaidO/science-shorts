from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        sea = 1155
        eat = ease(u, 8.89, 12.81)
        bend = ease(u, 11.58, 14.26)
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
        for j in range(8):
            g = (j / 8 + u * 0.44) % 1
            d.oval('B6FAFF', 738 + 54 * g - 34 * eat, sea + 78 - 78 * g, 4 + j % 8, a=eat * (1 - g))
        d.line('FFE896', 7, (768, 989), (768, 989 - 115 * bend), a=bend)
        d.shape('FFE896', (751, 888), (768, 863), (785, 888), a=bend)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate05.png', u, 0.38, 5.75, credit='Nguồn · NASA JSC · ISS074-E-8943', fade=0.)
