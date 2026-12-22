from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('08172A/214A5B/081823', 0, 0, 1080, 1920)
        d.oval('64A9B7', 307, 744, 721, 799, k=3, a=0.29)
        for j in range(18):
            d.line('6FA6BA', 1, (0, 80 + 109 * j), (1080, 80 + 109 * j), a=0.14)
        d.rect('426680', 0, 0, 1080, 1920, k=4, a=0.1)
        a = ease(u, 1.61, 2.5)
        b = ease(u, 5.62, 6.49)
        with d.group(208, 971):
            for j in (-1, 1):
                d.oval('EFA35B/8E4737', j * 87, 0, 32)
            glow = max(0, 1 - abs(u - 2.06) * 2) + max(0, 1 - abs(u - 6.21) * 2) + max(0, 1 - abs(u - 14.45) * 2.7)
            d.oval('7DDFFF', 0, 0, 140, k=3, a=0.63 * glow)
            for (size, col) in ((17, '80D8FF'), (6, 'FFFFFF')):
                d.line(col, size, (-63, 0), (-26, -9), (-34, 8), (0, -2), (26, -18), (12, 4), (56, -4), a=glow)
        for j in range(4):
            t = (u - 6.14 - 0.18 * j) * 0.55
            t = max(t, (u - 14.48 - 0.14 * j) * 0.56) if u > 14 else t
            if 0 < t < 1:
                d.line('B2F5FE', 7, *[(209 + 479 * t * cos(h * 0.066), 971 + 472 * t * sin(h * 0.066)) for h in range(-9, 10)], a=0.8)
        d.rect('B7BAD2/515565/172436', 659, 718, 371, 509, k=1)
        d.rect('121E31', 690, 746, 306, 441)
        d.rect('126563/1C3442', 780, 784, 191, 357)
        for j in range(7):
            y = 814 + 47 * j
            d.line('CFB476', 4, (792, y), (828, y), (868, y - 17), (954, y - 17))
            d.oval('FFE3A2', 954, y - 17, 7)
        d.rect('191828', 839, 867, 79, 209)
        for j in range(6):
            d.rect('818C9F', 843, 886 + 31 * j, 70, 6)
        for j in range(17):
            d.oval('131929', 669, 782 + j * 22, 9, 7)
        d.line('89EEFF', 14, (718, 795), (712 + 36 * sin(30 * u) * (ease(u, 7.77, 8.22) - ease(u, 8.8, 9.46)), 968, 718, 1145))
        for j in (0, 1):
            color = 'FFCE74' if not j else '84E6FF'
            y = 1325 + 144 * j
            vis = ease(u, 2.89 + 4.45 * j, 3.5 + 4.45 * j)
            d.line(color, 4, (318, y), (918, y), a=0.53 * vis)
            t = 397 + 197 * j
            v = vis * ease(u, 3.28 + 4.7 * j, 4.03 + 4.7 * j)
            d.line(color, 7, *[(t + i * 4, y + 63 * sin(i * 0.86) * (1 - i / 37) ** 2) for i in range(37)], a=v)
            d.line(color, 3, (t, y - 72), (t, y + 72), a=v)
            d.oval(color, t, y, 123, k=3, a=0.49 * (ease(u, 10.68 + j, 11.21 + j) - ease(u, 12.77 + j, 13.43 + j)))
        d.line('FFC359', 6, (218, 897), (272, 707), (864, 643), (866, 830), a=0.84 * (ease(u, 2.21, 3) - ease(u, 5.1, 5.98) + ease(u, 14.49, 15.2) - ease(u, 16, 16.9)))
    if u > 3.46:
        blit(img, text('Điện từ', BV_XBOLD, 43, (255, 217, 144)), 164, 1325)
    if u > 7.94:
        blit(img, text('Âm thanh', BV_XBOLD, 43, (170, 241, 255)), 164, 1469)
