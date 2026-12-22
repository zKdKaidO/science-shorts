from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        if u < 5.45:
            with d.group(408, 1107, s=1.81):
                d.line('112033', 45, (0, 196), (0, 456))
                d.oval('182736', 0, 453, 198, 32)
                d.line('8B9CA7', 14, (-185, -66), (-185, 264, 185, 264, 185, -66))
                d.oval('A0BDC4/536979/162135', 0, -126, 142, 139, k=1)
                d.rect('A0BDC4/536979/162135', -142, -126, 284, 216, k=1)
                for j in range(17):
                    yy = -242 + j * 16
                    cap = 117 * sqrt(max(0, 1 - (min(0, yy + 126) / 134) ** 2))
                    d.line('132739', 10, (-cap, yy), (0, yy + 13, cap, yy))
                d.oval('132338', 0, 93, 142, 55)
                d.rect('344958/192941/061221', -142, 39, 284, 57, k=1)
                d.rect('EABB79/FFE5AC/BC7737', -142, 33, 284, 13, k=1)
                d.oval('74F7C7', 0, 79, 10)
                for side in (-1, 1):
                    d.oval('7FA3AF/182737', side * 172, -52, 31)
                    d.oval('BCDAE3/375569', side * 172, -52, 18)
            with d.group(666 + 414 * (1 - ease(u, 0.06, 1.11)) + 322 * ease(u, 1.11, 2.63), 699 + 243 * ease(u, 0.13, 1.11) + 463 * ease(u, 1.11, 2.63), r=u * 4.41):
                d.shape('FFD485/BC6D32', (-31, 0), (-15, -27), (25, -21), (32, 12), (-9, 32))
        elif 8.02 <= u < 11.57:
            d.rect('875135/572D2B', 801, 0, 291, 1920)
            d.oval('FFDBA0/6C463A', 932, 1065, 132, 278, k=1)
            d.rect('AF9272/6A4736', 715, 962, 218, 201)
            d.oval('FFF2CC/CA894F/532C27', 776, 1027, 161, 159, k=2)
            d.oval('FFF7C7', 722, 954, 27, 16, a=0.81)
            reach = ease(u, 8.24, 10.66) - ease(u, 10.89, 11.47)
            with d.group(13 + 498 * reach, 1019):
                d.shape('FFD199/E59366', (-732, -49), (-318, -121), (-223, -67), (-30, -62), (51, -59, 46, 51, -31, 56), (-209, 61), (-241, 301, -389, 364, -657, 331))
                d.oval('FFEAC8', -37, -13, 49, 29)
                for j in range(3):
                    d.oval('F9BA89/D88662', -284 - j * 34, 121 + j * 89, 102, 60)
            glow = max(0, 1 - abs(u - 10.77) * 7)
            with d.group(575, 1016):
                d.oval('7DDFFF', 0, 0, 140, k=3, a=0.63 * glow)
                for (size, col) in ((17, '80D8FF'), (6, 'FFFFFF')):
                    d.line(col, size, (-63, 0), (-26, -9), (-34, 8), (0, -2), (26, -18), (12, 4), (56, -4), a=glow)
        elif u < 17.19:
            x = 232 - 126 * ease(u, 5.56, 6.56) + 185 * ease(u, 6.66, 7.96) - 172 * ease(u, 11.71, 12.84) + 176 * ease(u, 13.18, 14.62)
            with d.group(521, 1081):
                d.oval('D18967/923D34', 332, 0, 265, 408)
                d.oval('5DA3B7/173E64', -x, 0, 311, 408)
                for j in range(13):
                    for i in range(7):
                        xx = -x - 162 + i * 61
                        yy = -287 + j * 46
                        d.line('A3DADF', 9, (xx - 25, yy - 24), (xx, yy + 33, xx + 27, yy - 24), a=0.67)
                if u > 11.72:
                    for j in range(5):
                        yy = -199 + 94 * j
                        f = ease(u, 12.23 + 0.12 * j, 13.71 + 0.12 * j)
                        xx = 156 - (156 + x - 252) * f
                        d.oval('245C9F', xx, yy, 32)
                        d.line('FFFFFF', 7, (xx - 15, yy), (xx + 15, yy))
                        d.line('FFF2B3', 8, (134, yy), (183, yy), a=f)
                        d.line('FFF2B3', 8, (159, yy - 23), (159, yy + 23), a=f)
        else:
            dist = 1 - ease(u, 17.2, 18.47) + ease(u, 18.57, 20.24)
            val = ease(u, 18.57, 19.22)
            for side in (-1, 1):
                with d.group(537 + side * (71 + 265 * dist), 1096 - 152 * side * dist, r=side * 0.4 * dist):
                    d.shape('FFD589/9B5132', (-71, 4), (-56, -44), (-18, -61), (31, -53), (68, -11), (54, 45), (-20, 60), (-50, 34))
                    d.shape('C77842', (-71, 4), (-10, 13), (31, -53), (68, -11), (54, 45), (-20, 60))
                    d.line('FFE18D', 5, (-46, -44), (-16, -56), (25, -51))
                    d.line('FFFFFF', 10, (-22, 0), (22, 0), a=val)
                    if side > 0:
                        d.line('FFFFFF', 10, (0, -22), (0, 22), a=val)
