from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061A2C/12516A/061B34', 0, 0, 1080, 1920)
        d.oval('58D7D5', 370, 842, 890, 828, k=3, a=0.42)
        for i in range(27):
            x = (i * 317 + 18 * sin(u + i)) % 1110
            y = (i * 173 + 110 - 27 * u) % 1930
            d.oval('ACE1DB', x, y, 2 + i % 5, k=3, a=0.29)
        d.rect('76A4B8', 0, 0, 1080, 1920, k=4, a=0.083)
        openmap = ease(u, 1.36, 2.87)
        lab = ease(u, 15.9, 17.9)
        if openmap < 1:
            with d.group(514, 1009, s=1 - 0.4 * openmap):
                d.oval('359EB2/1B608A/052344', 0, 0, 250, k=2)
                d.shape('9FBB79/397D5F', (-197, -130), (-71, -214), (5, -150), (-75, -11), (6, 51), (-31, 111), (-102, 199), (-127, 58), (-213, -35))
                for side in (-1, 1):
                    for i in range(3):
                        w = side * (366 + 99 * i)
                        d.line('FFE798', 4, (0, -232), (w, -533, w, 533, 0, 232), a=0.55)
        if openmap > 0.005:
            with d.group(511, 1063, s=openmap):
                d.rect('104358/247386/115277', -520, -410, 1040, 820)
                d.rect('2D869B/114162', 0, -410, 520, 820)
                for j in range(20):
                    d.line('D9F1EB', 3, *[(-516 + 23 * i, -136 + 4 * sin(i * 0.81 + u * 1.4 + j * 0.19) + j * 19) for i in range(46)], a=0.32 if j == 0 else 0.08)
                for side in (-1, 1):
                    with d.group(253 * side - 154, -136):
                        col = 'FFD86D' if side < 0 else 'FF9E90'
                        sz = (212 if side < 0 else 339) * (0.62 + 0.38 * ease(u, 2.94, 4.7))
                        tilt = (0.36 if side < 0 else 0.93) * ease(u, 5.45, 7.31)
                        d.oval(col, 0, 0, 33, k=3)
                        d.line('EDF1E0', 3, (0, 0), (343, 0), a=0.75)
                        if u > 7.7:
                            d.line(col, 4, *[(89 * cos(tilt * j / 30), 89 * sin(tilt * j / 30)) for j in range(31)])
                        with d.group(r=tilt):
                            d.line(col, 15, (0, 0), (sz - 20, 0))
                            d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                            d.oval('FCF8D7', 0, 0, 11)
                d.rect('00172B', -520, -410, 1040, 820, a=lab)
        if lab > 0.001:
            with d.group(511, 1095, s=0.82 * lab):
                d.oval('031423', 12, 52, 454, 435, a=0.6)
                d.oval('C8F6F3/498294/92C9D2', 0, 0, 451)
                d.oval('17374B', 0, 0, 438)
                d.oval('76BEBF/115A76/082E4A', 0, 0, 424, k=2)
                d.oval('348A9D/2A8296/14657D', -10, -11, 382, k=2)
                for i in range(18):
                    with d.group(0, 0, r=i * 2.4 + u * 0.036):
                        y = 112 + i * 13 + 6 * sin(u * 0.84 + i)
                        d.line('CCFFFF', 3 + i % 6, (-93, y), (-62, y + 17, 0, y - 4, 42, y + 11), (80, y + 22, 121, y - 1), a=0.14)
                for i in range(4):
                    with d.group(0, 0, r=i * 1.57 + 0.31):
                        d.line('DCFFFF', 7, *[(431 * cos(0.012 * j), 431 * sin(0.012 * j)) for j in range(58)], a=0.59)
                with d.group(-122, -112, r=0.36):
                    col = 'FFD86D'
                    sz = 212
                    d.line(col, 15, (0, 0), (sz - 20, 0))
                    d.shape(col, (sz, 0), (sz - 56, -26), (sz - 45, 0), (sz - 56, 26))
                    d.oval('FCF8D7', 0, 0, 11)
