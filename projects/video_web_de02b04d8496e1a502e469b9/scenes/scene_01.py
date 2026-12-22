from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 7.6
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2388ac', 585, 895, 766, 432, k=3, a=0.46)
        for i in range(85):
            x = (379 * i + 18 * sin(i + u * 0.5)) % 1080
            y = (i * 79 + (13 + i % 17) * u) % 1920
            d.oval('bfdbee', x, y, 1 + i % 5, a=0.22 + 0.2 * sin(i + u))
        for i in range(30):
            d.oval('ffb65d' if i < 15 or e < 0.97 else '385477', 190 + i % 10 * 78, 654 + 57 * (i // 10), 18)
        for j in range(3):
            with d.group(258 + 243 * j + 58 * sin(u + j), 983 + 86 * sin(u * 0.7 + j * 3), r=0.14 * cos(j + u)):
                d.shape('e87836', (-58, 0), (-116, 45), (-116, -42))
                d.oval('ffd26c/f47536/b64127', 0, 0, 82, 46)
                d.oval('fff89d', 42, -12, 16)
                d.oval('091626', 46, -12, 9)
                d.line('efffc6', 5, (16, -35), (-2, 0, 16, 33))
    blit(img, text('15 / 30', BV_XBOLD, 66, (255, 188, 109)), 540, 1202, e)
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
