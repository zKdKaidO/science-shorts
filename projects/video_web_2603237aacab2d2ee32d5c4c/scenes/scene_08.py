from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        sink = ease(u, 7.53, 12)
        land = ease(u, 12.66, 16.95)
        sea = 697 - 637 * sink
        d.rect('0A3463/92DBE0/FFDB9A', 0, 0, 1080, sea)
        d.oval('FFF0B7', 805, sea - 204, 132)
        d.oval('FFD18C', 805, sea - 204, 386, k=3, a=0.64)
        for i in range(3):
            d.shape('1E5D6B', (0, sea - 87 - i * 25), (72, sea - 171, 155, sea - 127, 344, sea + 4), (0, sea + 8))
        d.rect('64D8D7/075A7A/031833', 0, sea, 1080, 1920 - sea)
        d.rect('539594', 0, 0, 1080, 1920, k=4, a=0.08)
        d.oval('03689C', 786, 578, 739, 1284, k=3, a=sink * 0.37)
        if sink > 0.05:
            d.shape('43777C/04223D', (0, 1811 - 746 * land), (385, 1695 - 746 * land, 762, 1865 - 746 * land, 1080, 1699 - 746 * land), (1080, 1920), (0, 1920))
            for j in range(57):
                d.oval('619691/16455B', j * 387 % 1080, 1821 + j * 31 % 442 - 746 * land, 26 + j % 44, 12 + j % 18)
        with d.group(540 + 56 * sin(0.41 * u), 660 + 13 * sin(2 * u) + 277 * sink + 62 * land, s=1.49 + 0.56 * ease(u, 2.18, 3.21) - 1.58 * sink, r=0.081 * sin(u * 2) + sink * 1.24):
            porous = True
            bread = False
            wet = 0.88 * ease(u, 3.24, 8.9)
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
        pts = [(j * 24, sea + 13 * sin(0.32 * j - u * 3) + 4 * cos(j + u)) for j in range(46)]
        d.shape('298CAD/0C4D74/021B31', *pts, (1080, 1920), (0, 1920), a=0.68)
        d.line('D6FFFF', 7, *pts)
        for i in range(44):
            d.line('9FEAE0', 4, ((i * 328 + 27 * u) % 1270 - 182, sea + i * 37 % 826 + 11 * sin(i + 2 * u)), ((i * 328 + 27 * u) % 1270 - 74, sea + i * 37 % 826 + 9 * sin(i + 2 * u)), a=0.25)
        for i in range(12):
            f = (i * 0.62 + 0.46 * u) % 1
            d.oval('ADECEC', 402 + i * 26 + 31 * sin(u + i), 721 - 746 * f + 179 * sink, 7 + i % 8, a=ease(u, 3.24, 5) * (1 - ease(u, 9.25, 12.13)) * (1 - f))
