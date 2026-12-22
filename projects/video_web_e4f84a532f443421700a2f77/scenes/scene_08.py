from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        sky = 709
        day = ease(u, 3.63, 6.16) * (1 - ease(u, 11.04, 13.64))
        cloud = 0
        d.rect('113661/338CA1/F4B36E', 0, 0, 1080, 1390)
        d.oval('FFEA9B', 773, sky - 178, 104, a=day)
        d.oval('FFCC66', 773, sky - 178, 398, k=3, a=0.7 * day)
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
        d.rect('0D1538', 0, 0, 1080, 1920, a=0.88 * (1 - day))
        d.oval('E9E3BC', 827, 308, 91, a=1 - day)
        for i in range(37):
            d.oval('C7DAE2', i * 277 % 1080, 34 + i * 193 % 536, i % 3 + 2, a=1 - day)
        amount = 0.14 + 0.76 * ease(u, 6.29, 11.6) - 0.29 * ease(u, 12.62, 17.14)
        flow = ease(u, 12.56, 13.59) * (1 - ease(u, 16.99, 17.56))
        fill = 0.05 + 0.85 * ease(u, 12.96, 17.36)
        d.line('587586', 40, (396, 830), (648, 830), (648, 772), (694, 772))
        d.line('597287', 51, (-20, 263), (263, 263), (326, 263, 326, 326), (326, 374))
        d.line('AFD5D6', 26, (-20, 263), (263, 263), (326, 263, 326, 326), (326, 374))
        d.rect('4A727B/B1DCDF/5C8691', 288, 334, 76, 53, k=1)
        with d.group(326, 703, s=0.99):
            d.oval('142536', 0, 281, 251, 49)
            d.rect('5E7F84/DCF6EF/446D78', -216, -227, 432, 479, k=1)
            d.oval('5F8799', 0, 245, 216, 45)
            d.rect('287092/6FC9D1/145C73', -211, 244 - 475 * amount, 422, 1 + amount * 475, k=1)
            d.oval('72D8E2/207997', 0, 244 - 475 * amount, 211, 43)
            d.oval('EDF9F0/6A9196', 0, -228, 216, 52)
            d.oval('133D50', 0, -231, 89, 27)
            if day > 0.1:
                d.line('70CFF4', 23, (0, -324), (0, -231), a=day)
                d.line('DAF4FB', 5, (-5, -324), (-5, -231), a=day)
            for j in range(8):
                d.line('DAF1DB', 6, (73, 199 - 53 * j), (162 if j % 2 else 128, 199 - 53 * j))
        with d.group(895, 1062, s=1.21):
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
