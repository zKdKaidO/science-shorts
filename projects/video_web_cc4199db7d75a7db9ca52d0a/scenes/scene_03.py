from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
        d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
        d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
        for j in range(11):
            d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
        if u < 12.51:
            d.oval('020B12', 539, 1422, 449, 114, k=3)
            d.rect('AAB8BD/475662/152333', 155, 961, 770, 452)
            d.oval('F3F1E5/667481/20323E', 540, 961, 385, 102)
            d.rect('243743/0A1121', 216, 1125, 642, 231)
            d.rect('8EE8CF/45B99B', 250, 1158, 574, 162)
            d.rect('B0B7B5/677475', 231, 886, 618, 113)
            d.oval('E9E2C5/646E7D', 540, 994, 309, 51)
            d.oval('F7F3DA/798994', 540, 885, 309, 75)
            d.oval('8FA1AD/DBE0DB', 540, 885, 287, 62)
            d.line('E9F1E3', 8, (312, 885), (432, 832, 636, 822, 767, 880))
            with d.group(540, 843 - 157 * (1 - ease(u, 0.05, 1.58)), s=1.1):
                d.oval('773516', 0, 34, 91, 19, k=3, a=0.87)
                d.shape('FFEE8C/FFBA1F/813211', (-67, 13), (-78, -21, -43, -49, -18, -47), (3, -65, 40, -48, 53, -26), (89, 3, 63, 39, 40, 39), (-24, 60, -57, 34, -67, 13))
                d.shape('BD6715', (-62, 13), (-31, -18), (-5, -6), (42, -23), (49, -17), (10, 14), (-14, 1), (-56, 24))
                d.oval('FFE48C', 29, 17, 21, 10)
                d.oval('FFC33F', -35, 18, 19, 11)
                d.oval('FFE687', -35, -19, 20, 14)
                d.oval('FFFED5', -41, -25, 10, 7)
                d.oval('FFF5AC', -6, -38, 12, 6)
                d.line('FFE38A', 4, (6, -13), (26, -39, 51, -24))
            d.oval('FFDE83', 515, 821, 108, k=3, a=0.53 + 0.38 * sin(2 * u))
        else:
            with d.group(541, 1052, s=1.52 + 1.28 * ease(u, 15.35, 18.93), r=0.05 * u - 0.71):
                d.rect('122D24', -322, -244, 646, 501)
                d.rect('42866A/196150/134139', -322, -246, 646, 488)
                for j in range(27):
                    x = -276 + j * 21
                    y = 64 - 48 * (j % 4)
                    d.line('8EB671', 3, (x, 210), (x, y), (x + 31, y - 34), (x + 31, -196), a=0.74)
                    d.oval('DBCC9D', x + 31, -196, 5)
                for j in range(4):
                    x = 296 * (1 if j % 2 else -1)
                    y = 217 * (1 if j < 2 else -1)
                    d.oval('D9CC8A', x, y, 13)
                    d.oval('152129', x, y, 8)
                for j in range(6):
                    x = -237 + j % 3 * 164
                    y = -142 + 157 * (j // 3)
                    with d.group(x, y):
                        for i in range(9):
                            d.rect('CBCCBA', i * 12, -13, 7, 114)
                        d.rect('11201F', -13, 3, 141, 94)
                        d.rect('394144/1A1E2B', -15, -3, 136, 91)
                        d.oval('707782', 2, 12, 5)
                        d.line('727A75', 5, (32, 23), (95, 23))
                        d.line('727A75', 4, (32, 32), (71, 32))
                for i in range(8):
                    x = 225 + 44 * (i % 2)
                    y = -148 + 73 * (i // 2)
                    d.oval('173234', x, y + 17, 21, 21)
                    d.rect('7E9094/283637', x - 21, y - 7, 42, 28, k=1)
                    d.oval('F6F0D6/A8ADA6', x, y - 7, 21, 16)
                    d.line('666563', 3, (x - 11, y - 16), (x + 12, y + 2))
                for j in range(26):
                    d.rect('E89A38/FFE589/B66C22', -265 + 21 * j, 182, 16, 61)
                    d.rect('FFEDAF', -263 + 21 * j, 184, 3, 58)
                for i in range(6):
                    x = 96 + i * 8
                    d.line('DF8035', 5, (x, 166), (x, 95), (x + 42, 30), (186 + i * 8, 25), (186 + i * 8, -98))
                    z = ease(u, 15.93, 18.25)
                    d.oval('FF884A', x, 104 - 110 * z, 39, k=3, a=0.5 * z)
    if u < 12.44:
        blit(img, text('450 mg' if u > 3.21 else '— — —', BV_XBOLD, 90, (17, 52, 52)), 540, 1234)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_03_090542a06f72.jpg', u, 12.44, 15.799999999999999, credit='Nguồn · tony_duell')
