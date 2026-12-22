from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('06132C/104258/04142C', 0, 0, 1080, 1920)
        d.oval('209CAD', 756, 891, 817, 694, k=3, a=0.46)
        d.rect('3B789C', 0, 0, 1080, 1920, k=4, a=0.125)
        if u < 15.12:
            with d.group(540, 924):
                d.oval('234B65/071F3B', 0, 0, 286)
                d.oval('071A29/214563', 0, 0, 269)
                for j in range(60):
                    a = j * tau / 60
                    r = 220 if j % 5 == 0 else 241
                    d.line('8FCBCD' if j % 5 else 'FFEFBE', 5, (r * cos(a), r * sin(a)), (253 * cos(a), 253 * sin(a)))
                with d.group(0, 0, r=4 * u if u < 9.46 else 37.84 + 0.33 * int((u - 9.46) * 2.9)):
                    d.line('FFBC69', 11, (0, 32), (0, -224))
                    d.oval('FFE9B4', 0, 0, 17)
            if u > 9.46:
                for j in range(5):
                    x = 162 + j * 188
                    k = int((u - 9.46) * 2.3) % 5
                    d.rect('FFD277' if k == j else '466B82', x - 88, 1320, 176, 202)
                    d.rect('0B263B', x - 82, 1326, 164, 189)
                    d.rect('389ABE/153752', x - 82, 1465, 164, 50)
                    d.oval('D0F9FF/17789E', x, 1357 + 22 * j, 21)
        else:
            water = 1044
            rad = 95 + 194 * ease(u, 15, 19.5)
            wall = 64 * ease(u, 15.2, 19.87)
            hole = 100 + 209 * ease(u, 15.2, 19.87)
            pts = [(12 * i, water + hole * sqrt(max(0, 1 - ((i * 12 - 540) / rad) ** 2))) for i in range(91)]
            d.shape('27789F/0E4E78/01152E', *pts, (1080, 1920), (0, 1920))
            d.line('ACEAFF', 8, *pts)
            for j in range(21):
                x = 41 + j * 579 % 1036
                y = water + 375 + 294 * sin(j * 3.57) - 7 * sin(u + j)
                if y > water + hole + 5:
                    d.oval('80CCEA', x, y, 2 + j % 5, a=0.54)
            for sg in (-1, 1):
                x = 540 + sg * rad
                y = water - wall
                r = sg * wall * 0.149
                if wall > 2:
                    d.shape('B1F4FF/157AA8', (x - 26, water + 13), (x + 26, water + 13), (x + 13, water - wall * 0.49, x + r + 15, y), (x + r - 14, y), (x - 17, water - wall * 0.47, x - 26, water + 13))
                    d.line('FAFFFF', 5, (x - 14, water), (x - 22, water - wall * 0.47, x + r - 9, y))
                    d.oval('E7FFFF/3FABC9', x + r, y, 25, 21)
    if 6.02 < u < 15.12:
        blit(img, text('12 500 hình/giây', BV_XBOLD, 52, (243, 248, 253)), 540, 1258)
