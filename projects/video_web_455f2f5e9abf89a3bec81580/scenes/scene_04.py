from pathlib import Path
from core import tu_lieu
from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung4(img, add, u, D):
    t = u / D
    pan = ease(t, 0.472, 0.628)
    clear = ease(t, 0.669, 0.81)
    top = 772 - 224 * pan
    xx = 520
    with vector_layer(img) as d:
        d.rect('09171E/15323D/1B1D24', 0, 0, 1080, 1920)
        d.oval('A76636', 921, 419, 928, 943, k=3, a=0.57)
        d.oval('325A62', 60, 1010, 688, 950, k=3, a=0.57)
        for n in range(9):
            x = 143 * n - 67
            d.rect('152932/3F2E2B', x, 0, 16, 1490, a=0.22)
            d.line('DDB588', 2, (x + 19, 0), (x + 19, 1490), a=0.1)
        for n in range(6):
            d.oval('FFD29D', 104 + 344 * n % 978, 210 + n * 74, 44 + n * 53 % 68, k=3, a=0.14)
        d.rect('845131/553326/2A1818', 0, 1474, 1080, 446)
        for n in range(12):
            y = 1485 + n * 107 % 418
            d.line('FFBF7B', 2, (0, y), (1080, y + 3), a=0.09)
        d.line('EBBB7C', 4, (0, 1475), (1080, 1475), a=0.55)
        d.oval('0D202A', 513, 424, 695, 223, k=3, a=0.57)
        d.oval('3C91A1', 504, top + 182, 600, 559, a=0.26 * pan, k=3)
        with d.group(xx, top, s=1.55):
            d.line('C4DDE8', 8, (-262, -46), (-31, 306), (31, 306), (262, -46))
            d.shape('0B454E/53757E', (-262, -46), (-31, 306), (31, 306), (262, -46), a=0.45)
            d.line('F3FBFF', 4, (-239, -23), (-77, 227), a=0.56)
            d.oval('9FCDE3', 0, -49, 272, 26, a=0.86)
            d.oval('174059', 0, -50, 257, 19)
            d.rect('A8BCBD/516F7F', -102, 304, 204, 16)
            if clear < 1:
                high = 6 + 281 * clear
                w = 216 - 182 * clear
                d.shape('7F4625/411E12/211516', (-w, high), (w, high), (30, 302), (-30, 302), a=1 - clear)
                d.oval('995328/442213', 0, high, w, 19, a=1 - clear)
                for n in range(32):
                    z = cos(n * 2.22) * w
                    d.oval('F6BD7D/4E2517', z, high + sin(n * 23 + u) * 11, 3 + n % 5, a=(1 - clear) * 0.89)
                for n in range(20):
                    y = 32 + n * 12
                    x = (0.47 - n * 0.68 % 1) * (398 - y * 1.28)
                    d.oval('502315', x, y, 9, k=3, a=0.8 * (1 - clear))
            if t > 0.73:
                for row in range(10):
                    for m in range(12):
                        a = ease(t, 0.73 + row * 0.014 + m * 0.004, 0.81 + row * 0.014 + m * 0.004)
                        x = 26 * (m - 1 - row * 0.5)
                        y = 270 - 26 * row - 578 * (1 - a)
                        if y > -285 and m < 3 + row:
                            d.oval('ACEBFA/387585/13384A', x, y, 13, a=0.91)
                            d.oval('E9F8FF', x - 3, y - 5, 4, 3, a=0.86)
            for s in [-1, 1]:
                d.line('D1F6FF', 6, (257 * s, -42), (31 * s, 302))
        if t > 0.23 and t < 0.417:
            d.oval('17212D', 525, 987, 152, 153, a=0.7, k=3)
    if 0.26 < t < 0.405:
        blit(img, text('?', BV_XBOLD, 96, (255, 230, 153)), 521, 976)
    tu_lieu.anh(img, Path(__file__).resolve().parents[1] / 'assets/commons_04_2cc07ef6ab59.jpg', u, 3.7199999999999998, 6.119999999999999, credit='Nguồn · Indigo.udm')
