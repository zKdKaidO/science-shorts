from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        if u < 10.58:
            sky = 1032
            cloud = ease(u, 0.43, 3.12)
            flow = 0.87
            fill = ease(u, 2.2, 10.4)
            d.rect('113661/338CA1/F4B36E', 0, 0, 1080, 1390)
            d.oval('FFEA9B', 773, sky - 178, 104)
            d.oval('FFCC66', 773, sky - 178, 398, k=3, a=0.7)
            for i in range(3):
                d.shape(['B66944', 'BD794E', '865846'][i], (0, sky + 39 * i), (101, sky + 27 * i), (152, sky - 36 + 58 * i), (355, sky - 24 + 57 * i), (425, sky + 37 + 28 * i), (753, sky + 11 + 51 * i), (987, sky - 26 + 40 * i), (1080, sky + 42 + 35 * i), (1080, 1920), (0, 1920))
            d.rect('E3985A/8D5640/4C3334', 0, sky + 105, 1080, 1815 - sky)
            d.rect('5C4250', 0, 0, 1080, 1920, k=4, a=0.12)
            with d.group(1417 - 669 * cloud, sky - 162):
                d.oval('BACCD5/638097', 0, 17, 268, 68)
                d.oval('CDDFE5/718B9F', -98, -18, 117, 88)
                d.oval('DEEAE7/6C8697', 41, -41, 133, 116)
                d.oval('C1D6E1/718795', 158, 1, 101, 60)
            d.rect('0A1D41', 0, 0, 1080, 1920, a=0.29 * cloud)
            d.line('475C6B', 52, (124, sky + 291), (124, sky + 130), (507, sky + 130), (731, sky + 130))
            d.line('99DCDE', 26, (124, sky + 291), (124, sky + 130), (507, sky + 130), (731, sky + 130))
            d.rect('AD6544/694141', 35, sky + 196, 188, 142)
            d.oval('D9B589', 127, sky + 193, 105, 33)
            d.oval('256884', 127, sky + 194, 89, 21)
            with d.group(331, sky - 34, s=0.89):
                d.rect('25344A', -36, -19, 72, 211)
                d.rect('46454D', -132, 172, 264, 18)
                d.shape('E5EFEC', (-194, -153), (194, -153), (267, 116), (-267, 116))
                for row in range(5):
                    y = -143 + row * 51
                    w = 183 + row * 14
                    for i in range(7):
                        a = 2 * i / 7 - 1
                        b = 2 * (i + 1) / 7 - 1
                        d.shape('346B97/192A66', (a * w + 2, y), (b * w - 2, y), (b * (w + 12) - 2, y + 47), (a * (w + 12) + 2, y + 47))
                        d.line('87ACC9', 2, (a * w + 6, y + 23), (b * w - 4, y + 23))
                d.shape('DFEAF5', (-173, -143), (-59, -143), (204, 106), (64, 106), a=0.13)
            d.rect('425769/182C44', 369, sky + 101, 274, 249)
            d.rect('B2D8D3/426483', 387, sky + 121, 238, 207)
            for j in range(8):
                d.rect('185570', 408 + 26 * j, sky + 166, 19, 122)
                d.rect('84FBFD', 408 + 26 * j, sky + 166, 19, 122, a=0.33 + 0.32 * sin(u * 2 + 2 * j))
            with d.group(893, sky + 342, s=1):
                d.line('233C4A', 50, (-162, 46), (-162, -228), (-162, -264, -122, -264), (-26, -264), (0, -264, 0, -211))
                d.line('BED6D8', 33, (-162, 46), (-162, -228), (-162, -264, -122, -264), (-26, -264), (0, -264, 0, -211))
                d.rect('658891/D2E0E1/495B61', -36, -231, 72, 54, k=1)
                d.rect('615C55', -219, 45, 341, 26)
                d.rect('B4EFFE', -82, -121, 164, 168, a=0.19)
                if flow > 0.01:
                    d.line('6BD7FD', 26 * flow, (0, -180), (0, 36 - 146 * fill))
                    d.line('C4F6FF', 6 * flow, (-5, -180), (-5, 36 - 146 * fill))
                d.rect('56CAEC/137591', -70, 42 - 148 * fill, 140, 1 + 148 * fill)
                d.line('E9F9F8', 8, (-83, -121), (-70, 43), (70, 43), (83, -121))
                d.line('E9F9F8', 4, (-58, -108), (-51, 11))
                d.line('F2E08D', 7, (26, -93), (81, -93))
            d.line('FFEE73', 7, (300, sky + 92), (300, sky + 219), (369, sky + 219), a=1 - 0.8 * cloud)
            for i in range(5):
                d.rect('FFE675' if 1 - 0.83 * cloud > i * 0.2 else '536575', 437 + i * 37, sky + 75, 24, 21)
            for j in range(6):
                d.oval('FFCB80', 859 + 38 * (j % 3), 1368 - 37 * (j // 3), 8, a=ease(u, 6 + j * 0.62, 6.6 + j * 0.62))
        else:
            d.rect('08162A/10415A/061726', 0, 0, 1080, 1920)
            d.oval('56B1B3', 828, 728, 645, 636, k=3, a=0.28)
            d.rect('769B9B', 0, 0, 1080, 1920, k=4, a=0.14)
            for j in range(11):
                d.line('73CBD3', 2, (0, 691 + j * 121), (1080, 721 + j * 121), a=0.085)
            for j in range(3):
                x = 228 + 310 * j
                on = j != 2 or u < 13.64
                d.rect('2A6772/174259', x - 122, 803, 244, 249)
                d.rect('7AE5A3' if on else 'F3715D', x - 104, 829, 208, 34)
                d.oval('FBC581', x, 932, 27, a=1 if on else 0)
                d.rect('8FCCEA', x - 50, 965, 100, 68, a=1 if on else 0)
                d.rect('DACBB2', x - 135, 1033, 270, 38)
                for i in range(5):
                    y = 1134 + 86 * i + 33 * (1 - ease(u, 13.4, 15.7)) if not on else 1140 + (i * 86 - 49 * u) % 427
                    d.oval('F6AA6E', x, y, 32)
                    d.oval('874E3D', x, y + 7, 27, 19)
                    d.rect('FFE399', x + 36, y - 22, 29, 21)
                if not on:
                    d.line('FFE8DB', 13, (x - 46, 910), (x + 46, 1000))
                    d.line('FFE8DB', 13, (x + 46, 910), (x - 46, 1000))
