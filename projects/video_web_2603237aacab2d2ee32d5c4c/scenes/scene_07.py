from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061632/116887/052744', 0, 0, 1080, 1920)
        d.oval('14BCA9', 343, 935, 758, 841, k=3, a=0.62)
        for j in range(136):
            wx = (j * 409 + 22 * u + 16 * sin(j + u)) % 1288 - 100
            wy = j * 167 % 1920 + 9 * cos(j + u)
            d.line('97F5E8', 2 + j % 5, (wx, wy), (wx + 29, wy - 8, wx + 35 + j % 65, wy + 2), a=0.13 + 0.08 * sin(j + u * 2))
        d.rect('24A6AC', 0, 0, 1080, 1920, k=4, a=0.12)
        if 6.66 < u < 13.35:
            with d.group(261, 838, s=0.64, r=0.27):
                palm = [(224 * cos(i * tau / 29) * (1 + 0.086 * sin(i * 4)), 136 * sin(i * tau / 29) * (1 + 0.143 * cos(i * 5))) for i in range(29)]
                for m in range(4):
                    with d.group(0, 0, s=1.48 - 0.19 * m):
                        d.shape(['388D95', '5DD3C3', 'FFEDA8', '205E46'][m], *palm)
                for j in range(55):
                    d.oval('8CAB57/266848', 173 * sqrt(j / 56) * cos(2.4 * j), 89 * sqrt(j / 56) * sin(2.4 * j), 27 + j % 14, 24)
            d.line('E5FBF2', 4, (422, 976), (783, 1336))
            for i in range(18):
                d.oval('FFF0B0', 422 + 361 * i / 17, 976 + 360 * i / 17, 7)
            d.shape('937D68/263B4D', (686, 1462), (814, 1335), (834, 1352), (861, 1336), (981, 1462))
            d.oval('FF9554', 840, 1349, 48, 19, k=3)
            for i in range(49):
                d.oval('E7C694', 261 + 168 * cos(0.26 + i * 0.047), 834 + 107 * sin(0.26 + i * 0.047) + 6 * sin(u + i), 9 + i % 4, 6)
        else:
            g = ease(u, 3.07, 5.63) * (1 - ease(u, 14.76, D))
            for j in range(137):
                t = sqrt(j / 137)
                x = 540 + 695 * t * cos(j * 2.4) * (1 - 0.42 * g) - 64 * sin(u * 0.72)
                y = 1074 + 652 * t * sin(j * 2.4) * (1 - 0.62 * g) + 27 * cos(u + 4 * j) - 53 * cos(u * 0.71)
                size = 24 + j % 21
                if u > 13:
                    size *= 1 - 0.86 * ease(u, 14.31, D)
                d.oval('06334C', x + 6, y + 13, size, size * 0.67)
                d.oval('F4DEC5/AA8976', x, y, size, size * 0.67)
                d.oval('806858', x + size * 0.32, y, size * 0.18, size * 0.11)
    if 6.66 < u < 13.35:
        blit(img, text('Manus', BV_XBOLD, 48, (255, 249, 210)), 255, 815)
        if u > 8.72:
            blit(img, text('≈ 125 km', BV_XBOLD, 58, (255, 243, 198)), 770, 1068)
