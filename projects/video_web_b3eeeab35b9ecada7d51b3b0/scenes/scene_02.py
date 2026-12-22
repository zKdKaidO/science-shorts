from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung2(img, add, u, D):
    eg = ((0, -125), (48, -125, 85, -60, 85, 10), (85, 62, 48, 100, 0, 100), (-48, 100, -85, 62, -85, 10), (-85, -60, -48, -125, 0, -125))
    sp = ease(u, 0.0, 0.9)
    cam = ease(u, 5.72, 6.55)
    oy = -1400 * cam
    ny = 1400 * (1 - cam)
    ee = ease(u, 2.16, 2.46)
    er = pi / 2 * ee
    fl = 1100
    eb = 730 + 90 * sp
    ga2 = ease(u, 0.9, 1.3)
    with vector_layer(img) as d:
        d.rect('3b2719/29190f/170d07', 0, 0, 1080, 1920, k=0)
        d.shape('ffd79a/ffb866', (0, 60), (380, 0), (1080, 1380), (1080, 1920), (760, 1920), a=0.08, k=0)
        if cam < 1:
            with d.group(0, oy):
                d.rect('4a3020/2d1c11/1c110a', 0, fl, 1080, 900, k=0)
                [d.rect('170d07', 0, fl + 60 + i * 95 + i * i * 6, 1080, 3, a=0.5) for i in range(6)]
                d.line('ffe6b0', 3, (40, fl), (1040, fl), a=0.7 * sp)
                ta = 1 - ease(u, 0.0, 0.5)
                d.rect('d6a872/a87a48/6e4a28', -20, 730, 560, 44, a=ta, k=0)
                d.rect('e9c08a', -20, 730, 560, 5, a=ta * 0.8)
                ring = [(540 + 160 * cos(tau * i / 60), 630 + 160 * sin(tau * i / 60)) for i in range(61)]
                d.line('ffe6b0', 3, *ring, a=0.8 * (1 - ease(u, 0.0, 0.35)))
                lx = 540 - 210 * sp
                rx = 540 + 210 * sp
                lcy = eb - 100
                rcy = eb - 100 + 15 * ee
                ga = 0.55 + 0.45 * (1 - sp)
                d.line('ffe6b0', 2, (lx - 130, eb + 4), (rx + 130, eb + 4), a=0.35 * ga2)
                d.oval('000000', lx, fl - 3, 70, 13, a=0.45 * sp, k=3)
                d.oval('000000', rx, fl - 3, 70 + 45 * ee, 13, a=0.45 * sp, k=3)
                for (cx, cy, rr) in ((lx, lcy, 0.0), (rx, rcy, er)):
                    with d.group(cx, cy, r=rr):
                        d.shape('fff4de/f1d9b0/b98f5e', *eg, a=ga, k=1)
                        d.line('fff0cf', 4, *eg, a=0.9)
                    d.oval('fffaf0', cx - 34, cy - 48, 22, 30, a=0.5 * ga, k=3)
                for gx in (lx, rx):
                    d.rect('ffe6b0', gx - 18, eb + 3, 36, 3, a=ga2)
                    [d.rect('ffe6b0', gx - 1.5, eb + 12 + i * 36, 3, 20, a=0.7 * ga2) for i in range(7)]
                    d.rect('ffe6b0', gx - 18, fl - 2, 36, 3, a=ga2)
        if cam > 0:
            with d.group(0, ny):
                d.oval('000000', 540, 1480, 700, 450, a=0.5, k=3)
                d.oval('f2ece2/d3c8b8/8f8272', 540, 1450, 660, 420, k=1)
                d.oval('6e6256/463a31/2a221c', 540, 1472, 615, 386, k=2)
                arc = [(540 + 652 * cos(pi + 0.5 * pi * i / 30), 1450 + 412 * sin(pi + 0.5 * pi * i / 30)) for i in range(31)]
                d.line('ffffff', 5, *arc, a=0.7)
                p = min(1, max(0, (u - 7.44) / 0.92))
                af = max(0, u - 8.36)
                bo = 18 * sin(pi * min(1, af / 0.28))
                ecy = 680 + 186 * p * p - bo
                d.oval('000000', 560, 1036, 200, 22, a=0.5 * p, k=3)
                with d.group(540, ecy, r=pi / 2 - 0.06, s=2):
                    d.shape('f8e6c8/e6c79e/a7815a', *eg, k=1)
                    d.line('fff6e4', 1.5, *eg, a=0.6)
                    [d.oval('b88c60', sx, sy, 2.5, a=0.5) for (sx, sy) in ((20, -60), (-30, 30), (40, 50), (-50, -20), (10, 80), (-20, -90))]
                d.oval('fffaf0', 470, ecy - 82, 64, 34, a=0.55, k=3)
                ca = ease(u, 8.36, 8.46)
                d.line('5a3e26', 3, (482, ecy + 158), (506, ecy + 147), (522, ecy + 162), (546, ecy + 143), (567, ecy + 160), (598, ecy + 149), a=ca)
                fa = max(0, 1 - abs(u - 8.42) / 0.14)
                [d.line('ffe6b0', 3, (540 + cos(q) * 200, 1030 + sin(q) * 40), (540 + cos(q) * 250, 1030 + sin(q) * 60), a=fa) for q in (pi * 1.08, pi * 1.2, -0.08 * pi, -0.2 * pi)]
    if u > 1.1 and cam < 0.35:
        blit(img, text('cùng độ cao', BV_XBOLD, 40, (255, 230, 176)), 540, int(eb + 150 + oy))
