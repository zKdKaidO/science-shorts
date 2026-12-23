from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        go = ease(t, 0.158, 0.32)
        with d.group(808 - 177 * go, 316 + 104 * go, s=0.47 + 0.28 * go):
            d.oval('7ba5ff', 0, 0, 475, 459, k=3, a=0.83)
            d.oval('b5d7ff', 0, 0, 248, 217, k=3)
            for a in range(4):
                with d.group(r=a * pi / 4):
                    d.oval('c7f1ff', 0, 0, 267, 6, k=3, a=0.63)
            d.oval('fff8dc', 0, 0, 89, k=3)
            d.oval('ffffff', 0, 0, 32)
        with d.group(451, 745, r=-0.71 + 0.042 * sin(0.6 * u), s=0.928 - 0.19 * go + 0.155 * ease(t, 0.65, 0.916)):
            for b in (-1, 1):
                with d.group(0, 0, s=1, sy=b):
                    d.rect('586379', -261, 35, 159, 350)
                    d.rect('264872', -249, 102, 137, 274)
                    for j in range(7):
                        d.line('7696bb', 4, (-250, 102 + j * 42), (-115, 102 + j * 42))
                    d.line('8c99b7', 5, (-181, 101), (-181, 371))
            d.shape('b0bace/455372/1c273e', (-320, -93), (-204, -154), (43, -107), (43, 121), (-204, 145), (-320, 91))
            d.rect('a9683b/ffd589/925a2b', -291, -71, 191, 159, k=1)
            for j in range(4):
                d.line('7e4e27', 4, (-287 + j * 47, -66), (-245 + j * 47, 83))
            d.rect('b9d4eb/637494/263956', -92, -138, 347, 276)
            for j in range(5):
                d.rect('cfdef3', -82 + j * 71, -134, 7, 265, a=0.53)
            d.oval('cbdbf6', 255, 0, 66, 139)
            d.oval('090f28', 260, 0, 58, 125)
            d.oval('255191', 268, 6, 39, 108, k=2)
            d.oval('030b25', 274, 6, 33, 99)
            d.line('f8f6e8', 11, (-295, 35), (-363, 102))
            d.shape('f0f0d9/a1b7d0', (-415, 41), (-454, 226, -292, 165), (-415, 41))
            d.rect('717f98', -164, 138, 22, 76)
            d.oval('d5dfed', -153, 217, 57, 27)
    if 0.265 < t < 0.68:
        blit(img, text('Beta Carinae', BV_XBOLD, 47, (209, 229, 255)), 281, 322)
