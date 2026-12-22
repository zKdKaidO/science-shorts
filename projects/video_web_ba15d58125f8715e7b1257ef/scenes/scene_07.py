from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    t = u / D
    pan = ease(t, 0.624, 0.699)
    a = ease(t, 0.263, 0.387)
    b = ease(t, 0.474, 0.589)
    with vector_layer(img) as d:
        d.rect('0C1F34/1B4767/0B1C2F', 0, 0, 1080, 1920)
        d.oval('1878A2', 540, 904, 738, 1043, k=3, a=0.46)
        with d.group(0, 337 * (1 - pan)):
            d.rect('263747/0D1D28', 0, 1066, 1080, 133)
            for i in range(2):
                x = 304 + 445 * i
                h = 3 * (57 * a if i == 0 else 161.5 * b)
                y = 1012 - h
                d.oval('030D1B', x, 1069, 188, 25, k=3, a=0.65)
                d.rect('C2DCEC/5C8498/9AC9D4', x - 149, 382, 298, 656, a=0.24, k=1)
                d.oval('98CBD8', x, 1039, 150, 22)
                d.oval('477691', x, 1037, 139, 16)
                if h > 0.2:
                    d.rect('3AC0E2/0C699E', x - 137, y, 274, h)
                    d.oval('168AB8', x, 1012, 137, 15)
                    d.oval('97EAF3/56C6DC', x, y, 137, 14)
                    d.line('C4FEFF', 4, (x - 136, y), (x + 136, y))
                d.line('BDDEEF', 8, (x - 149, 384), (x - 149, 1035), (x - 145, 1074, x + 142, 1074, x + 149, 1035), (x + 149, 384))
                d.oval('C4EDF6', x, 384, 152, 21)
                d.oval('194566', x, 384, 145, 14)
                d.rect('D2F6FD', x - 123, 410, 16, 592, a=0.34)
                for m in range(21):
                    z = 1012 - 30 * m
                    d.line('F5F1D3', 4 if m % 5 == 0 else 2, (x + 138, z), (x + 75 if m % 5 == 0 else x + 107, z), a=0.83)
            if t > 0.707:
                w = ease(t, 0.71, 0.824)
                d.line('FFD67E', 6, (479, 841), (571, 841), a=w)
                d.line('FFD67E', 6, (479, 527.5), (571, 527.5), a=w)
                d.line('FFD67E', 5, (525, 841), (525, 841 - w * 313.5), a=w)
                if t > 0.825:
                    d.line('FFD67E', 6, (510, 552), (525, 529), (540, 552))
                    d.line('FFD67E', 6, (510, 816), (525, 840), (540, 816))
    if t > 0.387:
        blit(img, text('57 ml', BV_XBOLD, 65, (255, 228, 149)), 304, 279 + 378 * (1 - pan))
    if t > 0.596:
        blit(img, text('161,5 ml', BV_XBOLD, 62, (255, 228, 149)), 749, 279 + 378 * (1 - pan))
