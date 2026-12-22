from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    t = u / D
    with vector_layer(img) as d:
        d.rect('160f22/543326/1f1220', 0, 0, 1080, 1920)
        z = 5.48
        e = ease(u, z, z + 1.7)
        f = ease(t, 0.63, 0.9)
        for j in range(21):
            y = 585 + j * 31
            d.line('a06851', 3, (0, y), (246, y - 13, 702, y + 21, 1080, y), a=0.16)
        d.oval('fba44c', 570, 901, 690, 398, k=3, a=0.23)
        c = 540
        y0 = 844
        v = 0.32 + 0.24 * sin(2 * u)
        step = 18 + 39 * v
        amp = 211 * (1 - v)
        for j in range(14):
            x = c + (j - 7) * step
            y = y0 + (j % 2 - 0.5) * amp
            y1 = y0 + (0.5 - j % 2) * amp
            d.shape('daf9ff/97a4bc/394759' if j % 2 else 'fff8df/c6cbd1/60738b', (x, y - 35), (x + step + 1, y1 - 35), (x + step + 1, y1 + 35), (x, y + 35), k=1)
            d.line('eefdff', 4, (x, y - 35), (x + step, y1 - 35))
        heat = 0
        with d.group(540 * (1 - f), 1060 * (1 - f) + 21, s=0.0001 + f):
            d.rect('ececd0/778499/363a4c', 464, 1021, 152, 172, k=1)
            d.rect('e6ce99/864527', 464, 1082, 152, 108)
            d.oval('748999', 501, 1015, 27)
            d.oval('1a1d2e', 562, 1030, 12)
            if heat > 0.01:
                with d.group(558, 1021, s=heat):
                    d.oval('ffc764', 0, -84, 214, k=3, a=0.79)
                    d.shape('ff6725/fec75d', (-26, -1), (-56, -76, 18, -74, 14, -159 + 18 * sin(u * 7)), (54, -91, 54, -12, 16, -1))
                    d.oval('fff9cb', 1, -27, 20, 38)
        for h in [-1, 1]:
            x = 540 + h * (7 * step + 58)
            d.line('364458', 122, (x + h * 190, 981), (x + h * 68, 885))
            d.oval('d7a178', x, 873, 74, 81)
            for i in range(4):
                d.line('e6b38c', 31, (x + h * 22, 808 + i * 36), (x - h * 76, 804 + i * 36))
    blit(img, text('Minh họa lịch sử', BV_XBOLD, 29, (209, 222, 211)), 540, 235, 0.85)
