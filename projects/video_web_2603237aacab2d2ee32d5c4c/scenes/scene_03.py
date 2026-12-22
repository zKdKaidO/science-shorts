from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061632/116887/052744', 0, 0, 1080, 1920)
        d.oval('14BCA9', 343, 935, 758, 841, k=3, a=0.62)
        for j in range(136):
            wx = (j * 409 + 22 * u + 16 * sin(j + u)) % 1288 - 100
            wy = j * 167 % 1920 + 9 * cos(j + u)
            d.line('97F5E8', 2 + j % 5, (wx, wy), (wx + 29, wy - 8, wx + 35 + j % 65, wy + 2), a=0.13 + 0.08 * sin(j + u * 2))
        d.rect('24A6AC', 0, 0, 1080, 1920, k=4, a=0.12)
        g = ease(u, 9.94, 11.7)
        pan = ease(u, 12, D)
        for k in range(3):
            for j in range(76):
                t = j / 75
                x = 1150 + 576 * pan - (1200 + 470 * g) * t + 45 * sin(j * 5.2)
                y = 768 + 202 * k + 321 * t + 98 * sin(t * 6 + k * 0.45 + 0.17 * u) - 82 * pan
                d.oval('EFDCB2/B3957C', x, y + 19 * sin(j * 17 + k), 8 + j % 18, 4 + j % 9, a=0.48 + 0.42 * ease(u, 0.76, 3.5))
                d.oval('FFEBC2', x + 27, y + 32 * cos(j * 17), 7, 4)
        with d.group(275 + 1324 * pan, 846 - 74 * pan, r=-0.45, s=1.19):
            palm = [(224 * cos(i * tau / 29) * (1 + 0.086 * sin(i * 4)), 136 * sin(i * tau / 29) * (1 + 0.143 * cos(i * 5))) for i in range(29)]
            for m in range(4):
                with d.group(0, 0, s=1.48 - 0.19 * m):
                    d.shape(['388D95', '5DD3C3', 'FFEDA8', '205E46'][m], *palm)
            for j in range(55):
                d.oval('8CAB57/266848', 173 * sqrt(j / 56) * cos(2.4 * j), 89 * sqrt(j / 56) * sin(2.4 * j), 27 + j % 14, 24)
        with d.group(881 + 1203 * pan, 1398 - 543 * pan, r=0.66, s=0.63):
            palm = [(224 * cos(i * tau / 29) * (1 + 0.086 * sin(i * 4)), 136 * sin(i * tau / 29) * (1 + 0.143 * cos(i * 5))) for i in range(29)]
            for m in range(4):
                with d.group(0, 0, s=1.48 - 0.19 * m):
                    d.shape(['388D95', '5DD3C3', 'FFEDA8', '205E46'][m], *palm)
            for j in range(55):
                d.oval('8CAB57/266848', 173 * sqrt(j / 56) * cos(2.4 * j), 89 * sqrt(j / 56) * sin(2.4 * j), 27 + j % 14, 24)
    if 1 < u < 6:
        blit(img, text('Papua New Guinea', BV_XBOLD, 48, (255, 246, 207)), 513, 1555)
