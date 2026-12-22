from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('06132C/104258/04142C', 0, 0, 1080, 1920)
        d.oval('209CAD', 756, 891, 817, 694, k=3, a=0.46)
        d.rect('3B789C', 0, 0, 1080, 1920, k=4, a=0.125)
        f = ease(u, 5.72, 7.06)
        flight = ease(u, 7, 12.63)
        t = ease(u, 3.03, 7.02)
        yy = 793 - 103 * t - 29 * ease(u, 15.5, 19.66)
        d.shape('6FCDE1/1D80A4/061A3C', (208, 1146), (150, yy + 40), (330, yy - 50, 484, yy + 55, 677, yy), (866, yy - 56, 939, yy + 3, 956, yy + 68), (1005, 1124), (1080, 1920), (0, 1920), (0, 1166))
        d.line('72E1FB', 23, (150, yy + 40), (330, yy - 50, 484, yy + 55, 677, yy), (866, yy - 56, 939, yy + 3, 956, yy + 68))
        d.line('F0FCFE', 7, (150, yy + 35), (330, yy - 55, 484, yy + 50, 677, yy - 5), (866, yy - 61, 939, yy - 2, 956, yy + 63))
        neck = 42 * (1 - f) + 3
        dy = yy - 170 - 267 * flight
        if f < 0.999:
            d.shape('A5F5FF/3894C3', (489, yy + 15), (540 - neck, yy - 54), (540 - neck, dy + 74), (540 + neck, dy + 74), (540 + neck, yy - 54), (591, yy + 15))
        with d.group(540 + 60 * flight, dy, s=1.68):
            d.oval('E6FFFF/6598BB/062948', 0, 0, 61)
            d.oval('104463/178DB2/C2FAF4', 1, 0, 56)
            d.oval('080F39', 0, 0, 51, 24, a=0.5)
            d.line('F3FFFD', 6, (-49, -11), (-45, -34, -27, -47, -12, -47))
            d.line('F3FFFD', 4, (44, 24), (31, 46, 10, 46))
            d.oval('FFFFFF', 22, -32, 8, 4)
        for j in range(20):
            d.line('FFDD70', 7, (54 * j, 690), (54 * j + 32, 690), a=ease(u, 9.72, 11.92))
