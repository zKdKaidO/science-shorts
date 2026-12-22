from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    with vector_layer(img) as d:
        sky = 429
        cloud = ease(u, 1.71, 4.08) * (1 - ease(u, 8.29, 10.88))
        flow = 0.87 - 0.59 * cloud
        fill = 0.05 + 0.37 * ease(u, 0.4, 12.61) + 0.51 * ease(u, 12.61, 19.88)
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
        with d.group(241, 678, s=0.79):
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
        d.line('583E40', 47, (0, 964), (515, 964), (515, 661), (711, 661))
        d.line('5BC9EE', 27 * flow, (0, 964), (515, 964), (515, 661), (711, 661))
        with d.group(515, 961, r=2.7 * u - 2.04 * min(6, max(0, u - 3.36))):
            d.oval('52677B', 0, 0, 127)
            d.oval('112B3E', 0, 0, 108)
            for j in range(5):
                with d.group(0, 0, r=j * tau / 5):
                    d.shape('3B82AD/BAEDEB', (-19, -15), (-31, -53, -62, -88, 7, -97), (58, -62, 22, -43, 16, -18))
            d.oval('F9D287', 0, 0, 24)
        with d.group(878, 962, s=1.15):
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
        for j in range(7):
            d.rect('FEDE79' if j < 7 * flow else '1A3755', 157 + j * 35, 896, 20, 145)
