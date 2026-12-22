from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    t = u / D
    swell = ease(t, 0.21, 0.493)
    slide = ease(t, 0.465, 0.64)
    fold = ease(t, 0.619, 0.779)
    match = ease(t, 0.788, 0.943)
    with vector_layer(img) as d:
        d.rect('081223/20384B/0B2739', 0, 0, 1080, 1920)
        d.oval('287399', 888, 730, 830, 932, a=0.31, k=3)
        with d.group(534 - 1220 * slide, 997 - 281 * slide, s=1 + 0.16 * swell):
            d.rect('15242F/061820/385162', -381, -254, 762, 508)
            for j in range(6):
                for n in range(10):
                    x = -337 + n * 75
                    y = -191 + 76 * j
                    a = 2 * cos(u * 1.58 + n * 12 + j)
                    if n < 4:
                        d.oval('466882/193441/090F1D', x, y, 29 + swell * 7)
                        d.oval('91C7E0', x - 6, y - 10, 21, 13, a=0.48, k=3)
                    else:
                        d.oval('1297BD', x, y, 33, 32, a=0.62 * swell, k=3)
                        d.line('70A2BA', 3, (x - 31, y - 29 + a), (x + 25, y - 17), (x + 37, y + 40), (x - 32, y + 32), (x - 31, y - 29 + a))
                        d.oval('B9C8C8', x - 30, y - 29 + a, 5)
                        d.oval('F3C177', x + 17, y - 17, 6)
                        b = ease(t, 0.105 + (n + j) * 0.012, 0.237 + (n + j) * 0.012)
                        d.oval('63E9F9', x + 27 + 136 * (1 - b), y - 9 - 261 * (1 - b), 6, a=0.88)
            d.line('CEDBE0', 4, (-388, 266), (387, 266))
        if slide > 0.001:
            with d.group(539 + 1120 * (1 - slide), 766):
                for n in range(14):
                    x = -378 + n * 54
                    y = 103 * fold * (n % 2) - 56 * fold
                    yy = 103 * fold * ((n + 1) % 2) - 56 * fold
                    col = 'F6CC8A/E8AE5F' if n % 2 == 0 else 'AD5F35/DB9656'
                    d.shape(col, (x, -117 + y), (x + 54, -117 + yy), (x + 37, 151 + yy), (x - 17, 151 + y), a=1 - match)
                    d.line('FFE4A9', 4, (x, -117 + y), (x + 54, -117 + yy), a=1 - match)
                    d.line('D8874A', 3, (x, -117 + y), (x - 17, 151 + y), a=1 - match)
                if match > 0:
                    d.rect('152439/09121F', -386, -195, 772, 434, a=match)
                    for n in range(7):
                        for j in range(4):
                            x = -324 + n * 108
                            y = -141 + j * 103
                            d.oval('7494A1/283E4F/050912', x, y, 51, 51, a=match)
                            d.oval('DBFFFF', x - 14, y - 17, 24, 15, k=3, a=0.58 * match)
                        d.line('F6C779', 5, (x - 54, -145), (x - 54, -215, x + 54, -215, x + 54, -145), a=match)
                d.line('FFF0CE', 5, (-378, 301), (378, 301))
                for x in [-378, 378]:
                    d.line('FFF0CE', 5, (x, 271), (x, 331))
    if 0.139 < t < 0.46:
        blit(img, text('Muối', BV_XBOLD, 43, (248, 197, 121)), 568, 1370)
        blit(img, text('Nước', BV_XBOLD, 43, (123, 223, 244)), 795, 1370)
    if 0.788 < t:
        blit(img, text('Cùng chiều ngang', BV_XBOLD, 44, (255, 233, 199)), 536, 1147)
