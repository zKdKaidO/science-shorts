from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    near = ease(u, 4.55, 6.25)
    shift = ease(u, 9.33, 13.46)
    yy = 719
    x = 526 - 119 * shift
    with vector_layer(img) as d:
        d.rect('091624/2C3947/0B1423', 0, 0, 1080, 1920)
        d.oval('FFD778', 525, yy, 580, 592, k=3, a=0.62 + 0.31 * shift)
        d.oval('FFF7C1/FFD976', 526, yy, 252)
        d.oval('FFFFE0', 526, yy, 240)
        d.oval('F4BE64/5B3D31/CEA067', x, yy, 296)
        d.oval('2D2730/141725/241C25', x, yy, 285)
        for n in range(52):
            a = tau * n / 52
            d.line('E7A95F', 3, (x + 286 * cos(a), yy + 286 * sin(a)), (x + 293 * cos(a), yy + 293 * sin(a)), a=0.8)
        d.oval('FFFAB3', 783, yy - 21, 142, 227, k=3, a=shift * 0.7)
        if near < 1:
            y = 532
            with d.group(1260 * near, 0):
                d.shape('E9DBBC/9DA4A5', (0, y + 13), (1080, y - 21), (1080, y + 449), (0, y + 441))
                d.oval('181D2B', 535, y + 237, 379, 118)
                d.oval('F6D768', 535, y + 241, 23)
                d.oval('FFFFBB', 535, y + 241, 54, k=3)
        d.oval('061322', 518, 1348, 946, 402, k=3, a=0.88)
    if 6.64 < u < 9.63:
        blit(img, text('Che kín', BV_XBOLD, 56, (255, 223, 145)), 526, 719)
    if u > 14.23:
        blit(img, text('Đã thấy mép đèn', BV_XBOLD, 44, (255, 222, 167)), 410, 719)
