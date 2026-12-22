from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('06121c/253744/080f17', 0, 0, 1080, 1920)
        z = 1.92
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for i in range(25):
            x = i * 43
            d.line('53767e', 2, (x, 1237), (x, 915), (x + 132, 762), (x + 132, 574), a=0.31)
            d.oval('8da09e', x, 1237, 7, a=0.42)
        with d.group(292, 876, s=1.16):
            d.line('8ba3ae', 34, (0, 137), (0, 254))
            for h in [-1, 1]:
                x = h * (78 + 14 * sin(22 * u))
                d.line('d5e4ed', 36, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
                d.line('fcbd6a', 8, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
        with d.group(781, 820, s=0.52):
            d.line('8ba3ae', 34, (0, 137), (0, 254))
            for h in [-1, 1]:
                x = h * (78 + 14 * sin(22 * u))
                d.line('d5e4ed', 36, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
                d.line('fcbd6a', 8, (0, 145), (72 * h, 138, 75 * h, 66), (x, -175))
        for i in range(94):
            x = 591 + i * 4
            d.line('86ffe8', 5, (x, 1098 + 47 * sin(u * 6 + i * 0.22)), (x + 4, 1098 + 47 * sin(u * 6 + (i + 1) * 0.22)), a=e)
        d.rect('061224', 120, 779, 842, 269, a=e)
    blit(img, text(['32.768', '2.768', '768', '68', '8'][min(4, int(f * 5))], BV_XBOLD, 124, (255, 220, 105)), 540, 914, e)
    blit(img, text('Dao động minh họa chậm', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
