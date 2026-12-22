from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160f22/543326/1f1220', 0, 0, 1080, 1920)
        z = 2.42
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(21):
            y = 585 + j * 31
            d.line('a06851', 3, (0, y), (246, y - 13, 702, y + 21, 1080, y), a=0.16)
        d.oval('fba44c', 570, 901, 690, 398, k=3, a=0.23)
        c = 303
        y0 = 905
        curve = 1 - e * (1 - f)
        for i in range(108):
            a = i * tau / 108
            b = (i + 1) * tau / 108
            r = (163 + 69 * cos(5 * a)) * curve
            r1 = (163 + 69 * cos(5 * b)) * curve
            x = c + r * cos(a) + (i - 54) * 3.8 * (1 - curve)
            x1 = c + r1 * cos(b) + (i - 53) * 3.8 * (1 - curve)
            d.line('d9e1ed', 14, (x, y0 + r * sin(a)), (x1, y0 + r1 * sin(b)))
        c = 788
        step = 12 + 17 * f
        amp = 202 * (1 - f)
        for j in range(14):
            x = c + (j - 7) * step
            y = y0 + (j % 2 - 0.5) * amp
            y1 = y0 + (0.5 - j % 2) * amp
            d.shape('daf9ff/97a4bc/394759' if j % 2 else 'fff8df/c6cbd1/60738b', (x, y - 35), (x + step + 1, y1 - 35), (x + step + 1, y1 + 35), (x, y + 35), k=1)
            d.line('eefdff', 4, (x, y - 35), (x + step, y1 - 35))
    blit(img, text('Mô hình giản lược', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
