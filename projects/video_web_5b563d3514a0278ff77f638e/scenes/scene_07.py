from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('100E25/211943/090D20', 0, 0, 1080, 1920)
        d.oval('384C99', 391, 799, 879, 800, k=3, a=0.55)
        d.rect('594868', 0, 0, 1080, 1920, k=4, a=0.12)
        ox = 520
        oy = 1109
        allon = 0
        shift = ease(u, 6.06, 7.99)
        power = 0.81 + 0.18 * sin(u * 5)
        d.oval('4AF888', 541, 674, 213, 98, k=3)
        d.oval('AEFFBB', 541, 674, 78, 19)
        d.shape('7AFF95', (471, 673), (610, 673), (918, 910), (152, 910), a=0.1)
        for j in range(47):
            row = j // 8
            xx = (j % 8 - 3.5) * 103 + 47 * (row % 2)
            yy = (row - 2.5) * 94
            ch = 0 if j % 13 == 0 else 1 if j * 7 % 15 < 6 else 2
            col = ['7BA0FF', '5ADCB2', 'FF977D'][ch]
            with d.group(ox + xx, oy + yy):
                d.oval('100E20', 0, 4, 52)
                d.oval(col, 0, 0, 46, a=0.76)
                d.oval('111432', 0, 0, 35)
                if ch == 1:
                    d.line('80F7D0', 6, (-16, 14), (-16, -13), (0, 6), (16, -13), (16, 14))
                elif ch == 2:
                    d.line('FFB396', 6, (-9, -14), (-9, 14), (13, 14))
                else:
                    d.line('92C4FF', 6, (13, -12), (-21, -21, -14, -1, 0, 0), (21, 1, 13, 24, -12, 12))
            if ch == 1 or allon:
                light = 1 if ch == 1 or allon == 2 else 0.51
                nx = ox + xx + shift * 103 * (1 - 2 * (j % 2))
                ny = oy + yy
                if j % 8 == 0 or j % 8 == 7:
                    nx = ox + xx + shift * (1 - 2 * (j % 2)) * 103
                d.oval('A2FFC1', nx, ny, 61, k=3, a=light * power)
                d.oval('FFFFFF', nx, ny, 12, a=power * light)
        d.oval('4BEE73', 540, 1496, 267, 88, k=3, a=ease(u, 14.24, 15.04))
