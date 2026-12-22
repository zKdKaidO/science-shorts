from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 12.3
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2388ac', 585, 895, 766, 432, k=3, a=0.46)
        for i in range(85):
            x = (379 * i + 18 * sin(i + u * 0.5)) % 1080
            y = (i * 79 + (13 + i % 17) * u) % 1920
            d.oval('bfdbee', x, y, 1 + i % 5, a=0.22 + 0.2 * sin(i + u))
        d.shape('73c4ce/36618b', (91, 880), (498, 880), (339, 1065), (339, 1213), (240, 1213), (240, 1065))
        d.oval('cdffff', 294, 881, 207, 35)
        d.oval('081e38', 294, 881, 189, 26)
        d.rect('85b8ba/d2f4f7/6e949a', 221, 1088, 135, 135, k=1)
        d.rect('af7e49', 233, 1177, 110, 38)
        d.shape('8be7ff/4cb6ec', (1030, 631), (15, 717), (120, 1152), a=0.07 + 0.12 * e)
        for j in range(43):
            d.oval('ffe4b4', 154 + j * 53 % 302 + 13 * sin(j + u), 554 + (u * 61 + j * 47) % 335, 3 + j % 7, a=0.81)
        with d.group(307 + 57 * sin(u * 0.91), 598 + 277 * ease(t, 0.04, 0.9)):
            for j in range(11):
                d.oval('fff5cb', 21 * sin(4 * j + u), 16 * cos(j), 9)
    blit(img, text('Bẫy trầm tích', BV_XBOLD, 48, (138, 244, 236)), 691, 1042, f)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
