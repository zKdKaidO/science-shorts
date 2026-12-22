from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    with vector_layer(img) as d:
        d.rect('06132C/104258/04142C', 0, 0, 1080, 1920)
        d.oval('209CAD', 756, 891, 817, 694, k=3, a=0.46)
        d.rect('3B789C', 0, 0, 1080, 1920, k=4, a=0.125)
        level = 917
        radius = 324
        rise = 219 + 119 * ease(u, 6.69, 8.25) - 182 * ease(u, 8.9, 10.47)
        depth = 87
        spike = 62
        fly = 1
        balls = 1 - ease(u, 0.84, 2.39)
        d.rect('247390/052448/03172A', 0, level, 1080, 1920 - level)
        for j in range(7):
            rx = 365 + (51 * j + 46 * u) % 360
            wave = [(540 + rx * cos(i * tau / 72), level + rx * 0.254 * sin(i * tau / 72)) for i in range(73)]
            d.line('A6EDFF', 6, *wave, a=max(0.02, (735 - rx) / 1226))
        d.oval('337E97/0A2340', 540, level, radius, radius * 0.278)
        for half in (-1, 1):
            rim = [(540 + (radius + 41) * cos(pi * j / 100), level - rise + half * depth * sin(pi * j / 100) - spike * (0.5 + 0.5 * cos(tau * j / 12.5)) ** 3) for j in range(101)]
            foot = [(540 + radius * cos(pi * j / 100), level + 0.27 * radius * half * sin(pi * j / 100)) for j in range(100, -1, -1)]
            d.shape('84E2F1/10698E/0877A2', *rim, *foot, a=0.52 if half > 0 else 0.28)
            for j in range(17):
                (x, y) = rim[6 * j]
                (z, w) = foot[100 - 6 * j]
                d.line('A5EEFF', 6, (x, y), (0.53 * x + 0.47 * z, (y + w) / 2), (z, w), a=0.21)
            d.line('155278', 22, *rim)
            d.line('9AEDFC', 13, *rim)
            d.line('ECFFFF', 4, *[(x, y - 4) for (x, y) in rim])
            for j in range(8):
                a = (j + 0.04) * pi / 8
                pos = radius + 41 + 74 * fly
                with d.group(540 + pos * cos(a), level - rise + half * depth * sin(a) - spike - 17 - fly * (99 + 49 * cos(17 * j)), s=0.27 + 0.12 * (1 + sin(j * 6.94))):
                    if balls > 0.02:
                        with d.group(0, 0, s=balls):
                            d.oval('E6FFFF/6598BB/062948', 0, 0, 61)
                            d.oval('104463/178DB2/C2FAF4', 1, 0, 56)
                            d.oval('080F39', 0, 0, 51, 24, a=0.5)
                            d.line('F3FFFD', 6, (-49, -11), (-45, -34, -27, -47, -12, -47))
                            d.line('F3FFFD', 4, (44, 24), (31, 46, 10, 46))
                            d.oval('FFFFFF', 22, -32, 8, 4)
        for sg in (-1, 1):
            y = level - rise - 73
            a = ease(u, 5.47, 6.98)
            d.line('F8DA97', 7, (540 + sg * 452, 777), (540 + sg * 452, y), a=a)
            d.oval('FFDB86', 540 + sg * 452, y, 10, a=a)
