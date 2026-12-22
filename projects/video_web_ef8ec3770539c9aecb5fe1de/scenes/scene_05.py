from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    pan = ease(u, 9.57, 10.25)
    top = ease(u, 4.47, 5.62)
    yy = 1058 - 299 * pan
    zoom = 2.9 - 1.9 * ease(u, 10.36, 13.18)
    with vector_layer(img) as d:
        d.rect('030B18/11192A/090E19', 0, 0, 1080, 1920)
        d.oval('274568', 81, 700, 788, 979, k=3, a=0.58)
        for n in range(88):
            x = (n * 391 + 71) % 1085
            y = (n * 83 + 291) % 1841
            d.oval('C5DBF2', x, y, 1 + n % 3, a=0.31 + 0.22 * sin(x + 0.3 * u))
        d.oval('BFC7CF/5F6476/272635', 540, 1990, 1320, 1010)
        d.oval('A3A1A3/333547/101420', 540, 2012, 1320, 1010)
        for n in range(68):
            x = (n * 337 + 851) % 1155 - 34
            y = 1040 + n * 211 % 756 + 0.00034 * (x - 540) * (x - 540)
            r = 13 + 45 * (0.5 + 0.5 * sin(n * 4)) ** 3
            d.oval('DCE1E4/555769', x, y, r, 0.46 * r, a=0.61)
            d.oval('313247/A4A4A2', x, y + 2, r * 0.89, r * 0.39, a=0.87)
        d.rect('010819', 0, 0, 1080, 1920, a=0.83)
        sx = 244 + 124 * u
        sy = 734 - 140 * top
        with d.group(sx, sy, s=0.94, r=0.07):
            for side in [-1, 1]:
                d.rect('CEB78D/867867', min(side * 103, 0), -9, 103, 18)
                with d.group(side * 155, 0, r=0.04 * side):
                    d.rect('6E9DC5/EEFAFE/597897', -97, -66, 194, 132)
                    for n in range(7):
                        for m in range(4):
                            d.rect('4486AB/244377/0D1845', -93 + 27 * n, -62 + 32 * m, 24, 28)
                    d.line('D3E2FC', 3, (-96, -63), (96, -63))
            d.shape('8D6327/FFE8A2/956127', (-69, -60), (-41, -85), (70, -66), (70, 53), (27, 77), (-67, 63))
            d.rect('F6DA8F/B37526/FFE18C', -66, -58, 95, 119, k=1)
            for n in range(6):
                d.line('FFF0BE', 3, (-60, -46 + n * 17), (23, -45 + n * 17), a=0.42)
            d.line('B6CAE7', 11, (-38, -60), (-71, -119))
            with d.group(-73, -117, r=-0.52):
                d.oval('7C859E/F9FAFF', 0, 0, 60, 29)
                d.oval('283552/AABBCE', 0, -9, 60, 19)
                d.line('F4EEDD', 4, (0, -9), (0, -47))
                d.oval('FCDA95', 0, -47, 9)
            d.rect('31384E/D9E3F0/445774', -25, 51, 51, 51, k=1)
            d.oval('C7D7EF', 0, 101, 29, 9)
            d.oval('14335C', 0, 102, 24, 6)
        for n in range(6):
            t = (u * 0.92 + n / 6) % 1
            y = 1203 - 379 * t
            x = 502 + (sx - 502) * t
            d.line('FFAC6E', 7, (x - 132 * (1 - t), y), (x - 28 * (1 - t), y - 51 * (1 - t), x + 30 * (1 - t), y - 51 * (1 - t), x + 132 * (1 - t), y), a=0.78 * sin(pi * t))
        if u > 1.41 and u < 4.47:
            d.rect('07152C', 321, 1293, 402, 107)
        if top > 0:
            d.rect('0F1527/453143/191729', 0, 0, 1080, 1920, a=top)
            d.rect('8C8189', 0, 0, 1080, 1920, k=4, a=0.46 * top)
            for n in range(73):
                x = (n * 139 + 28) % 1096
                y = (n * 473 + 713) % 1920
                r = 11 + 24 * sin(n) * sin(n)
                d.oval('907780/2F263E', x, y, r, r * 0.94, a=0.52 * top)
                d.oval('291E31/785D6C', x - 2, y + 3, 0.9 * r, 0.82 * r, a=0.71 * top)
        with d.group(519, yy, s=zoom * top + 0.001):
            for n in range(27):
                a = tau * n / 27
                dist = 215 + 11 * sin(n * 28)
                d.oval('156EE7', cos(a) * dist, sin(a) * dist, 159 + 28 * sin(n * 13), 136 + 24 * sin(n * 12), k=3, a=0.67)
            d.oval('007AFE/1467D6', 0, 0, 292, 278, k=3, a=0.96)
            d.oval('3EDAFF', -28, 18, 264, 257, k=3, a=0.75)
            for n in range(23):
                a = tau * n / 23
                d.oval('90DFFF', cos(a) * (131 + 74 * sin(22 * n)), sin(a) * (131 + 74 * sin(22 * n)), 32 + 21 * sin(n), k=3, a=0.23)
            d.oval('F7F1D1', 0, 0, 12.8)
            d.oval('0F2443/849DBE', 0, 0, 10)
        d.oval('070F20', 515, 421 + 931 * pan, 963, 441, k=3, a=0.91)
        if u > 7 and u < 10.19:
            d.rect('081A32', 149, 665, 744, 155, a=0.92)
        if u > 13.12:
            h = 368 * ease(u, 13.12, 15.24)
            for side in [-1, 1]:
                x = 519 + side * h
                d.line('FFF6CA', 7, (x, yy - 57), (x, yy + 57))
                d.line('FFF6CA', 4, (x, yy), (519 + side * 16, yy))
            if u > 15.39:
                d.rect('0B1D36', 338, 860, 362, 103, a=0.9)
    if u > 1.41 and u < 4.47:
        blit(img, text('Diviner', BV_XBOLD, 53, (246, 223, 174)), 519, 1346)
    if u > 7 and u < 10.19:
        blit(img, text('Đêm lạnh hơn ≈ 9 °C', BV_XBOLD, 56, (148, 230, 255)), 519, 713)
        blit(img, text('so với vùng bên cạnh', BV_XBOLD, 38, (241, 249, 255)), 519, 776)
    if u > 15.39:
        blit(img, text('≈ 6,4 km', BV_XBOLD, 55, (255, 225, 154)), 519, 910)
