from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        go = ease(t, 0.21, 0.407)
        change = ease(t, 0.47, 0.632)
        press = ease(t, 0.669, 0.842)
        for b in range(2):
            with d.group(287 + b * 448 + 229 * go - 1400 * b * go, 1015 + 122 * go + 1260 * change, s=0.86 + 0.54 * go):
                d.rect('444f68/131b30', -209, -179, 420, 390)
                d.rect('657e92/162d4b', -186, -160, 372, 359)
                d.oval('839db1', 0, -22, 171, 165)
                d.oval('4d708c/effaff/50708c', 0, -36, 164, 160, k=1)
                d.line('ffffff', 12, (-148, -73), (-127, -152, -44, -182))
                for j in range(4):
                    d.oval('f7deaa', (-190, 190)[j % 2], (-164, 193)[j // 2], 8)
                d.line('ffd372', 4, (-169, -226), (169, -226), a=go)
                for j in (-1, 1):
                    d.line('ffd372', 5, (169 * j, -210), (169 * j, -245), a=go)
        with d.group(510, 1150 - 1540 * (1 - change)):
            d.rect('1d3551/0b162f', -423, 69, 846, 247)
            for j in range(17):
                x = j * 48 - 384
                raiseby = press * 85 * max(0, 1 - abs(j - 8) / 4)
                d.rect('798da6/243552', x - 20, 189, 40, 100, k=1)
                d.rect('fac97a/844529', x - 11, -raiseby, 22, 200 + raiseby, k=1)
                d.rect('fff4c6', x - 20, -raiseby, 40, 14)
            d.line('d9faff', 22, *[(j * 48 - 384, -85 * press * max(0, 1 - abs(j - 8) / 4) - 11) for j in range(17)])
            for j in range(3):
                x = -144 + j * 144
                d.line('80e7ff', 7, (x - 132, -458), (x, -21 - press * (85 - abs(x) * 0.445)), (x + 129 + 153 * (j - 1) * press, -458))
                d.oval('a2f3ff', x + 129 + 153 * (j - 1) * press, -458, 32, k=3)
    if 0.314 < t < 0.485:
        blit(img, text('5 cm', BV_XBOLD, 54, (255, 228, 148)), 510, 699)
    if 0.635 < t < 0.821:
        blit(img, text('Hơn 1.600 điểm chỉnh', BV_XBOLD, 52, (255, 224, 150)), 504, 1524)
