from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    far = ease(u, 7.21, 10.7)
    yy = 1033 - 314 * ease(u, 10.34, 11.03)
    reach = ease(u, 1.27, 3.15) - ease(u, 5.12, 7.08)
    unfold = ease(u, 2.71, 4.3) - ease(u, 5.23, 6.15)
    tip = 440 + 319 * reach
    with vector_layer(img) as d:
        d.rect('041324/12354A/041727', 0, 0, 1080, 1920)
        d.oval('50AF99', 220, 851, 823, 899, k=3, a=0.36)
        for n in range(28):
            d.oval('6BD4C9', n * 638 % 1193, n * 981 % 1937 + 8 * sin(n + u), 2 + n % 5, a=0.16)
        with d.group(0, yy):
            d.rect('C17E27/F7C453/DE832B', 664 + 547 * far, -402, 523, 820, k=1, a=0.82)
            d.line('FFF1BF', 8, (662 + 547 * far, -406), (671 + 547 * far, -96), (668 + 547 * far, 106), (664 + 547 * far, 419), a=0.82)
            for v in [-1, 1]:
                d.line('A33947', 76, (-15, 0), (tip - 249, 0), (tip - 122, v * 64), (tip, 82 * v))
                d.line('FC9075', 47, (-15, -6), (tip - 249, -6), (tip - 122, v * 58 - 6), (tip, v * 82 - 6))
                for f in range(11):
                    x = tip - 156 + 15 * f
                    y = v * (46 + f * 3)
                    d.line('FFD2A7/DA6456', 13, (x, y), (x + 18, y + v * (38 + 61 * unfold)), (x + 34, y + v * (31 + 96 * unfold)))
                    if u > 4:
                        d.oval('FFCA5B/DE790C', x, y + v * 39, 16, 21, a=ease(u, 4, 5.8))
            if far > 0:
                with d.group(-429 * (1 - far), 0):
                    d.shape('608A8D/152D3D', (-20, -231), (562, -128), (506, -92), (-20, -53))
                    d.shape('142B3C/537F8A', (-20, 68), (554, 107), (-20, 245))
                    d.line('B0CDA8', 5, (15, -216), (540, -127))
                    d.oval('FFCA62', 441, 0, 102, 125, k=3, a=0.67 + 0.29 * sin(u * 3))
                    d.oval('FFEB9F/EE9B1E', 465, -6, 53, 24)
            if u > 11.16:
                go = 116 * ease(u, 11.18, 12.72) * (1 - ease(u, 13.24, 14.74)) + 179 * ease(u, 15.32, 17.95)
                d.line('FFE8BD', 9, (564, 0), (564 + go, 0))
                d.shape('FFE8BD', (589 + go, 0), (552 + go, 21), (552 + go, -21))
        d.oval('071427', 509, 448 + 894 * ease(u, 10.34, 11.03), 816, 362, k=3, a=0.83)
    if u > 13.55:
        blit(img, text('?', BV_XBOLD, 105, (254, 222, 133)), 474, 413)
