from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        hold = ease(t, 0.21, 0.44)
        toward = ease(t, 0.035, 0.395)
        off = ease(t, 0.5, 0.826)
        d.rect('273a58/0b1327/223250', 49, 784, 950, 581)
        d.rect('08172c', 61, 807, 928, 534)
        d.oval('66a3bf', 319, 1060, 48, 248, a=0.7)
        d.oval('c4fcff', 313, 1060, 26, 231, a=0.6)
        d.line('f2ffff', 6, (305, 889), (282, 1047, 300, 1188))
        d.rect('7e8896/2c4359', 932, 833, 42, 475, k=1)
        for j in range(14):
            d.rect('141d36', 932, 840 + j * 32, 42, 3)
        d.oval('80bacd', 786, 1023, 19, 286, a=0.72)
        for b in range(2):
            yy = 1063 - 133 * b
            f = off if b else toward
            dest = 932 if b or hold < 0.92 else 647
            for j in range(5):
                yc = 908 + 75 * j
                c = 'ffb24f' if b else 'adf4ff'
                y2 = yy + (yy - yc) * 128 / 339
                if b or dest == 932:
                    d.line(c, 4, (52, yc + 103 * b), (319, yc), (658, yy), (786, y2), (932, yy), a=0.26 + 0.66 * f if b == 0 or off > 0 else 0)
                else:
                    d.line(c, 4, (52, yc), (319, yc), (646, yy), a=0.92)
                x = 56 + f * (dest - 56)
                y = yc + 103 * b * (319 - x) / 263 if x < 319 else yc + (yy - yc) * (x - 319) / 339
                if x > 786:
                    y = y2 + (yy - y2) * (x - 786) / 146
                d.oval(c, x, y, 20, k=3, a=1 if f > 0 else 0)
        d.rect('e0ddc4/787678/232435', 636, 1365 - 365 * hold, 42, 125, k=1)
        d.line('c7bfad', 5, (658, 1420 - 312 * hold), (658, 1443))
        d.oval('fff7db', 638, 1063, 43, k=3, a=hold)
        d.oval('ffb75f', 930, 930, 59, k=3, a=off)
        d.line('c2e0ee', 3, (649, 1112), (535, 1355), (535, 1385), a=hold)
    if t > 0.345:
        blit(img, text('Mặt nạ', BV_XBOLD, 50, (245, 238, 197)), 535, 1433)
