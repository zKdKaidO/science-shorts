from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    pan = ease(u, 12.35, 13.1)
    night = ease(u, 16.59, 18.68)
    y1 = 459 + 239 * pan
    x1 = -290 + 1647 * ease(u, 0.04, 4.88)
    if u > 4.88:
        x1 = -290 + 1647 * ease(u, 4.88, 8.28)
    sy = 568 + (x1 - 526) * (x1 - 526) * 0.00029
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
        if u > 5.65:
            with d.group(525, 1106, s=ease(u, 5.65, 6.34)):
                for n in range(33):
                    angle = 2.4 * n
                    d.line('FBF3D3', 7, (525 - 525, 0), ((122 + 54 * sin(n)) * cos(angle), 39 * sin(angle)), a=0.6)
                d.oval('FFF8E3/B3B3BB', 0, 0, 63, 21)
                d.oval('313240/9B9EA5', 0, 0, 54, 16)
        if u < 8.28 and x1 > -102 and (x1 < 1190):
            d.shape('92DFFF', (x1, sy + 75), (438, 1108), (623, 1108), a=0.17)
            d.oval('BAEBFF', 529, 1107, 125, 34, k=3, a=0.83)
        with d.group(x1, sy, s=0.82, r=0.00038 * (x1 - 526)):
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
        d.oval('0C1323', 515, 1340 - 908 * pan, 893, 460, k=3, a=0.89)
        if u > 7.79 and u < 16.55:
            g = 634 * ease(u, 8.18, 10.57)
            d.rect('547190', 202, y1, 634, 6)
            d.rect('FADC8A', 202, y1 - 3, g, 12)
            for xx in [202, 202 + g]:
                d.oval('FADC8A', xx, y1 + 3, 14)
                d.oval('FFE07F', xx, y1, 68, k=3, a=0.49)
        d.rect('040B17', 0, 0, 1080, 1920, a=0.9 * night)
    if u > 8.27 and u < 16.55:
        blit(img, text('Khoảng xảy ra va chạm', BV_XBOLD, 48, (241, 243, 247)), 519, y1 - 96)
        blit(img, text('11.04.2024', BV_XBOLD, 41, (255, 224, 148)), 237, y1 + 79)
        if u > 10.45:
            blit(img, text('22.05.2024', BV_XBOLD, 41, (255, 224, 148)), 792, y1 + 79)
