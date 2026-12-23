from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        phase = max(0, min(2.994, (u - 8.38) / 2.394))
        step = floor(phase)
        z = phase - step
        zoom = 1 + 9 * ease(z, 0.41, 0.997)
        for j in range(2):
            with d.group(510, 1048, s=zoom * (0.1 if j else 1.0), anchor=(-36 + 36 * j, -36 + 36 * j)):
                d.rect('102447', -363, -363, 726, 726)
                for m in range(11):
                    v = m * 72 - 360
                    d.line('83a7ce', 2.6 if j == 0 else 3.6, (-360, v), (360, v))
                    d.line('83a7ce', 2.6 if j == 0 else 3.6, (v, -360), (v, 360))
                d.rect('ffbd63', -72, -72, 72, 72, a=0.56 + 0.3 * sin(5 * u) if j else 0.91)
                d.line('ffe190', 5, (-72, -72), (0, -72), (0, 0), (-72, 0), (-72, -72))
            if j == 0:
                d.oval('ffbd5e', 503, 1047, 163, 146, k=3, a=0.35)
        d.rect('061429', 0, 1407, 1080, 535)
        d.rect('061429', 0, 0, 1080, 652)
    if u > 8.44:
        blit(img, text(['1 / 100', '1 / 10.000', '1 / 1.000.000'][step] if u < 15.26 else '< 1 / 1.000.000', BV_XBOLD, 64, (255, 224, 162)), 504, 1461)
    tu_lieu.clip(img, Path(__file__).resolve().parents[1] / 'build/clip_story_07', u, 0.4, 8.4, credit='Nguồn · NASA, JPL, Caltech/IPAC, STS', fade=0.)
