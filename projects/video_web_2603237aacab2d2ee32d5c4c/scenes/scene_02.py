from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        sea = 819
        d.rect('0A3463/92DBE0/FFDB9A', 0, 0, 1080, sea)
        d.oval('FFF0B7', 805, sea - 204, 132)
        d.oval('FFD18C', 805, sea - 204, 386, k=3, a=0.64)
        for i in range(3):
            d.shape('1E5D6B', (0, sea - 87 - i * 25), (72, sea - 171, 155, sea - 127, 344, sea + 4), (0, sea + 8))
        d.rect('64D8D7/075A7A/031833', 0, sea, 1080, 1920 - sea)
        d.rect('539594', 0, 0, 1080, 1920, k=4, a=0.08)
        drop = ease(u, 3.14, 3.75)
        px = 435 + 399 * ease(u, 5.1, D)
        py = sea - 25 - 332 * ease(u, 1.12, 2.92) + 332 * drop + 44 * sin(7 * (u - 3.75)) * drop * (1 - ease(u, 3.8, 5.63)) + 10 * sin(2 * u)
        arm = 835 * ease(u, 3.14, 3.83)
        if u < 3.85:
            with d.group(px - arm, py - 0.46 * arm):
                d.line('E09571', 126, (-910, -162), (-263, -41))
                d.oval('FFD79D/D78868', -212, -29, 124, 98)
                for z in range(3):
                    d.line('F5BC87', 52, (-217, -72 - z * 13), (-95, -52 - z * 42))
                    d.oval('F5BC87', -95, -52 - z * 42, 26)
        with d.group(px, py, r=0.12 * sin(2 * u), s=0.83):
            bread = False
            porous = True
            wet = 0
            edge = [(178 * cos(i * tau / 22) * (1 + 0.055 * sin(i * 4)), 132 * sin(i * tau / 22) * (1 + 0.076 * sin(i * 11.9))) for i in range(22)]
            d.shape('F9DFB3/C38D56/7A573A' if bread else 'F9E8C6/B4A389/63564E' if porous else '9C9C9D/3E515D/151D33', *edge)
            for h in range(68):
                rad = sqrt((h + 0.1) / 68)
                hx = 151 * rad * cos(h * 2.4)
                hy = 108 * rad * sin(h * 2.4)
                rr = 3 + h * 13 % 12
                if porous:
                    d.oval('FFE9C0', hx, hy + 3, rr * 1.22, rr)
                    d.oval('1B3041/725943' if not bread else '784820/E09649', hx, hy, rr * 1.22, rr)
                    if wet > 0 and h * 47 % 68 < wet * 68:
                        d.oval('71D6E5/187899', hx, hy, rr * 1.22, rr)
                else:
                    d.line('CCDEDB', 2, (hx, hy), (hx + rr * 0.7, hy - 2), a=0.4)
        if u < 3.85:
            with d.group(px - arm, py - 0.46 * arm):
                d.line('FFCC94', 63, (-234, 9), (-97, 37))
                d.oval('FFCC94', -97, 37, 32)
                d.oval('FFE3B4', -94, 38, 24, 17)
        pts = [(j * 24, sea + 13 * sin(0.32 * j - u * 3) + 4 * cos(j + u)) for j in range(46)]
        d.shape('298CAD/0C4D74/021B31', *pts, (1080, 1920), (0, 1920), a=0.68)
        d.line('D6FFFF', 7, *pts)
        for i in range(44):
            d.line('9FEAE0', 4, ((i * 328 + 27 * u) % 1270 - 182, sea + i * 37 % 826 + 11 * sin(i + 2 * u)), ((i * 328 + 27 * u) % 1270 - 74, sea + i * 37 % 826 + 9 * sin(i + 2 * u)), a=0.25)
        for j in range(14):
            t = ease(u, 3.7, 4.52)
            d.oval('C8FFFF', px + (1 - 2 * (j % 2)) * (76 + 179 * t * (0.5 + j % 7 * 0.08)), sea - 581 * t * (1 - t) + j * 3, 6 + j % 4, a=4 * t * (1 - t))
        for j in range(5):
            d.rect('B9734A/623A26', 0, 660 + j * 33, 177, 32)
        d.rect('6E3929/B97142', 92, 691, 57, 209, k=1)
