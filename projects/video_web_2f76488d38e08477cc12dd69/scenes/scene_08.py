from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('050E23/10344A/041527', 0, 0, 1080, 1920)
        d.oval('1784A0', 846, 871, 860, 827, k=3, a=0.41)
        for j in range(62):
            wx = (541 * j + 23 * u + 51 * sin(j * 121)) % 1382 - 152
            wy = (317 * j + 59 * sin(j * 37)) % 1920
            d.line('689CAA', 3, (wx, wy), (wx + 38, wy - 12, wx + 123, wy + 9), a=0.16 + 0.067 * sin(u * 2 + j))
        d.rect('7992A4', 0, 0, 1080, 1920, k=4, a=0.1)
        a = ease(u, 4.24, 9.54)
        g = ease(u, 12.96, 18.76)
        with d.group(514 + 326 * g, 1063 - 196 * g, r=0.1 + 0.21 * g, s=1.71 - 1.02 * a):
            shore = [(-409, -85), (-336, -113), (-313, -168), (-241, -160), (-203, -204), (-54, -239), (92, -292), (179, -326), (187, -234), (264, -190), (283, -114), (361, -93), (412, -6), (391, 26), (348, 45), (317, 127), (244, 193), (258, 241), (200, 293), (135, 254), (-7, 211), (-68, 167), (-198, 132), (-221, 159), (-285, 124), (-343, 104), (-391, 12)]
            with d.group(2, 30):
                d.shape('377394/0D3B5E', *shore)
            d.shape('FFFDF7/C2DDED/69AFBC', *shore)
            with d.group(0, 0, s=0.89):
                d.shape('6AAFD2/1589A7/176F95', *shore)
            for j in range(12):
                px = -194 + 35 * j + 8 * sin(6.8 * j)
                py = -17 - 0.215 * px
                width = 149 - 63 * (px / 196) ** 2 + 17 * sin(2.71 * j)
                d.line('EFF6F4', 4 + j * 13 % 12, (px - width * 0.62, py - width * 0.86), (px + 5, py + 3, px + width * 0.61, py + width * 0.84), a=0.22 + 0.45 * cos(j * 2.68) ** 2)
            for j in range(79):
                d.oval('EEFCFC', 231 * sqrt(j / 79) * cos(2.4 * j), 104 * sqrt(j / 79) * sin(2.4 * j), 2 + j % 7, 3 + j % 4, a=0.42)
            d.line('EFF9FA', 9, *shore, shore[0])
        if u > 10.12:
            with d.group(514, 1063, s=0.88):
                for sg in (-1, 1):
                    d.line('FFD473', 6, (sg * 46, 0), (sg * 89, 0))
                    d.line('FFD473', 6, (0, sg * 46), (0, sg * 89))
                d.oval('FFD176', 0, 0, 12)
                d.line('FFD473', 4, *[(43 * cos(j * pi / 28), 43 * sin(j * pi / 28)) for j in range(57)])
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'build/production/local/plate08.png', u, 0.25, 4.9, credit='Nguồn · NASA JSC · ISS074-E-8943', fade=0.)
