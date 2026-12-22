from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        if u < 16.32:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            tilt = -0.302 * ease(u, 4.3, 6.07)
            d.oval('0B1322', 540, 1116, 360, 31)
            d.shape('DBB573/78614A', (455, 1105), (526, 747), (554, 747), (624, 1105))
            with d.group(540, 774, r=tilt):
                d.rect('EDE9D8/826942', -349, -18, 698, 36)
                d.oval('574535', 0, 0, 37)
                d.oval('FFDB84', 0, 0, 22)
                for side in (-1, 1):
                    with d.group(side * 304, 0, r=-tilt):
                        d.line('D5B57D', 12, (0, 0), (0, -33))
                        d.rect('F9EDD4/8A6849', -193, -64, 386, 37)
                        with d.group(0, -201 - 160 * (1 - ease(u, 2.7, 4.3)), s=1.04):
                            porous = side > 0
                            wet = 0
                            bread = False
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
                            if side < 0:
                                d.shape('81F1EF/1685C0/074377', *edge, a=ease(u, 12.6, 13.74))
                                d.line('CBFFFF', 6, (-132, -74), (-81, -114, -38, -109), a=ease(u, 12.6, 13.74))
        else:
            sea = 789
            d.rect('0A3463/92DBE0/FFDB9A', 0, 0, 1080, sea)
            d.oval('FFF0B7', 805, sea - 204, 132)
            d.oval('FFD18C', 805, sea - 204, 386, k=3, a=0.64)
            for i in range(3):
                d.shape('1E5D6B', (0, sea - 87 - i * 25), (72, sea - 171, 155, sea - 127, 344, sea + 4), (0, sea + 8))
            d.rect('64D8D7/075A7A/031833', 0, sea, 1080, 1920 - sea)
            d.rect('539594', 0, 0, 1080, 1920, k=4, a=0.08)
            with d.group(542, 734 + 19 * sin(u * 2.32), s=1.46, r=0.127 * sin(2 * u)):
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
            pts = [(j * 24, sea + 13 * sin(0.32 * j - u * 3) + 4 * cos(j + u)) for j in range(46)]
            d.shape('298CAD/0C4D74/021B31', *pts, (1080, 1920), (0, 1920), a=0.68)
            d.line('D6FFFF', 7, *pts)
            for i in range(44):
                d.line('9FEAE0', 4, ((i * 328 + 27 * u) % 1270 - 182, sea + i * 37 % 826 + 11 * sin(i + 2 * u)), ((i * 328 + 27 * u) % 1270 - 74, sea + i * 37 % 826 + 9 * sin(i + 2 * u)), a=0.25)
