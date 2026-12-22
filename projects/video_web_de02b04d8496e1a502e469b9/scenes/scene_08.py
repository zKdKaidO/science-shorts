from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 8.48
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2388ac', 585, 895, 766, 432, k=3, a=0.46)
        for i in range(85):
            x = (379 * i + 18 * sin(i + u * 0.5)) % 1080
            y = (i * 79 + (13 + i % 17) * u) % 1920
            d.oval('bfdbee', x, y, 1 + i % 5, a=0.22 + 0.2 * sin(i + u))
        b = e
        y = 906 + b * 179
        with d.group(540, y, s=0.97 - 0.28 * b, sy=0.88 - 0.62 * b):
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
        x = 542 + 733 * e
        with d.group(x, 900 - 202 * e, s=0.93):
            d.line('7fd6dd', 24, (20, 0), (-34, 54 * sin(7 * u), -68, -87 * sin(7 * u), -130, 34 * cos(7 * u)))
            d.line('fff6d5', 5, (20, 0), (-34, 54 * sin(7 * u), -68, -87 * sin(7 * u), -130, 34 * cos(7 * u)))
            d.oval('fff9d8/e59559', 55, 0, 58, 41)
            d.oval('703f2f', 68, 5, 24, 25)
            d.oval('fff2a9', 74, 1, 15)
        d.shape('436b6f/0c2435', (0, 1126), (342, 1026, 676, 1226, 1080, 1065), (1080, 1336), (0, 1336))
        for x in [200, 875]:
            with d.group(x, 1125, r=0.4):
                for j in range(5):
                    with d.group(0, 0, r=j * tau / 5):
                        d.shape('ffbd67/d04b2a', (-26, 12), (0, -91), (26, 12))
                d.oval('ffba70', 0, 0, 27)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
