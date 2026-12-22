from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        b = ease(u, 4.3, 6.1) * (1 - ease(u, 8, 9.71))
        for side in (1, 0):
            if side == 0 or b > 0.04:
                with d.group(540 + (side * 2 - 1) * 259 * b, 1041 + 12 * sin(u + side), s=(2.06 - 0.86 * b) * (b if side else 1), r=0.1 * sin(0.63 * u)):
                    porous = True
                    bread = side == 1
                    wet = 0
                    if bread:
                        d.rect('B77330', -143, -45, 286, 183)
                        d.oval('D79441', 0, -68, 172, 113)
                        d.rect('FFDB8A', -131, -64, 262, 186)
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
                    if not bread:
                        d.shape('FB6F23', *edge, a=0.87 * (1 - ease(u, 1.86, 4)))
                        for j in range(36):
                            d.oval('801F13', 133 * sqrt(j / 36) * cos(2.4 * j), 91 * sqrt(j / 36) * sin(j * 2.4), 10, a=1 - ease(u, 1.85, 4))
                        if u > 13.35:
                            g = ease(u, 13.35, 15.98)
                            d.oval('FDE4B1/B19875', 0, 0, 146 * g, 112 * g)
                            for j in range(35):
                                hx = 124 * sqrt(j / 35) * cos(j * 2.4)
                                hy = 89 * sqrt(j / 35) * sin(j * 2.4)
                                d.oval('37242D/90684F', hx * g, hy * g, (9 + j % 14) * g + 1, (8 + j % 12) * g + 1)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_05_feb5b3c08753.jpg', u, 9.399999999999999, 13.2, credit='Nguồn · Tim Reckmann from Hamm, Deut')
