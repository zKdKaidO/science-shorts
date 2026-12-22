from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    a = ease(t, 0.01, 0.16)
    b = ease(t, 0.148, 0.265)
    angle = -0.167 * (a - b) - 0.026 * sin(58 * t) * ease(t, 0.15, 0.26) * (1 - ease(t, 0.278, 0.405))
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
        d.oval('100907', 518, 1493, 511, 76, a=0.8, k=3)
        d.shape('79452D/FFE8AF/985232', (423, 1445), (504, 900), (552, 900), (633, 1445), k=1)
        d.rect('E9B071/844823/3B251C', 319, 1433, 421, 53)
        d.oval('875027', 529, 1285, 80)
        d.oval('362828/F6C583/FBE1B5', 529, 1285, 70)
        for j in range(9):
            f = (j - 4) * 0.23
            d.line('4A3526', 3, (529 + 48 * sin(f), 1285 - 48 * cos(f)), (529 + 64 * sin(f), 1285 - 64 * cos(f)))
        d.line('A12E13', 7, (529, 1285), (529 + 53 * sin(6 * angle), 1285 - 53 * cos(6 * angle)))
        d.oval('603321', 529, 1285, 12)
        with d.group(529, 984, r=angle):
            d.rect('EAB266/A76736/62311D', -318, -16, 636, 32)
        d.oval('92522C', 529, 984, 37)
        d.oval('FBDDAA', 529, 984, 27)
        d.oval('8A4720', 529, 984, 14)
        for side in [-1, 1]:
            q = a if side < 0 else b
            with d.group(529 + side * 258 * cos(angle), 984 + side * 258 * sin(angle)):
                d.shape('F6CB86/7C3F2B', (-117, -75), (117, -75), (0, 10))
                d.oval('71452A', 0, 0, 12)
                d.shape('FAF7DF/DACAB4/A8977D', (-184, -172), (184, -172), (128, -61), (-121, -61))
                d.oval('FAF8EB', 0, -174, 184, 36)
                d.oval('A69484', 0, -174, 162, 27)
                with d.group(0, -198 - 359 * (1 - q)):
                    d.shape('804426/2D1614', (-159, 22), (-55, -96, 75, -99, 159, 22), (87, 59, -73, 61, -159, 22), a=q)
                    for n in range(58):
                        x = n * 41 % 265 - 134
                        y = 31 - n * 81 % 97 * (1 - 4.1e-05 * x * x)
                        d.oval('C48C56/361D15', x, y, 6 + n % 5, 4 + n % 4, a=0.74 * q)
                if t > 0.25:
                    d.oval('FFD18C', 0, -139, 90, 18, k=3, a=0.36 * ease(t, 0.25, 0.35))
        if t > 0.27:
            for side in [-1, 1]:
                d.line('F7D19C', 11, (479, 769 + side * 18), (579, 769 + side * 18), a=ease(t, 0.27, 0.35))
        if t > 0.71:
            with d.group(539, 686 - 89 * ease(t, 0.719, 0.878), s=0.83 + 0.08 * sin(6 * u)):
                d.oval('EDB85E', 0, 98, 22, k=3, a=0.63)
    if t > 0.753:
        blit(img, text('?', BV_XBOLD, 114, (255, 221, 134)), 529, 669)
