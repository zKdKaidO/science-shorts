from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        d.shape('C0BBBC/656377/292D41', (0, 1182), (271, 1091, 629, 1116, 1080, 1176), (1080, 1920), (0, 1920))
        for j in range(22):
            x = (102 + 387 * j + 152 * sin(j * 3.55)) % 1080
            y = 1212 + (j * 531 + 172 * cos(j * 1.86)) % 759
            size = (33 + 24 * cos(j * 15.3) + j % 11) * (y - 666) / 799
            d.oval('B2ADB0', x, y, size + 5, size * 0.29)
            d.oval('34384A/747078', x - 3, y - 3, size, size * 0.25)
        d.rect('87828E', 0, 0, 1080, 1920, k=4, a=0.106)
        active = ease(u, 2.41, 3.46)
        with d.group(547, 1046, s=1.06):
            d.oval('100E20', 0, 246, 317, 34)
            for side in (-1, 1):
                d.line('A49B84', 22, (side * 126, 4), (side * 259, 239))
                d.line('D2D1B7', 15, (side * 54, 132), (side * 208, 152))
                d.oval('897758/403E46', side * 257, 239, 70, 19)
            d.shape('6B7587/222B39', (-67, 108), (-92, 199), (92, 199), (67, 108))
            d.rect('994F20/FFC84F/995021', -192, -89, 384, 221, k=1)
            for i in range(25):
                xx = i * 179 % 362 - 179
                yy = i * 137 % 182 - 69
                d.shape('FFED9A', (xx, yy), (xx + 9, yy - 18), (xx + 21, yy + 14), a=0.45)
            d.rect('D3D7CF/5F6173', -214, 111, 428, 36)
            d.rect('394873', -201, -121, 402, 43)
            d.line('D6D7CA', 13, (108, -114), (108, -281))
            with d.group(108, -265, r=0.6):
                d.shape('F1E5CE/A8B6CA', (-104, -7), (-85, 89, 87, 89, 104, -7))
                d.line('D2C8BE', 7, (-85, 0), (0, -56), (85, 0))
                d.oval('FFDB83', 0, -51, 14)
            d.rect('363645', -160, -194, 118, 75)
            d.rect('E1D4B4', -148, -180, 97, 36)
            d.oval('81FCBC' if active else '686473', -98, -164, 18)
            d.oval('8AFFB7', -98, -164, 103, k=3, a=0.71 * active)
        with d.group(231, 710, s=0.32):
            d.oval('5ACDE0', 0, 0, 216, k=3, a=0.72)
            d.oval('5DBDD8/266BAA/112954', 0, 0, 155)
            d.shape('ABD398/478863', (-132, -59), (-92, -109), (-58, -116), (-28, -109), (0, -82), (-11, -31), (-43, -26), (-61, 11), (-87, -8), (-104, -48))
            d.shape('C9D27F/358779', (-65, 6), (-32, 2), (18, 29), (10, 59), (-9, 81), (-42, 127), (-49, 91), (-73, 49))
            d.shape('A6D07D/63936D', (59, -103), (91, -96), (131, -54), (143, -4), (112, 5), (74, -12), (94, -32), (51, -54))
            d.oval('DDFBFF', -24, -136, 45, 8)
            for j in range(8):
                y = j * 30 - 103
                x = 41 * sin(j * 5)
                d.line('E2F6F5', 6 + j % 3 * 3, (x - 54, y), (x - 7, y - 36, x + 9, y + 19, x + 71, y - 3), a=0.62)
            d.oval('020D25', 29, 18, 130, 136, k=3, a=0.5)
        if u > 2.06:
            with d.group(563, 1423):
                d.rect('403D52', -237, -115, 474, 230)
                d.rect('092432', -213, -94, 426, 188)
                for j in range(8):
                    d.line('88CCBB', 2, (-187 + j * 55, -84), (-187 + j * 55, 84), a=0.32)
                for j in range(4):
                    d.line('88CCBB', 2, (-191, -65 + j * 44), (194, -65 + j * 44), a=0.32)
                d.oval('8BF8C9', 33, 20, 20, a=active)
                d.oval('71FFCC', 33, 20, 97, k=3, a=active * (0.75 + 0.25 * cos(u * 4)))
