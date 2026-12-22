from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        if u < 2.6:
            d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
            for j in range(97):
                d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
            d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
            with d.group(540, 1065, r=-0.28 + 0.08 * u, s=1.38 + 0.28 * ease(u, 0, 1.2)):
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
        else:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            with d.group(540, 1097, s=1.94):
                d.oval('030911', 15, 60, 267, 175, k=3, a=0.91)
                d.oval('E8FAFF/6A97A4/295069', 0, 13, 238, 149)
                d.oval('F7FEFF/BDD2D8/78A8B6', 0, -4, 238, 146)
                d.oval('83A3B1/DDECEE/F4FAFF', 0, -4, 217, 127)
                d.oval('E6F3F5/FFFFFF', 0, 2, 193, 111)
            for j in range(17):
                a = j * 2.4
                r = sqrt(j) * 74
                with d.group(515 + r * cos(a), 1084 + 0.61 * r * sin(a), r=a, s=0.041 + 0.116 * sin(j) ** 2):
                    d.oval('0E2131', 98, 99, 431, 220, k=3, a=0.78)
                    d.shape('616266/272830/10131A', (-313, 28), (-161, -215), (53, -183), (192, -146), (282, 93), (59, 218), (-186, 194))
                    d.shape('77777D', (-313, 28), (-161, -215), (53, -183), (-55, 36))
            with d.group(448, 1104, r=-0.26, s=0.32 + 0.36 * ease(u, 5.26, 9.24)):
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
            d.oval('FFEEAB', 466, 987, 111, k=3, a=0.62 * (ease(u, 7.33, 8.01) - ease(u, 9.27, 10.26)))
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_01_172260bd1516.jpg', u, 0.72, 4.47, credit='Nguồn · Dante S. Lauretta et. al.')
