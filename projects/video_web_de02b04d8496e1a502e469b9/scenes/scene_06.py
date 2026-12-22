from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 3.1
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2388ac', 585, 895, 766, 432, k=3, a=0.46)
        for i in range(85):
            x = (379 * i + 18 * sin(i + u * 0.5)) % 1080
            y = (i * 79 + (13 + i % 17) * u) % 1920
            d.oval('bfdbee', x, y, 1 + i % 5, a=0.22 + 0.2 * sin(i + u))
        x = -184 + 263 * e
        with d.group(x, 806):
            d.rect('e69e32/e74f1e', 0, -101, 363, 269)
            d.rect('607379/0e1b21', 27, -73, 284, 132)
            for j in range(3):
                d.oval('a7faf7/10364d', 87 + 81 * j, -14, 37)
            d.line('ccded4', 31, (124, 164), (344, 286), (506, 226))
            d.rect('d6def1', 309, 39, 87, 53)
            d.shape('acfff8', (397, 41), (998, -186), (990, 401), (397, 86), a=0.14)
        with d.group(759, 949, s=0.49, sy=0.33):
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
        for h in [-1, 1]:
            y = 946 + h * (179 - 72 * f)
            d.line('b9ecf6', 14, (562, 946), (562, y), (945, y), (945, 946 + 66 * h * (1 - f)))
    blit(img, text('Buồng lấy mẫu', BV_XBOLD, 42, (170, 242, 255)), 750, 1175, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
