from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung5(img, add, u, D):
    y0 = 1160.0
    k = 1.5
    e = ease(u, 0.0, 1.2)
    ytop = 1100.0 - 525.0 * e
    s = min(max((u - 1.4) / 4.72, 0.0), 1.0)
    w = 0.0
    if u > 6.12:
        w = 7.0 * sin(28.0 * (u - 6.12)) * max(0.0, 1.0 - (u - 6.12) / 0.45)
    v = 32.7 + 317.3 * s + w
    yv = y0 - k * v
    boil = min(1.0, max(0.0, 1.0 - abs(u - 2.45) / 0.6) + max(0.0, 1.0 - abs(u - 10.6) / 0.7) + max(0.0, 1.0 - abs(u - 11.85) / 0.5))
    land = ease(u, 6.12, 6.4)
    flash = max(0.0, 1.0 - (u - 6.12) / 1.4) if u > 6.12 else 0.0
    q0 = ease(u, 13.9, 14.15)
    q1 = ease(u, 14.12, 14.35)
    q2 = ease(u, 14.28, 14.55)
    lead = ease(u, 13.32, 13.7)
    with vector_layer(img) as d:
        d.rect('0b2635/05141e/010609', 0, 0, 1080, 1920)
        d.shape('ffd79a/b0864a/402a14', (1080, 0), (1080, 280), (1010, 1260), (600, 1260), a=0.07)
        d.oval('2a6f8f', 860, 860, 400, 640, a=0.14, k=3)
        d.oval('ff8a3d', 240, 1330, 260, 320, a=0.22, k=3)
        [d.oval('a9cfdc', i * 137 % 1080 + 6 * sin(0.7 * u + i), (i * 251 + u * (14 + 6 * (i % 3))) % 1920, 1.4 + i % 3 * 0.8, a=0.22) for i in range(70)]
        d.shape('1d2c30/0c1519/030708', (0, 1720), (170, 1692), (430, 1734), (720, 1702), (1080, 1748), (1080, 1920), (0, 1920))
        [d.oval('4a423b/1c1a19', 240 + f * 70 + sin(f * 6 + i) * f * 80, 1350 - f * 1150, 20 + f * 120, (20 + f * 120) * 0.8, a=0.24 * (1 - f) * min(f * 6 + 0.2, 1.0), k=2) for i in range(40) for f in [cycle(u + i * 0.125, 5.0)]]
        [d.oval('ffd27a/ff8a3d', 240 + sin(9 * u + i) * 6 * f + f * 20, 1350 - f * 280, 12 + f * 34, a=0.42 * (1 - f), k=2) for i in range(12) for f in [cycle(u + i * 0.1, 1.2)]]
        [d.line('ffb98a', 2, (226 + j * 10 + 6 * sin(7 * u + j), 1340), (226 + j * 10 + 10 * sin(7 * u + j + 1), 1290), (226 + j * 10 + 6 * sin(7 * u + j + 2), 1240), a=0.22) for j in range(4)]
        d.shape('4e3e32/2a201a/110b08', (150, 1765), (178, 1610), (198, 1480), (212, 1364), (268, 1364), (282, 1455), (306, 1565), (344, 1700), (372, 1785))
        [d.oval('6e4a2c/3a2716', 200 + i * 37 % 110, 1430 + i * 45, 16 - i % 3 * 3, 9, a=0.7, k=2) for i in range(7)]
        d.line('9a7550', 3, (268, 1366), (282, 1455), (306, 1565), (344, 1700), a=0.45)
        d.oval('ffc070/ff6a1a', 240, 1364, 30, 8, k=2)
        d.rect('1a3a48/0d2530', 812, ytop, 56, 1180 - ytop, a=0.92)
        d.oval('1a3a48', 840, ytop, 28, 14, a=0.92)
        [d.line('cfe6ee', 3 if t % 50 == 0 else 1.5, (870, y0 - k * t), (870 + (22 if t % 50 == 0 else 10), y0 - k * t), a=0.85 if y0 - k * t >= ytop + 6 else 0.0) for t in range(0, 391, 10)]
        d.line('8fa3aa', 2, (812, 1110.95), (870, 1110.95), a=0.7)
        d.line('ffd9a0', 3, (688, 1010), (870, 1010), a=0.45 + 0.55 * boil)
        d.rect('ffd27a/ff8a3d/c2381a', 826, yv, 28, 1185 - yv)
        d.oval('ffb060/ff8a3d/a8300f', 840, 1190, 32, k=2)
        d.oval('fff1d6', 850, 1180, 9, 6, a=0.6)
        d.line('ffffff', 3, (861, ytop + 12), (861, 1165), a=0.32)
        d.oval('ff8a3d', 840, 635, 110, 60, a=0.55 * land * flash, k=3)
        d.shape('fff1d6/ffb060', (806, yv), (766, yv - 16), (766, yv + 16))
        d.line('fff4e0', 3, (806, yv), (872, yv))
        [d.oval('6fb8ff/2a5cff', 626 + j * 14, 1072 + 2 * sin(20 * u + j), 5, 9, a=0.55 + 0.4 * boil, k=2) for j in range(3)]
        d.shape('dfe7ea/8a979c/4a5458', (598, 1012), (682, 1012), (676, 1060), (604, 1060), k=1)
        d.line('8a979c', 4, (588, 1022), (598, 1022))
        d.line('8a979c', 4, (682, 1022), (692, 1022))
        d.oval('7fc6ee', 640, 1012, 42, 7, a=0.9)
        [d.oval('d6f0ff', 616 + i * 12 + 3 * sin(8 * u + i), 1008 - f * (26 + 30 * boil), 2.5 + 1.5 * (i % 2) + 2 * boil, a=(0.25 + 0.75 * boil) * (1 - f)) for i in range(5) for f in [cycle(u + i * 0.2, 0.9 - 0.4 * boil)]]
        [d.line('e8f4f8', 3, (622 + j * 18 + 4 * sin(3 * u + j), 990), (628 + j * 18 + 7 * sin(3 * u + j + 1), 965), (622 + j * 18 + 5 * sin(3 * u + j + 2), 940), a=0.35 * boil) for j in range(3)]
        [d.line('9fc6d6', 3, (392 - j * 28, 1090 - j * 5), (376 - j * 28, 1087 - j * 5), a=0.7 * lead) for j in range(3)]
        d.shape('d8f4ff/6cc0ea/2a7fb0', (430, 1040), (470, 1095, 456, 1124, 430, 1124), (404, 1124, 390, 1095, 430, 1040), a=q0)
        d.oval('ffffff', 420, 1098, 6, 10, a=0.7 * q0)
        d.oval('0e2c3a/2f6f8c/d8f4ff', 612, 1088, 34 * (0.6 + 0.4 * q2), a=q2, k=2)
        d.oval('ffffff', 600, 1074, 7, 5, a=0.8 * q2)
    [blit(img, text(lb, BV_XBOLD, 34, (207, 230, 238)), 938, int(y0 - k * t)) for (lb, t) in [('0', 0), ('100', 100), ('200', 200), ('300', 300)] if y0 - k * t >= ytop + 6]
    blit(img, text('32,7', BV_XBOLD, 28, (143, 163, 170)), 938, 1111)
    if land > 0:
        blit(img, text('~350°C', BV_XBOLD, int(40 + 14 * land), (255, 138, 61)), 652, 636)
    if q1 > 0:
        blit(img, text('?', BV_XBOLD, int(30 + 60 * q1), (255, 214, 170)), 521, 1088)
