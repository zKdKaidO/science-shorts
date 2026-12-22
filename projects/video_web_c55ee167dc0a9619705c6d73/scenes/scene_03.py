from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    z = 1.0 + 1.55 * ease(u, 0.2, 8.3)
    g = ease(u, 4.4, 5.4)
    fa = ease(u, 8.4, 9.4) * (1.0 - ease(u, 14.5, 15.5))
    cx = 740
    cy = 1150
    rn = [[sin(i * 12.9898 + k * 78.233) * 43758.5453 % 1.0 for k in range(6)] for i in range(200)]
    ang = [k * tau / 12 for k in range(12)]
    gr = [(rn[i][0] * 1240 - 80, rn[i][1] * 2080 - 80, 16 + rn[i][2] * 44, rn[i][3], rn[i][4]) for i in range(80)]
    gr = [p for p in gr if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 > (p[2] + 80) ** 2]
    pits = [(rn[i][0] * 1100 - 10, rn[i][1] * 1920, 4 + rn[i][2] * 12) for i in range(170, 200)]
    pits = [p for p in pits if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 > (p[2] + 60) ** 2]
    lime = [(rn[i][5] * 1000 + 40, rn[i][4] * 1800 + 60, 4 + rn[i][3] * 9) for i in range(120, 134)]
    lime = [p for p in lime if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 > (p[2] + 70) ** 2]
    ca = [k * tau / 18 for k in range(18)]
    cp = [(cx + 40 * (1 + 0.16 * sin(3 * a + 1.3) + 0.08 * sin(5 * a + 0.4)) * cos(a), cy + 34 * (1 + 0.16 * sin(3 * a + 1.3) + 0.08 * sin(5 * a + 0.4)) * sin(a)) for a in ca]
    with vector_layer(img) as d:
        d.rect('4a4541/36322f/24211f', 0, 0, 1080, 1920)
        with d.group(cx, cy, s=z, anchor=(cx, cy)):
            d.rect('4d4844/3a3632/2a2724', -400, -400, 1880, 2720)
            for i in range(80, 170):
                r = 8 + rn[i][2] * 40
                d.oval('6e665e/2c2825', rn[i][0] * 1240 - 80, rn[i][1] * 2080 - 80, r, r * (0.6 + 0.4 * rn[i][4]), a=0.28, k=4)
            for i in range(12):
                x0 = rn[i][5] * 1080 - 100
                y0 = rn[i + 20][5] * 1920
                d.line('0b0a09', 5, (x0 + 4, y0 + 6), (x0 + 134, y0 - 60 * rn[i][1] + 6, x0 + 264, y0 + 40 * rn[i][2] + 6), a=0.35)
                d.line('a39585', 2.5, (x0, y0), (x0 + 130, y0 - 60 * rn[i][1], x0 + 260, y0 + 40 * rn[i][2]), a=0.3)
            for (x, y, r) in pits:
                d.oval('7a7066', x + r * 0.14, y + r * 0.14, r, r * 0.8, a=0.4)
                d.oval('100e0d', x - r * 0.06, y - r * 0.06, r * 0.9, r * 0.72, a=0.9)
            for (x, y, r, p, q) in gr:
                pts = [(x + r * (1 + 0.22 * sin(3 * a + p * 9) + 0.1 * sin(5 * a + q * 7)) * cos(a), y + r * (0.8 + 0.2 * q) * (1 + 0.22 * sin(3 * a + p * 9) + 0.1 * sin(5 * a + q * 7)) * sin(a)) for a in ang]
                d.shape('0e0c0b', *[(px + r * 0.12, py + r * 0.14) for (px, py) in pts], a=0.55)
                d.shape('57504a/302b28/171413', *pts)
                d.oval('9c9186', x - r * 0.35, y - r * 0.4, r * 0.3, r * 0.14, a=0.35)
                d.oval('0c0b0a', x + r * 0.25 * cos(p * 20), y + r * 0.2 * sin(q * 20), r * 0.12, a=0.7)
                d.oval('0c0b0a', x - r * 0.2 * sin(q * 13), y + r * 0.25 * cos(p * 11), r * 0.08, a=0.6)
            for (x, y, r) in lime:
                d.oval('0c0b0a', x + r * 0.2, y + r * 0.25, r * 1.05, r * 0.9, a=0.5)
                d.oval('f3e9d6/d8ccb6/b3a792', x, y, r, r * 0.85)
                d.oval('fffcf4', x - r * 0.3, y - r * 0.3, r * 0.3, r * 0.2, a=0.4)
            d.shape('181614', *[(cx + (x - cx) * 1.13, cy + (y - cy) * 1.13) for (x, y) in cp], a=0.8)
            d.shape('0c0b0a', *[(x + 5, y + 6) for (x, y) in cp], a=0.6)
            d.shape('fff7e8/efe5d2/c7bba6', *cp, k=2)
            for j in range(16):
                d.oval('a59a88', cx + 27 * (rn[j][0] * 2 - 1) * 0.8, cy + 22 * (rn[j][1] * 2 - 1) * 0.8, 0.8 + rn[j][2] * 2.2, a=0.55)
            d.line('a89c89', 1.2, (cx - 20, cy - 6), (cx - 4, cy + 3, cx + 14, cy - 2), a=0.6)
            d.line('a89c89', 1.0, (cx + 4, cy + 8), (cx + 12, cy + 16, cx + 22, cy + 18), a=0.5)
            d.oval('fffdf8', cx - 14, cy - 14, 12, 6, a=0.25 + 0.45 * g)
        d.oval('f2c88a', 180, 260, 760, 640, a=0.08, k=3)
        with d.group(290, 1500):
            d.oval('0a0908', 10, 128, 215, 28, a=0.5 * fa, k=3)
            d.oval('e6e2da/b8b2a8', 0, 118, 205, 26, a=fa)
            d.shape('a8703a/7a4a22', (-172, -60), (-150, -96), (150, -96), (172, -60), a=fa)
            d.shape('f0d49c/e2bb7a/c99a5a', (-172, -60), (172, -60), (176, 110), (-176, 110), a=fa)
            for j in range(22):
                d.oval('b8864a', -150 + rn[j + 40][0] * 300, -40 + rn[j + 40][1] * 135, 2 + rn[j + 40][2] * 4, a=0.5 * fa)
            for j in range(5):
                lx = -120 + rn[j + 70][0] * 240
                ly = -20 + rn[j + 70][1] * 100
                lr = 9 + rn[j + 70][2] * 9
                d.shape('b08a55', *[(lx + 3 + lr * (1 + 0.2 * sin(3 * a + j)) * cos(a), ly + 4 + lr * 0.8 * (1 + 0.2 * sin(3 * a + j)) * sin(a)) for a in ang], a=0.6 * fa)
                d.shape('fffcf4/f1e9da', *[(lx + lr * (1 + 0.2 * sin(3 * a + j)) * cos(a), ly + lr * 0.8 * (1 + 0.2 * sin(3 * a + j)) * sin(a)) for a in ang], a=fa)
