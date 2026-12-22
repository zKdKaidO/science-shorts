from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    night = ease(t, 0.569, 0.758)
    close = ease(t, 0.102, 0.296)
    down = ease(t, 0.473, 0.568)
    take = ease(t, 0.7, 0.88)
    with vector_layer(img) as d:
        d.rect('172F54/CE8057/F7C988', 0, 0, 1080, 1920)
        sy = 626 + 356 * night
        d.oval('FFBD75', 805, sy, 472, 510, k=3, a=0.9)
        d.oval('FFF0B9', 805, sy, 84)
        d.oval('FFFDD2', 805, sy, 58)
        d.shape('7B5459/C57D5D', (0, 796), (211, 730), (284, 669), (332, 699), (473, 618), (518, 679), (580, 709), (650, 782), (820, 875), (1080, 748), (1080, 1280), (0, 1280))
        for n in range(15):
            d.shape('603D47', (228 + n * 24, 778 - 45 * sin(n * 0.267)), (300 + n * 24, 823), (447 + n * 22, 950), (220 + n * 24, 911), a=0.16)
        d.shape('784E4F/462F3D', (0, 763), (110, 837), (158, 858), (202, 920), (367, 946), (391, 974), (691, 929), (787, 842), (843, 854), (998, 703), (1080, 723), (1080, 1156), (0, 1156))
        d.shape('D59F77/A2745B', (1080, 785), (940, 860), (790, 983), (859, 948), (1005, 908), a=0.6)
        d.rect('E6BC8D/C67A50/6F3E34', 0, 1010, 1080, 910)
        for j in range(28):
            v = 1019 + j * j * 0.8
            for n in range(9):
                z = (n * 121 + j * 167) % 1240 - 68
                d.line('F3D7A8', 2 + 0.07 * j, (z - 30, v), (z + 47, v - j * 0.23), (z + 91, v + 4), a=0.32)
        d.rect('07152E/102C49/0D2A49', 0, 0, 1080, 1920, a=0.86 * night)
        for n in range(38):
            d.oval('FFF1D4', (129 * n + 47 * n * n) % 1080, 124 + (57 * n + 82 * n * n) % 576, 1 + n % 3, a=0.75 * night)
        d.shape('C58F60/794739', (126, 1460), (945, 1460), (1222, 1694), (-103, 1694))
        d.rect('644438/342734', 0, 1693, 1080, 238)
        for n in range(12):
            y = 1469 + n * 19
            d.line('FBC084', 2, (148 - n * 12, y), (1004 + n * 12, y + 2), a=0.19)
        d.rect('142034', 0, 1460, 1080, 460, a=0.49 * night)
        d.oval('291827', 557, 1586, 402, 43, k=3, a=0.68)
        d.rect('122B46/0D3846/0C1929', 0, 0, 1080, 1920, a=0.74 * close)
        d.oval('FFF4D5', 503, 269, 77, a=night)
        d.oval('123650', 536, 248, 65, a=night)
        d.oval('0F2237', 518, 410, 678, 249, a=0.52 * (1 - down), k=3)
        with d.group(0, -264 * down):
            for n in range(38):
                x = 47 + (n * 137.54 + u * (15 + 1.21 * (n % 17))) % 979
                y = 613 + n * 175.5 % 681 + 18 * cos(n + u * 1.91)
                if (n % 4 != 1 or take < 0.04) and (take < 0.18 or x < 492 or x > 883):
                    v = ease(t, 0.289, 0.368)
                    d.oval('A5E6FA', x, y, 25, a=0.25 * v, k=3)
                    d.oval('7ED7F2', x, y, 4 + n % 4, a=0.84 * v)
            if t > 0.45:
                with d.group(256, 1077, s=ease(t, 0.535, 0.622) + 0.02):
                    d.oval('081B2C', 0, -197, 141, 338, a=0.95, k=3)
                    d.line('D1EEFF', 62, (0, -446), (0, 0))
                    d.line('344A66', 39, (0, -442), (0, 0))
                    d.oval('DAF0F8', 0, 5, 67)
                    d.oval('E37750', 0, 5, 50)
                    d.line('E37750', 24, (0, -403 + 255 * night), (0, 0))
                    for n in range(10):
                        d.line('F6DD97', 4, (49, -54 - 41 * n), (89 - 16 * (n % 2), -54 - 41 * n))
                    d.oval('FFF1CB', -15, -14, 15, 9, a=0.68)
            with d.group(691 + 657 * (1 - take), 845):
                d.rect('0C161D/121819/162730', -173, -281, 346, 572)
                for row in range(6):
                    for n in range(4):
                        x = n * 84 - 126
                        y = row * 90 - 215
                        d.oval('668496/1B353C/050E18', x, y, 32 + 9 * take)
                        d.oval('AACFDA', x - 8, y - 16, 21, 9, a=0.38, k=3)
                        c = ease(t, 0.72 + (row + n) * 0.014, 0.861 + (row + n) * 0.014)
                        d.oval('77DFF7', x - 268 * (1 - c), y - 106 * (1 - c), 7, a=0.95 * take)
                        d.oval('65EBFF', x, y, 39, 39, a=c * 0.38, k=3)
        d.oval('0A1422', 518, 1350, 628, 243, a=0.61 * down, k=3)
    if t > 0.64:
        blit(img, text('Mát hơn', BV_XBOLD, 43, (255, 222, 154)), 250, 926)
    if t > 0.848:
        blit(img, text('Giữ hơi nước', BV_XBOLD, 45, (138, 224, 253)), 693, 964)
