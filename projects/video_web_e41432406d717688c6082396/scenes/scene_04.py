from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160f22/543326/1f1220', 0, 0, 1080, 1920)
        z = 13.4
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(21):
            y = 585 + j * 31
            d.line('a06851', 3, (0, y), (246, y - 13, 702, y + 21, 1080, y), a=0.16)
        d.oval('fba44c', 570, 901, 690, 398, k=3, a=0.23)
        for j in range(3):
            y = 685 + 234 * j
            a = ease(t, 0.13, 0.25) if j == 0 else e if j == 2 else 0
            d.line(['fed180', 'b5c5d8', 'ff985c'][j], 22, (416, y - 57), (687, y + 93 - 150 * a), (943, y - 57))
    blit(img, text('Dây chun', BV_XBOLD, 46, (255, 244, 221)), 228, 686, 1)
    blit(img, text('Kim loại', BV_XBOLD, 46, (255, 244, 221)), 228, 920, 1)
    blit(img, text('Nitinol', BV_XBOLD, 48, (255, 196, 132)), 228, 1154, 1)
    blit(img, text('Mô hình giản lược', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
