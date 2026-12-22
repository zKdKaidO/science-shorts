from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    place = ease(u, 0.1, 1.72)
    t = ease(u, 5.71, 8.83)
    x = 710 + 194 * t
    with vector_layer(img) as d:
        d.rect('081127/21334A/102239', 0, 0, 1080, 1920)
        d.oval('A07958', 303, 984, 738, 912, k=3, a=0.7)
        d.rect('A46C4A/603826/271E21', 0, 1212, 1080, 708)
        for n in range(24):
            y = 1250 + n * 27
            d.line('332427', 2 + n % 3, (0, y), (354, y - 32, 785, y + 24, 1080, y - 9), a=0.2)
        d.oval('E9A34B', 429, 1269, 649, 147, k=3, a=0.51)
        d.shape('FFDC93', (297, 812), (x, 615), (x, 1203), (294, 1006), a=0.15)
        with d.group(148, 957):
            d.oval('181A26', 63, 282, 164, 18, a=0.66)
            d.oval('4E686F/111E31', 7, 264, 129, 29)
            d.oval('829AA1/28364B', 7, 254, 118, 21)
            d.line('121F2C', 34, (0, 251), (-44, 51), (-15, -191), (42, -171))
            d.line('6B899B', 11, (-5, 245), (-49, 51), (-21, -192), (42, -174))
            d.oval('A4B4B6/1C293B', -44, 51, 31)
            d.shape('30888C/125468/062532', (-28, -61), (11, -186), (70, -195), (146, -146), (146, 42), (56, 48), (-14, 23))
            d.oval('FFB25A/FFC171', 145, -51, 49, 105)
            d.oval('FFFBE3', 154, -51, 39, 97)
            d.oval('FFE992', 168, -51, 159, k=3, a=0.64)
        with d.group(x, 907):
            d.oval('150E13', 11, 343, 133, 21, a=0.58)
            d.shape('F6EAD7/DFD3BC', (-114, -238), (103, -345), (103, 244), (-114, 348))
            for n in range(20):
                f = n / 20
                r = 118 + 49 * t - (59 + 95 * t) * f
                d.oval('151522', -17, 0, r * 0.43, r, a=0.113 * place)
            d.oval('221D26', -17, 0, 23 - 17 * t, 59 - 46 * t, a=0.84 * place)
        with d.group(477, 907 - 748 * (1 - place)):
            d.oval('251A26', 4, 309, 78, 11)
            d.line('454352', 18, (0, 51), (0, 296))
            d.line('CABFA0', 6, (-6, 51), (-6, 296))
            d.oval('D09C54/814B20', 0, 0, 41, 82)
            d.oval('FFE69D/BB7635/704022', -7, 0, 40, 82, k=1)
            d.oval('F6BB62/955326', -7, 0, 31, 68)
            for n in range(13):
                y = -54 + n * 9
                d.line('FFDB91', 2, (30 - 0.004 * y * y, y), (38 - 0.004 * y * y, y - 2))
            d.shape('FFE6A4/C2803B', (-9, -47), (-25, -8), (-9, 28), (7, -8))
        d.oval('091525', 514, 439, 904, 408, k=3, a=0.77)
