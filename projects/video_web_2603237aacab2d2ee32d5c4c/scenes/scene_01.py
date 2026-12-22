from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('061632/116887/052744', 0, 0, 1080, 1920)
        d.oval('14BCA9', 343, 935, 758, 841, k=3, a=0.62)
        for j in range(136):
            wx = (j * 409 + 22 * u + 16 * sin(j + u)) % 1288 - 100
            wy = j * 167 % 1920 + 9 * cos(j + u)
            d.line('97F5E8', 2 + j % 5, (wx, wy), (wx + 29, wy - 8, wx + 35 + j % 65, wy + 2), a=0.13 + 0.08 * sin(j + u * 2))
        d.rect('24A6AC', 0, 0, 1080, 1920, k=4, a=0.12)
        g = ease(u, 1.42, 4.28) * (1 - ease(u, 6, 7.6))
        for i in range(232):
            xx = 307 + i * 157 % 768 + 21 * sin(64.13 * i)
            yy = 610 + i * 47 % 923 + 37 * cos(i * 27.3)
            ax = xx - 565
            ay = yy - 1060
            if (abs(ax) > 161 or abs(ay) > 327) and (xx > 606 or yy > 888 or yy < 686):
                xx += 1170 * (1 - g) + 7 * sin(u + i)
                yy += 10 * sin(i * 0.35 + u * 2)
                size = 16 + i % 19
                d.oval('092F42', xx + 4, yy + 11, size + 6, size * 0.72)
                d.oval('F9E7C8/948272', xx, yy, size, size * 0.74)
                d.oval('876E5A', xx - 7, yy - 2, size * 0.27, size * 0.21)
        for j in range(20):
            d.rect('BE844F/693E2B', 0, 676 + j * 42, 258, 39)
            for x in (28, 222):
                d.oval('513E34', x, 690 + j * 42, 5)
        for y in (705, 1469):
            d.oval('3B281C', 199, y + 25, 46)
            d.oval('D8AA75/965631', 199, y, 46)
            d.oval('774326', 199, y, 31)
        d.line('F6D5A2', 12, (190, 708), (383, 933, 553, 820))
        with d.group(565 + 8 * sin(u), 1060, r=0.045 * sin(u * 1.7)):
            d.oval('062B40', 14, 33, 147, 301)
            for j in range(3):
                with d.group(0, 0, s=1 - 0.1 * j):
                    d.shape(['D44736', 'FFF4DD', 'BB7A53'][j], (0, -311), (159, -211, 158, 41, 109, 254), (-109, 254), (-158, 41, -159, -211, 0, -311))
            d.rect('EEE4C9', -85, -149, 170, 276)
            d.rect('0D4058/187484', -77, -139, 154, 74)
            d.rect('FF7541/A12920', -91, -38, 182, 158, k=1)
            d.rect('2F3645', -42, 209, 84, 86)
