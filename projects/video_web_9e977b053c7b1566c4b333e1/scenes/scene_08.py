from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('050d20/0b1b3c/030b19', 0, 0, 1080, 1920)
        d.oval('2b4181', 144, 791, 760, 802, k=3, a=0.77)
        d.oval('412a58', 1107, 1238, 754, 826, k=3, a=0.55)
        for j in range(29):
            a = (j * 271 + 129) % 1080
            h = (131 * j + 43) % 1950
            d.oval('f2eeff', a, h, 1.5 + j % 3, a=0.49 + 0.31 * sin(1.2 * u + j))
        a = ease(t, 0.085, 0.232)
        if t < 0.23:
            cover = ease(t, 0, 0.092)
            flare = 1 - cover
            with d.group(-a * 1260, 0):
                d.rect('111b36/060d1d', 0, 1168, 1080, 752)
                for b in (-1, 1):
                    with d.group(540, 0, s=b, sy=1):
                        d.shape('607483', (423, 1190), (475, 1190), (975, 1920), (804, 1920), a=0.52)
                        d.rect('070d17', 238, 1058, 176, 317)
                        d.oval('1c68a0', 271, 1380, 149, 413, k=3, a=0.37)
                        d.shape('123c58/3e5076/132442', (0, 685), (132, 680, 220, 676, 265, 718), (367, 926), (447, 976, 476, 1101, 415, 1284), (0, 1301))
                        d.shape('122744/020817', (0, 711), (133, 702, 192, 706, 239, 733), (317, 895), (0, 879))
                        d.line('a9cbe8', 5, (4, 691), (123, 686, 211, 682, 253, 721), (343, 919), a=0.61)
                        d.shape('2c5678/10273c', (320, 903), (356, 844, 465, 843, 421, 911), (350, 925))
                        d.line('33acdf', 10, (0, 966), (142, 966, 193, 987, 344, 924))
                        d.shape('152f52/060b19', (0, 1092), (123, 1094), (194, 1250), (0, 1253))
                        for j in range(5):
                            d.line('34506a', 8, (0, 1110 + j * 29), (112 + 11 * j, 1110 + j * 29))
                        d.line('628faf', 5, (0, 1273), (184, 1273, 293, 1270, 401, 1224))
                        with d.group(278, 1043):
                            d.shape('b7d8ec/7399bd', (-116, -21), (64, -79, 127, -78, 112, 3), (79, 94, -93, 81, -116, -21))
                            d.shape('2f5c88/10172a', (-104, -12), (55, -68, 119, -69, 103, 2), (69, 74, -87, 79, -104, -12))
                            d.oval('809ebd', 0, 3, 50)
                            d.oval('10243c', 0, 3, 45)
                            d.oval('d9efff', 0, 3, 31)
                            for j in range(4):
                                d.oval('bfedff', 55 + j * 12, -27, 4, 7)
                d.oval('ffb448', 423, 1015, 12)
                d.oval('ffe3a3', 421, 1014, 6)
                d.oval('a9edff', 818, 1047, 71, 65, k=3, a=0.38)
                d.oval('cfecff', 263, 1044, 451, 405, k=3, a=flare)
                d.oval('ffffff', 263, 1044, 332, 320, k=3, a=flare)
                d.oval('ffffff', 263, 1044, 487, 95, k=3, a=flare)
                d.oval('ffffff', 263, 1044, 16, 345, k=3, a=0.78 * flare)
                d.oval('ffffff', 263, 1044, 83, k=3, a=flare)
                with d.group(249, 1857 - 818 * cover, r=-0.078):
                    d.rect('cb8d5c/673c34', -21, 28, 43, 664, k=1)
                    d.rect('292f41/0d1828', -118, -142, 237, 286)
                    d.line('778997', 5, (-116, 142), (-116, -142), (118, -142), (118, 135))
                    d.line('71899c', 6, (-97, 132), (74, 132), a=0.46)
        with d.group(1887 - 1375 * a, 1073, s=1.08 - 0.2 * ease(t, 0.56, 0.912)):
            d.oval('152e55/1d456e/0e2948', 0, 0, 414, k=2)
            d.oval('101b38/050717/040919', 0, 0, 405, k=2)
            for j in range(17):
                z = j * 2.39
                r = 105 + 16 * j
                d.oval('d5d9ff', r * cos(z), r * sin(z), 44, 28, k=3, a=0.24 + 0.18 * sin(1.3 * u + j))
            d.oval('4b6d99', 0, 0, 103, k=3)
            d.oval('040616', 0, 0, 62)
            d.line('697da4', 4, *[(64 * cos(j * tau / 48), 64 * sin(j * tau / 48)) for j in range(49)])
            for b in (-1, 1):
                d.line('ffdb84', 5, *[(301 * cos(0.4 + j * 0.052 * ease(t, 0.615, 0.88)), b * 301 * sin(0.4 + j * 0.052 * ease(t, 0.615, 0.88))) for j in range(46)], a=ease(t, 0.59, 0.655))
                d.line('ffdf97', 3, *[(202 * cos(0.4 + j * 0.052 * ease(t, 0.615, 0.88)), b * 202 * sin(0.4 + j * 0.052 * ease(t, 0.615, 0.88))) for j in range(46)], a=ease(t, 0.59, 0.655))
