from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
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
        active = ease(u, 8.88, 10.52)
        with d.group(525, 1097, s=0.942):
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
        for j in (0, 1):
            for k in range(4):
                t = (u * 0.84 + 0.25 * k) % 1
                x = 323 + 397 * j
                d.oval('6FE5FF' if j else 'FFBF70', x + (421 - x) * t, 731 + 211 * t, 10, a=active)
        d.oval('83FFBA', 426, 952, 95, k=3, a=active * (0.45 + 0.3 * sin(u * 3)))
    if 9.58 < u < 13.84:
        for i in range(2):
            blit(img, text(['GPS', 'Galileo'][i], BV_XBOLD, 49, (231, 249, 255)), 312 + i * 407, 671)
    if u > 5.43:
        blit(img, text('LuGRE', BV_XBOLD, 55, (255, 243, 201)), 540, 1396)
    if 15.86 < u < 19.32:
        blit(img, text('≈ 362 000 km', BV_XBOLD, 56, (240, 249, 255)), 540, 1494)
