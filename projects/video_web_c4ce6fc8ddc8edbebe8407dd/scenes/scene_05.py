from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('040D1C/16223A/070B1A', 0, 0, 1080, 1920)
        for j in range(97):
            d.oval('F9F1DB', j * 891 % 1084, j * 193 % 1921, j % 3 + 1, a=0.74 + 0.23 * sin(u + j))
        d.oval('80ADFF', 874, 836, 788, k=3, a=0.26)
        if u < 12.57:
            for side in (-1, 1):
                with d.group(540 + side * 244, 1054):
                    d.oval('495976/C3D6DF/556275', 0, 0, 210)
                    d.oval('101C31', 0, 0, 195)
                    for i in range(12):
                        a = i * pi / 6
                        d.line('AECEE0', 7, (153 * cos(a), 153 * sin(a)), (179 * cos(a), 179 * sin(a)))
                    a = u * 1.52 + side * 0.089
                    d.line('FDE184', 9, (0, 0), (143 * cos(a), 143 * sin(a)))
                    d.line('FAFFEF', 13, (0, 0), (61, -83))
                    d.oval('FFFFFF', 0, 0, 13)
            d.line('FFDC68', 6, (141, 1439), (944, 1439), a=ease(u, 7.29, 8.86))
            d.oval('FFDB68', 141 + 803 * (u * 0.93 % 1), 1439, 16, a=ease(u, 8.1, 8.64))
        else:
            for j in range(4):
                x = 169 + j * 247
                with d.group(x, 827 - 46 * sin(j), s=0.635, r=(j - 1.5) * 0.38):
                    d.line('EBD8B0', 12, (-138, 0), (138, 0))
                    for side in (-1, 1):
                        with d.group(side * 97, 0):
                            d.rect('538CCD/213569', -53, -32, 106, 64)
                            for i in range(5):
                                d.line('9BC4EB', 3, (-52 + i * 26, -32), (-52 + i * 26, 32))
                            d.line('9BC4EB', 3, (-53, 0), (53, 0))
                    d.rect('FFE8A4/BA7529', -38, -49, 76, 96)
                    d.oval('463741', 0, 42, 35, 14)
                    d.oval('FFEEAC', 0, 48, 13, 8)
                f = (u * 0.86 + j * 0.34) % 1
                d.line('68CCCC', 4, (x, 885), (540, 1319), a=0.45)
                d.oval('AFF9F4', x + (540 - x) * f, 885 + 434 * f, 12)
            active = ease(u, 14.62, 16.81)
            with d.group(540, 1322, s=0.52):
                d.rect('A2B0C0/2D344B', -136, -224, 272, 448)
                d.rect('152C45', -123, -211, 246, 420)
                d.rect('315962', -109, -171, 218, 323)
                for k in range(3):
                    d.line('7FAA9D', 14, (-94 + k * 71, 141), (k * 71 - 101, -22), (-67 + 85 * k, -146))
                    d.line('D9CC99', 12, (-105, k * 95 - 100), (110, k * 82 - 77))
                d.oval('E7F5EB', 0, 180, 15)
                d.line('778291', 7, (-32, -191), (32, -191))
                d.oval('FF814D', 11, -6, 24, a=active)
                d.oval('FFF7CC', 11, -6, 9, a=active)
    if 4.47 < u < 12.56:
        for j in range(2):
            blit(img, text(['Giờ gửi', 'Giờ máy thu'][j], BV_XBOLD, 43, (241, 245, 255)), 296 + j * 488, 1329)
    if u > 16.42:
        blit(img, text('x, y, z   và   độ lệch giờ', BV_XBOLD, 52, (254, 224, 146)), 540, 1564)
