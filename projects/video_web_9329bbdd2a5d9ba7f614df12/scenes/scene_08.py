from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('09233a/155263/061b2d', 0, 0, 1080, 1920)
        z = 2.98
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(12):
            d.line('67cedd', 2, (11, 610 + 52 * j), (1067, 610 + 52 * j), a=0.14)
        d.rect('bab9a6/6f756b', 129, 636, 162, 556, k=1)
        for i in range(14):
            d.rect('532926', 146, 681 + 35 * i, 59 + i % 2 * 46, 7)
        d.rect('35d5e4/16559e', 45, 1129 - 316 * e, 307, 88 + 316 * e, a=0.85)
        d.line('fff4c8', 6, (442, 683), (442, 1101), (966, 1101))
        for i in range(9):
            a = ease(t, 0.05 + i * 0.044, 0.15 + i * 0.044)
            x = 471 + 7 * i * i
            y = 1077 - 44 * i
            d.oval('ffeb84', x, y, 12, a=a)
            if i > 0:
                d.line('a6f1ff', 4, (471 + 7 * (i - 1) * (i - 1), y + 44), (x, y), a=a)
        d.line('f7e967', 4, (340, 813), (723, 813), (723, 1110), a=f)
    blit(img, text('Mực nước', BV_XBOLD, 41, (255, 244, 221)), 544, 636, 1)
    blit(img, text('Lưu lượng', BV_XBOLD, 43, (255, 244, 221)), 737, 1178, 1)
    blit(img, text('Mô hình · không theo tỷ lệ', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
