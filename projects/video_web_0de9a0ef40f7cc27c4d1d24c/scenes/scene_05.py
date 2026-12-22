from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    with vector_layer(img) as d:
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
        hx = 16
        hy = -141
        ir = 1
        cut = False
        with d.group(532, 1086, s=1.29):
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
                d.line('B7E8E3', 2, (x, y), (x * 1.71, y * 1.71), a=0.42)
            for j in (0, 1):
                (x, y) = ends[13 if not j else 4]
                g = ease(u, 4.81 + j * 1.82, 6.33 + j * 1.82)
                d.line('FFDD8B' if not j else '8DF3F7', 9, (hx, hy), (hx + (x - hx) * g, hy + (y - hy) * g), a=1 - ease(u, 11.65, 12.01))
            for j in range(2):
                g = ease(u, 11.61 + j * 2.63, 12.54 + j * 2.63)
                (x, y) = ends[2 if j else 9]
                xx = hx + 0.39 * (x - hx)
                yy = hy + 0.39 * (y - hy)
                d.oval('FFE36D' if j == 0 else '7DF5FF', xx, yy, 21, a=g)
                d.line('FFE36D' if j == 0 else '7DF5FF', 9, (xx, yy), (xx + (x - xx) * g, yy + (y - yy) * g), a=g)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_05_556ce8338ff1.jpg', u, 0.7, 4.18, credit='Nguồn · Hmbascom')
