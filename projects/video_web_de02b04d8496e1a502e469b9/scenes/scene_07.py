from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('02091e/073254/010c20', 0, 0, 1080, 1920)
        z = 3
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        d.oval('2388ac', 585, 895, 766, 432, k=3, a=0.46)
        for i in range(85):
            x = (379 * i + 18 * sin(i + u * 0.5)) % 1080
            y = (i * 79 + (13 + i % 17) * u) % 1920
            d.oval('bfdbee', x, y, 1 + i % 5, a=0.22 + 0.2 * sin(i + u))
        for j in range(2):
            h = (390 + 47 * j) * ease(t, 0.37 + 0.21 * j, 0.54 + 0.24 * j)
            x = 202 + 416 * j
            d.rect('103550', x, 675, 264, 451)
            d.rect('ffd694/b76c35' if not j else '93ecee/136191', x, 1126 - h, 264, h + 0.1)
        d.line('fff9cc', 5, (134, 1129), (953, 1129))
        d.line('ffcb6b', 4, (140, 736), (955, 736), a=f)
    blit(img, text('Nhà bỏ đi', BV_XBOLD, 41, (255, 244, 221)), 335, 1197, 1)
    blit(img, text('Bẫy', BV_XBOLD, 41, (255, 244, 221)), 752, 1197, 1)
    blit(img, text('Carbon hữu cơ', BV_XBOLD, 48, (170, 249, 220)), 540, 611, ease(t, 0.28, 0.42))
    blit(img, text('Số căn × lượng mỗi căn', BV_XBOLD, 48, (255, 229, 166)), 540, 896, 1 - ease(t, 0.26, 0.37))
    blit(img, text('Mô phỏng · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
