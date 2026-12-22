from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    t = ease(u, 0.06, 7.65)
    outer = 247 + 160 * t
    inner = max(0, 178 - 229 * t)
    with vector_layer(img) as d:
        d.rect('081127/21334A/102239', 0, 0, 1080, 1920)
        d.oval('A07958', 303, 984, 738, 912, k=3, a=0.7)
        d.rect('A46C4A/603826/271E21', 0, 1212, 1080, 708)
        for n in range(24):
            y = 1250 + n * 27
            d.line('332427', 2 + n % 3, (0, y), (354, y - 32, 785, y + 24, 1080, y - 9), a=0.2)
        d.oval('E9A34B', 429, 1269, 649, 147, k=3, a=0.51)
        d.rect('E1D7BE/FAF1DC/D4CABA', 70, 159, 888, 1014, k=1)
        d.rect('AB9783', 70, 159, 888, 1014, k=4, a=0.18)
        for n in range(43):
            r = outer - (outer - inner) * n / 43
            d.oval('0E111D', 514, 654, r, a=0.061 * (1 - 0.81 * t * t))
        if inner > 0:
            d.oval('1F2332', 514, 654, inner, a=0.86 * (1 - t))
        if u < 5.5:
            for side in [-1, 1]:
                x = 514 + side * inner
                d.line('FFF3BF', 5, (x, 615), (x, 693), a=1 - ease(u, 4.4, 5.51))
                d.line('FFF3BF', 3, (x, 654), (514, 654), a=1 - ease(u, 4.4, 5.51))
        d.oval('08111E', 515, 1356, 903, 419, k=3, a=0.92)
