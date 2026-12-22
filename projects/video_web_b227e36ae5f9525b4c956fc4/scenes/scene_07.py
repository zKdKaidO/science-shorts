from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('06132C/104258/04142C', 0, 0, 1080, 1920)
        d.oval('209CAD', 756, 891, 817, 694, k=3, a=0.46)
        d.rect('3B789C', 0, 0, 1080, 1920, k=4, a=0.125)
        water = 1249
        g = ease(u, 0.25, 4.45)
        rad = 295 + 47 * g
        wall = 215 + 146 * g
        hole = 205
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
        for j in range(27):
            d.line('FFDA73', 6, (40 * j, 1034), (24 + 40 * j, 1034))
        for sg in (-1, 1):
            with d.group(540 + sg * (335 + 92 * g), 932 - 194 * g, s=0.48):
                d.oval('E6FFFF/6598BB/062948', 0, 0, 61)
                d.oval('104463/178DB2/C2FAF4', 1, 0, 56)
                d.oval('080F39', 0, 0, 51, 24, a=0.5)
                d.line('F3FFFD', 6, (-49, -11), (-45, -34, -27, -47, -12, -47))
                d.line('F3FFFD', 4, (44, 24), (31, 46, 10, 46))
                d.oval('FFFFFF', 22, -32, 8, 4)
        if u > 7.61:
            d.rect('071126/0D3554/06162F', 0, 0, 1080, 1920)
            tall = 1 - ease(u, 15.56, 17.91)
            bottom = 1196 + 419 * tall
            d.rect('2589AB/0B5177', 119, 1165, 842, bottom - 1165)
            d.line('A8EAF3', 12, (110, 1011), (110, bottom), (970, bottom), (970, 1011))
            d.line('71DEFE', 7, (118, 1165), (961, 1165))
            with d.group(540, 884, s=1.18):
                d.oval('E6FFFF/6598BB/062948', 0, 0, 61)
                d.oval('104463/178DB2/C2FAF4', 1, 0, 56)
                d.oval('080F39', 0, 0, 51, 24, a=0.5)
                d.line('F3FFFD', 6, (-49, -11), (-45, -34, -27, -47, -12, -47))
                d.line('F3FFFD', 4, (44, 24), (31, 46, 10, 46))
                d.oval('FFFFFF', 22, -32, 8, 4)
            d.line('FFDD87', 4, (465, 967), (465, 997), (615, 997), (615, 967))
    if 9.89 < u < 15.66:
        blit(img, text('≈ 5 mm', BV_XBOLD, 50, (255, 230, 148)), 540, 1062)
