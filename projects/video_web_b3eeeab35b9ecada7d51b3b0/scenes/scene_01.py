from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung1(img, add, u, D):
    T = 2.54
    q = min(max(u / T, 0.0), 1.0)
    s = 1.0 - (1.0 - q) * (1.0 - q)
    tf = min(max(u, 0.0), T)
    of = max(0.0, (s - 0.86) / 0.14)
    cx = 190.0 + 600.0 * s
    cy = 905.0 + 385.0 * s + 16.0 * of * of
    phi = 713.0 * s / 64.0
    hd = ease(u, T, 5.5)
    fr = ease(u, T, T + 0.35)
    e2 = ease(u, 6.1, 7.4)
    ga = ease(u, 6.1, 6.75)
    ka = ease(u, 6.6, 6.95)
    nd = sin(pi * ease(u, 7.35, 8.35))
    an = -0.85 + 0.08 * sin(0.5 * phi) + 0.22 * of * of + 0.42 * nd
    z = 1.0 + 0.17 * hd + 0.73 * e2
    ex = 1000.0 + 0.4 * cx
    ov = min(max((cy + 60.0 - ex) / 50.0, 0.0), 1.0)
    egg = ((-88, 0), (-88, -42, -58, -71, -14, -71), (40, -71, 92, -34, 98, 0), (92, 34, 40, 71, -14, 71), (-58, 71, -88, 42, -88, 0))
    rl = [0.12 + 2.25 * ga * i / 40.0 for i in range(41)]
    rr = [16.0 + 1.0 / sqrt((cos(t) / (88.0 if cos(t) > 0.0 else 80.0)) ** 2 + (sin(t) / 64.0) ** 2) for t in rl]
    arc = [(cx + r * cos(an + t), cy + r * sin(an + t)) for (t, r) in zip(rl, rr)]
    ae = an + rl[40]
    re = rr[40]
    tx = -sin(ae)
    ty = cos(ae)
    nx = cos(ae)
    ny = sin(ae)
    hx = cx + re * nx
    hy = cy + re * ny
    head = ((hx + 22.0 * tx, hy + 22.0 * ty), (hx - 11.0 * nx - 5.0 * tx, hy - 11.0 * ny - 5.0 * ty), (hx + 11.0 * nx - 5.0 * tx, hy + 11.0 * ny - 5.0 * ty))
    hs = ((hx + 25.0 * tx, hy + 25.0 * ty), (hx - 14.0 * nx - 7.0 * tx, hy - 14.0 * ny - 7.0 * ty), (hx + 14.0 * nx - 7.0 * tx, hy + 14.0 * ny - 7.0 * ty))
    sx = cx + 85.0
    sy = min(cy + 54.0, 1000.0 + 0.4 * sx - 16.0)
    sa = 1.0 - 0.55 * ov
    ky = min(cy + 58.0, ex - 4.0)
    with vector_layer(img) as d:
        d.rect('140c07', 0, 0, 1080, 1920)
        with d.group(790.0 - 96.0 * hd - 110.0 * e2, 1290.0 - 85.0 * hd - 148.0 * e2, s=z, anchor=(790.0, 1290.0)):
            d.rect('4a3020/2c1c11', -80, -80, 1240, 990, k=0)
            d.oval('ffcf8a', 175, 165, 520, 440, a=0.22, k=3)
            d.rect('22150b', 36, 36, 276, 256)
            d.rect('fff0c8/f2c07a', 52, 52, 244, 226, a=0.95, k=0)
            d.oval('fffbe8', 150, 120, 120, 90, a=0.35, k=3)
            d.line('3a2414', 8, (174, 52), (174, 278))
            d.line('3a2414', 8, (52, 165), (296, 165))
            d.rect('7a5030/5a3a20', 26, 288, 296, 16, k=0)
            d.rect('2b1a0e/1c1108', -80, 900, 1240, 1120, k=0)
            for i in range(9):
                yf = 1090.0 + 95.0 * i
                d.line('120a05', 2.0, (-80.0, yf), (1160.0, yf + 480.0), a=0.35)
            d.oval('e8b673', 860, 1620, 390, 155, a=0.175, k=3)
            for j in range(10):
                d.oval('100803', cx + 82, 1650, 140 - 8 * j, 32 - 1.9 * j, a=0.105 * ov, k=1)
            d.oval('0e0804', 92, 1512, 62, 12, a=0.5, k=3)
            d.shape('6a4322/3e2614', (60, 1084), (112, 1105), (112, 1520), (60, 1500), k=1)
            d.shape('6e4524/4a2c15', (-80, 968), (1160, 1464), (1160, 1526), (-80, 1030), k=0)
            d.shape('dcaa6c/c48d50/9e6c3a', (-80, 697), (1160, 786), (1160, 1464), (-80, 968), k=0)
            d.oval('ffe6b0', 560, 960, 420, 150, a=0.26, k=3)
            for i in range(10):
                y0 = 936.0 - 25.0 * i
                d.line('9a6634', 1.4, (-80.0, y0), (330.0, y0 + 160.0 + 5.0 * sin(1.3 * i), 740.0, y0 + 320.0 - 4.0 * cos(i), 1160.0, y0 + 488.0), a=0.18)
            d.line('2a1a0e', 5, (-80, 697), (1160, 786), a=0.5)
            d.shape('ffe2aa', (296, 52), (296, 286), (40, 286), (560, 1010), (1120, 1120), (1120, 620), a=0.05)
            for i in range(30):
                ti = 0.36 + 0.64 * (i * 0.618 % 1.0)
                la = i * 0.37 % 1.0 - 0.5
                bx = 200.0 + 640.0 * ti + 150.0 * la
                by = 380.0 + 640.0 * ti - 132.0 * la
                xd = bx + 10.0 * sin(0.8 * tf + 1.7 * i) + 7.0 * tf
                yd = by + 8.0 * sin(0.6 * tf + 2.3 * i) - 4.0 * tf
                d.oval('ffe8c0', xd, yd, 1.4 + 0.8 * (i % 3), a=0.2 + 0.25 * (i * 0.29 % 1.0))
            with d.group(sx, sy, r=0.3):
                d.oval('1e1108', 0, 0, 150, 20, a=0.57 * sa, k=3)
                d.oval('1a0e06', -55, 0, 72, 11, a=0.63 * sa, k=3)
            with d.group(cx - 23.0, min(ky - 4, ex - 23), r=0.38):
                for j in range(8):
                    d.oval('291205', 0, 0, 69.0 - 5 * j, 13.0 - j, a=0.133, k=1)
            with d.group(cx + 63.0, ex + 32, r=0.38):
                for j in range(8):
                    d.oval('160b04', 0, 0, 82.0 - 6 * j, 19.0 - 1.5 * j, a=0.205 * ov, k=1)
            d.line('f6d6a0', 3, (-80, 968), (1160, 1464), a=0.8)
            d.line('2a170b', 3, (-80, 1030), (1160, 1526), a=0.6)
            with d.group(cx, cy, r=an, s=0.9):
                d.shape('f3dfbd/d8b386/a47750', *egg, k=2)
                for j in range(14):
                    aj = phi + j * 2.39
                    cv = cos(aj)
                    xj = -70.0 + j * 11.5
                    hw = 68.0 * sqrt(max(0.0, 1.0 - ((xj + 14.0) / (84.0 if xj < -14.0 else 106.0)) ** 2))
                    if cv > 0.1:
                        d.oval('8e623c', xj, 0.85 * hw * sin(aj), 2.2 + 0.5 * (j % 3), (2.2 + 0.5 * (j % 3)) * cv, a=0.3 * cv)
            with d.group(cx, cy):
                d.oval('6e4628', 16, 20, 48, 38, a=0.28, k=3)
                d.oval('fff1d6', -20, -22, 40, 30, a=0.25, k=3)
                with d.group(-28, -30, r=-0.6):
                    d.oval('fffaf0', 0, 0, 16, 9, a=0.7, k=3)
            with d.group(cx, cy, r=an, s=0.9):
                d.line('5e3b1f', 1.6, *egg, a=0.4)
            if ga > 0.03:
                d.line('2a170b', 7, *arc, a=0.45 * ga)
                d.line('fff2ad', 6.5, *arc, a=0.95 * ga)
            if ka > 0.01:
                d.shape('2a170b', *hs, a=0.45 * ka)
                d.shape('fff2ad', *head, a=ka)
        d.oval('0a0603', 500, 440, 540, 200, a=0.42, k=3)
        d.rect('0c0704', 0, 0, 1080, 1920, a=0.06 * fr)
        d.oval('160c07', 490, 300, 1200, 485, a=0.87 * hd, k=3)
