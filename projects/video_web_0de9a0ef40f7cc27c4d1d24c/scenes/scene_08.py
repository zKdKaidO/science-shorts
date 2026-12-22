from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        if u < 9.26:
            d.rect('080F26/302348/130F27', 0, 0, 1080, 1920)
            d.oval('22658A', 226, 889, 1141, 811, k=3, a=0.53)
            d.rect('737E99', 0, 0, 1080, 1920, k=4, a=0.12)
            grip = ease(u, 1.26, 4.1)
            slip = ease(u, 5.92, 8.75)
            for side in (-1, 1):
                with d.group(540 + side * (442 - 186 * grip), 1029, r=side * -0.045):
                    d.rect('D8E4E9/44758C/23394B', -84, -614, 168, 683, k=1)
                    d.oval('131E2D', 0, -277, 104)
                    d.oval('658D99/DDF7FF/34445C', 0, -277, 78)
                    d.oval('223343', 0, -277, 33)
                    d.rect('498395/152D46', -111, -122, 222, 335, k=1)
                    d.oval('254857/1E3444', 0, 200, 111, 99)
                    with d.group(0, 76, s=0.309, sy=0.536):
                        hx = 23
                        hy = -126
                        cut = False
                        ir = 1
                        ends = [(328 * cos(i * tau / 18), 328 * sin(i * tau / 18)) for i in range(18)]
                        for j in range(18):
                            (x, y) = ends[j]
                            if cut and (j == 3 or j == 12):
                                d.line('DFAC87', 6, (hx, hy), (0.64 * hx + 0.36 * x, 0.64 * hy + 0.36 * y))
                                d.line('DFAC87', 6, (0.39 * hx + 0.61 * x, 0.39 * hy + 0.61 * y), (x, y))
                            else:
                                d.line('8FB9D7', 6, (hx, hy), (x, y))
                            d.oval('D4F9FF', x, y, 9)
                        for i in range(1, 11):
                            g = i * 0.097
                            pts = [(hx + (x - hx) * (g + ir * 0.032 * sin(j * 17 + i * 5)), hy + (y - hy) * (g + ir * 0.036 * sin(j * 17 + i * 5))) for (j, (x, y)) in enumerate(ends)]
                            d.line('C8F8F3', 4, *pts, pts[0])
                        d.oval('FFCB68', hx, hy, 19)
                        d.oval('FFCB68', hx, hy, 73, k=3, a=0.81)
                    d.oval('FDD462', -92 * side, 47 + 137 * slip, 65, 92, k=3, a=ease(grip, 0.964, 1))
            with d.group(540, 1073 + 342 * (1 - grip) + 142 * slip, r=0.21 * slip, s=0.95):
                d.oval('FE9C63/D54237/7C2334', 0, 0, 161, 148)
                d.oval('FFF7BF', -49, -66, 49, 19, a=0.58)
                d.line('767943', 12, (0, -139), (7, -178), (46, -207))
                d.shape('95BE58/355D34', (16, -168), (41, -248, 106, -198, 127, -164), (66, -137, 42, -141, 16, -168))
        else:
            d.rect('051F23/1C5142/0A302D', 0, 0, 1080, 1920)
            d.oval('ACB84C', 736, 743, 993, 889, k=3, a=0.52)
            for i in range(28):
                d.oval('F8FABC' if i % 3 else '1F714A', i * 371 % 1178 + 35 * sin(i + u * 0.42), i * 281 % 2083, 55 + 26 * sin(i * 4), k=3, a=0.08 + 0.053 * sin(i + 0.55 * u))
            d.rect('65A16B', 0, 0, 1080, 1920, k=4, a=0.14)
            for k in range(5):
                with d.group(94 + 226 * k, 1489 - 494 * cos(k * 1.79), r=1.3 * k + u * 0.07, s=0.85):
                    d.shape('EDDD7D/77A940/256437', (-298, 16), (-154, -186, 58, -172, 327, -36), (107, 198, -132, 173, -298, 16))
                    d.line('B4C75B', 9, (-352, 24), (-219, 17, 56, -14, 325, -36))
                    for i in range(8):
                        x = -218 + 57 * i
                        y = -x * 0.087 - 8
                        h = 107 - 5 * (i - 3) * (i - 3)
                        d.line('EBE593', 3, (x, y), (x + 56, y - 67, x + 103, y - h - 8), a=0.63)
                        d.line('D2D974', 3, (x, y), (x + 74, y + 57, x + 91, y + h - 5), a=0.57)
            d.rect('041E23', 0, 0, 1080, 1920, a=0.53)
            with d.group(533, 1092, s=1.32):
                ir = 1 - 0.92 * ease(u, 13.3, 17.18) + 0.79 * ease(u, 18.28, 19.38)
                hy = -154 * ir
                hx = 45 * ir
                cut = False
                ends = [(328 * cos(i * tau / 18), 328 * sin(i * tau / 18)) for i in range(18)]
                for j in range(18):
                    (x, y) = ends[j]
                    if cut and (j == 3 or j == 12):
                        d.line('DFAC87', 6, (hx, hy), (0.64 * hx + 0.36 * x, 0.64 * hy + 0.36 * y))
                        d.line('DFAC87', 6, (0.39 * hx + 0.61 * x, 0.39 * hy + 0.61 * y), (x, y))
                    else:
                        d.line('8FB9D7', 6, (hx, hy), (x, y))
                    d.oval('D4F9FF', x, y, 9)
                for i in range(1, 11):
                    g = i * 0.097
                    pts = [(hx + (x - hx) * (g + ir * 0.032 * sin(j * 17 + i * 5)), hy + (y - hy) * (g + ir * 0.036 * sin(j * 17 + i * 5))) for (j, (x, y)) in enumerate(ends)]
                    d.line('C8F8F3', 4, *pts, pts[0])
                d.oval('FFCB68', hx, hy, 19)
                d.oval('FFCB68', hx, hy, 73, k=3, a=0.81)
                for j in range(18):
                    (x, y) = ends[j]
                    d.line('DAF6DF', 3, (x, y), (x * 1.81, y * 1.81), a=0.42)
