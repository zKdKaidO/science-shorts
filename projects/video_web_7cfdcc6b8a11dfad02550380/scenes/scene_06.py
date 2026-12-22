from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        enlarge = ease(u, 11.35, 13.8) - ease(u, 15.24, 17.88)
        with d.group(543, 1106, r=0.15 * sin(u * 0.39), s=0.81 - 0.21 * enlarge):
            d.shape('919399/3D4045/12141E', *[(295 * (1 + 0.04 * sin(29 * i)) * cos(i * tau / 44), 286 * (1 + 0.053 * sin(11 * i)) * sin(i * tau / 44) * (1 - 0.25 * abs(cos(i * tau / 44)))) for i in range(44)])
            for i in range(147):
                a = i * 2.3999
                r = 278 * sqrt((i + 0.7) / 147)
                x = r * cos(a)
                y = r * sin(a) * (1 - 0.236 * abs(cos(a)))
                w = 6 + 22 * sin(i * 27) ** 2
                d.oval('11101B', x + w * 0.47, y + w * 0.43, w * 1.35, w * 0.73, a=0.61)
                d.shape('AEADB0/555962/262937' if y < 49 else '66656C/383842/1B1D27', (x - w, y), (x - 0.34 * w, y - w * 0.84), (x + w * 0.58, y - w * 0.71), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
                d.shape('2B2F38', (x + 0.42 * w, y - 0.68 * w), (x + w, y + w * 0.47), (x - 0.42 * w, y + w * 0.59))
            d.oval('0B0618', -119, 166, 417, 376, k=3, a=0.66)
        for j in range(11):
            a = tau * j / 11 - pi * 0.5
            f = ease(u, 5.43 + j * 0.31, 6.12 + j * 0.31)
            with d.group(540 + 362 * cos(a), 1106 + 363 * sin(a), s=0.001 + f * 1.26):
                d.oval('F4C978', 0, 1, 72, k=3, a=0.72)
                if j % 3 == 1:
                    d.shape('FFC46A/AC5E3B', (-32, 0), (0, -33), (33, 0), (0, 37))
                    d.shape('FFEEBD', (-32, 0), (0, -33), (-7, 8))
                elif j % 3 == 2:
                    d.shape('CCE9ED/497A9A', (-37, -16), (21, -37), (42, -7), (11, 34), (-31, 17))
                    d.shape('EEFDFF', (-37, -16), (21, -37), (10, -9), (-31, 17))
                elif j != 0 or enlarge < 0.08:
                    with d.group(0, 0, s=0.89):
                        d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                        d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                        d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                        d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                        d.line('F0FDFE', 3, (-14, 3), (-14, 37))
        if enlarge > 0.001:
            d.oval('0C2333', 540, 1112, 424, 441, k=3, a=enlarge)
            with d.group(540, 743 + 359 * enlarge, r=0.095 * sin(u * 4), s=1.08 + 3.43 * enlarge):
                d.shape('AAD4DD/699CAE', (-44, -23), (15, -37), (42, -16), (39, 24), (-14, 40), (-45, 17))
                d.shape('FAFFFF/E7F9FF', (-44, -23), (15, -37), (42, -16), (-14, 2))
                d.shape('B3DEE4/7BADC2', (-44, -23), (-14, 2), (-14, 40), (-45, 17))
                d.line('FFFFFF', 4, (-41, -18), (-15, 1), (41, -15))
                d.line('F0FDFE', 3, (-14, 3), (-14, 37))
    if 6.91 <= u < 11.42 or u >= 17.76:
        blit(img, text('11', BV_XBOLD, 153, (255, 246, 211)), 540, 1100)
    if 13.46 < u < 15.44:
        blit(img, text('NaCl', BV_XBOLD, 52, (255, 245, 211)), 540, 1375)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_06_44a0f95b1008.jpg', u, 0.0, 3.7, credit='Nguồn · Dante S. Lauretta et. al.')
