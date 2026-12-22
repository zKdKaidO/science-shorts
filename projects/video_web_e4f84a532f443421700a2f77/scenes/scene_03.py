from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 7.26:
            with d.group(540, 1054, s=0.84 + 0.19 * ease(u, 1.67, 5)):
                d.rect('2C6278/112640', -409, -287, 818, 574)
                for i in range(10):
                    x = -379 + i * 77
                    d.rect('4DADB9/145676', x, -234, 62, 468, k=1)
                    for j in range(4):
                        d.oval('AAE5E2', x + 31, -188 + (j * 115 + 54 * u) % 373, 11)
                d.rect('E3E3CE/407089', -411 - 851 * ease(u, 1.53, 4.02), -285, 822, 574)
        else:
            g = ease(u, 14.02, 18.3)
            d.rect('26738F/103A5E', 158, 745, 764, 621)
            for sgn in (-1, 1):
                x = 540 - 422 * sgn
                d.rect('DB784F' if sgn > 0 else '42C9E8', x - 24, 729, 48, 656)
                with d.group(x, 663):
                    sz = 39
                    d.oval('11213C', 0, 5, sz + 4)
                    d.oval('FFD780/D77443' if sgn > 0 else 'A1F8FE/2799C6', 0, 0, sz)
                    d.line('0B2543', 6, (-sz * 0.6, 0), (sz * 0.6, 0))
                    if sgn > 0:
                        d.line('0B2543', 6, (0, -sz * 0.6), (0, sz * 0.6))
                for j in range(7):
                    with d.group(540 + sgn * (85 + 46 * sin(4 * j) + 241 * g), 818 + 75 * j + 12 * sgn + 14 * sin(u + j)):
                        sz = 26
                        d.oval('11213C', 0, 5, sz + 4)
                        d.oval('FFD780/D77443' if sgn > 0 else 'A1F8FE/2799C6', 0, 0, sz)
                        d.line('0B2543', 6, (-sz * 0.6, 0), (sz * 0.6, 0))
                        if sgn > 0:
                            d.line('0B2543', 6, (0, -sz * 0.6), (0, sz * 0.6))
