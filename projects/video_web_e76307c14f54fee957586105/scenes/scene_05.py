from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    pan = ease(u, 11.21, 12.28)
    yy = 999 - 245 * pan
    z = ease(u, 11.6, 13.38)
    with vector_layer(img) as d:
        d.rect('020A18/14233B/04091B', 0, 0, 1080, 1920)
        d.oval('22486A', 790, 706, 713, 1101, k=3, a=0.47)
        for n in range(71):
            d.oval('D0E3F4', n * 367 % 1091, n * 229 % 1914, 1 + n % 3, a=0.43 + 0.18 * cos(n + u * 0.75))
        if z < 1:
            with d.group(-240 - 989 * z, yy):
                d.oval('FEE997/FFAA28', 378, 0, 55, 228)
                d.oval('FED153', 378, 0, 337, 564, k=3)
                d.oval('CBB691/73543B', 717, 0, 34, 124, k=1)
                d.oval('0C1420', 723, 0, 31, 122)
                d.rect('CFE7FF/576477', 1056, -165, 16, 330)
                d.shape('040615', (717, -124), (1056, -20), (1056, 20), (717, 124))
                for sign in [-1, 1]:
                    t = ease(u, 0.22 + 1.37 * (sign + 1), 4.97 + 1.03 * (sign + 1))
                    d.line('FFE2A2', 6, (378, 228 * sign), (378 + t * 678, sign * (228 - t * 208)))
                    d.oval('FFECBF', 378 + t * 678, sign * (228 - t * 208), 8)
                    d.line('EEE3A9', 3, (717, 124 * sign), (1056, 476 * sign), a=0.32 * ease(u, 6.89, 7.86))
                if u > 7.48:
                    d.oval('FFC884', 1056, 0, 23, 21, k=3)
                    d.line('FFEEC2', 5, (1052, -20), (1052, 20))
        if z > 0:
            with d.group(519 + 832 * (1 - z), yy):
                d.oval('8393A8/1A2942', 0, 0, 309)
                d.oval('020916', 0, 0, 222)
                d.oval('355477/050914/2C526A', 0, 0, 139)
                d.oval('8CC2DA', -41, -33, 81, 60, k=3, a=0.31)
                for n in range(18):
                    a = tau * n / 18
                    d.oval('E9EBEE/152138', 271 * cos(a), 271 * sin(a), 13)
                d.line('FFE098', 5, (-222, 0), (222, 0))
                for side in [-1, 1]:
                    d.line('FFE098', 8, (side * 222, -47), (side * 222, 47))
                if u > 14.12 and u < 16.29:
                    d.oval('F3E5C9', 0, 0, 224, a=0.72)
                    d.oval('030C17', 0, 0, 206)
                    d.oval('E3D6AB', 252, 0, 55, 85)
                    d.oval('071425', 254, 0, 34, 58)
                    d.line('FFE098', 5, (-222, 0), (222, 0))
        d.oval('071528', 520, 442 + 902 * pan, 886, 335, k=3, a=0.9)
    if u > 12.92:
        blit(img, text('≈ 8 cm', BV_XBOLD, 55, (255, 225, 158)), 519, yy + 97)
