from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        d.rect('935139/34232E', 0, 1208, 1080, 712)
        d.rect('C98457', 0, 1208, 1080, 15)
        with d.group(279, 1295, s=0.94):
            d.oval('181324', 0, 153, 225, 45, a=0.73)
            d.shape('F5F3DF/9AAAC5/334064', (-208, 0), (-175, 144, -99, 165, 0, 165), (122, 166, 177, 123, 208, 0))
            d.oval('EBEBD5', 0, 0, 211, 69)
            d.oval('CD7532/AA4928', 0, 5, 189, 54)
            for j in range(10):
                d.line('FCE3A4', 6, (-157 + j * 25, 6), (j * 23 - 174, -75, j * 27 - 101, 92, j * 28 - 97, 7))
            for j in range(16):
                d.oval('66B13C', 137 * cos(j * 2.4), 34 * sin(j * 3.15), 13, 8)
            for j in range(3):
                x = -81 + j * 86
                d.line('FFF6CF', 9, (x, -48), (x + 66 * sin(u + j), -122, x - 73, -147, x + 15 * sin(u), -207), a=0.44)
            d.line('B27D46', 14, (130, 18), (253, -221))
            d.line('E4BE7F', 12, (132, 24), (290, -194))
        active = ease(u, 15.26, 16.23)
        with d.group(823, 1201, r=0.06):
            d.rect('A2B0C0/2D344B', -136, -224, 272, 448)
            d.rect('152C45', -123, -211, 246, 420)
            d.rect('315962', -109, -171, 218, 323)
            for k in range(3):
                d.line('7FAA9D', 14, (-94 + k * 71, 141), (k * 71 - 101, -22), (-67 + 85 * k, -146))
                d.line('D9CC99', 12, (-105, k * 95 - 100), (110, k * 82 - 77))
            d.oval('E7F5EB', 0, 180, 15)
            d.line('778291', 7, (-32, -191), (32, -191))
            d.oval('FF814D', 11, -6, 24, a=active)
            d.oval('FFF7CC', 11, -6, 9, a=active)
        if u < 8.72:
            for j in range(9):
                d.rect('E28545' if j % 2 else 'FFE5A6', 120 * j, 611, 120, 114)
                d.oval('A83327' if j % 2 else 'F9C993', 120 * j + 60, 722, 60, 52)
        else:
            with d.group(492, 701, r=-0.36, s=1.04):
                d.line('EBD8B0', 12, (-138, 0), (138, 0))
                for side in (-1, 1):
                    with d.group(side * 97, 0):
                        d.rect('538CCD/213569', -53, -32, 106, 64)
                        for i in range(5):
                            d.line('9BC4EB', 3, (-52 + i * 26, -32), (-52 + i * 26, 32))
                        d.line('9BC4EB', 3, (-53, 0), (53, 0))
                d.rect('FFE8A4/BA7529', -38, -49, 76, 96)
                d.oval('463741', 0, 42, 35, 14)
                d.oval('FFEEAC', 0, 48, 13, 8)
            for i in range(3):
                f = ((u - 8.72) * 0.44 + i / 3) % 1
                d.oval('FFD76C', 502 + 288 * f, 755 + 213 * f, 12, 10, a=ease(u, 9.34, 10.64))
            d.line('FFE3A0', 3, (515, 763), (776, 966), a=0.42)
    if 10.61 < u < 15.23:
        blit(img, text('Vị trí  +  Giờ gửi', BV_XBOLD, 46, (255, 235, 193)), 334, 872)
