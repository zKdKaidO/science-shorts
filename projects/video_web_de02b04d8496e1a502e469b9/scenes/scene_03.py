from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 5.12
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
        v = ease(t, 0.77, 0.95)
        if v < 0.99:
            with d.group(747 + 19 * sin(u), 735 + 319 * t, s=0.62 * (1 - v), sy=0.32 - 0.305 * v):
                d.oval('5df1e2', 0, 0, 308, 229, k=3, a=0.28)
                for j in range(6):
                    r = 310 - 34 * j
                    for i in range(42):
                        a = tau * i / 42
                        b = tau * (i + 1) / 42
                        h = r * (1 + 0.12 * sin(5 * a + u * 0.55 + j * 0.43) + 0.05 * cos(8 * a + u))
                        l = r * (1 + 0.12 * sin(5 * b + u * 0.55 + j * 0.43) + 0.05 * cos(8 * b + u))
                        d.line('c3fcff', 5 - j * 0.44, (h * cos(a), 0.77 * h * sin(a)), (l * cos(b), 0.77 * l * sin(b)), a=0.79 - 0.073 * j)
                for i in range(49):
                    a = i * 2.4
                    h = (297 if i % 2 else 151) * (1 + 0.11 * sin(5 * a + u * 0.55))
                    d.oval('ffa655', h * cos(a), 0.77 * h * sin(a), 6 + i % 2 * 5)
        for j in range(23):
            d.oval('ffdeb6', 738 + v * 229 * sin(7 * j), 1010 + 207 * v * cos(j), 6 + j % 4, a=v)
    blit(img, text('Vịnh Monterey', BV_XBOLD, 42, (194, 251, 234)), 732, 603, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
