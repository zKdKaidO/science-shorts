from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160f22/543326/1f1220', 0, 0, 1080, 1920)
        z = 0.6
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(21):
            y = 585 + j * 31
            d.line('a06851', 3, (0, y), (246, y - 13, 702, y + 21, 1080, y), a=0.16)
        d.oval('fba44c', 570, 901, 690, 398, k=3, a=0.23)
        c = 276
        y0 = 922
        curve = e
        g = 1 - 0.54 * f
        tilt = 1 - e + f
        for i in range(108):
            a = i * tau / 108
            b = (i + 1) * tau / 108
            r = (163 + 69 * cos(5 * a)) * curve
            r1 = (163 + 69 * cos(5 * b)) * curve
            x = c + r * cos(a) + (i - 54) * 3.8 * (1 - curve)
            x1 = c + r1 * cos(b) + (i - 53) * 3.8 * (1 - curve)
            d.line('d9e1ed', 14, (x, y0 + r * sin(a)), (x1, y0 + r1 * sin(b)))
        for j in range(6):
            for i in range(7):
                v = (1 - 2 * ease(g, 0.12 * i, 0.12 * i + 0.28)) * tilt
                x = 593 + i * 51 + (j - 2.5) * 9 * v
                y = 749 + 63 * j
                if j < 5:
                    d.line('aeb7ca', 4, (x, y), (x + 9 * v, y + 63))
                if i < 6:
                    x1 = 644 + i * 51 + (j - 2.5) * 9 * (1 - 2 * ease(g, 0.12 * i + 0.12, 0.12 * i + 0.4)) * tilt
                    d.line('aeb7ca', 4, (x, y), (x1, y))
                d.oval('e9eefe/667491' if (i + j) % 2 else 'ffda90/b45c22', x, y, 15)
    blit(img, text('Ấm lên', BV_XBOLD, 47, (255, 182, 104)), 751, 1196, e * (1 - ease(t, 0.56, 0.67)))
    blit(img, text('Nguội lại', BV_XBOLD, 47, (178, 238, 255)), 753, 1196, ease(t, 0.71, 0.88))
    blit(img, text('Mô hình giản lược', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
