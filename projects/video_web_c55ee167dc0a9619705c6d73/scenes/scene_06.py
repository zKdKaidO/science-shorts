from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    rn = [sin(i * 12.9898 + 3.1) * 43758.5453 % 1 for i in range(400)]
    lit = ease(u, 9.4, 12.6)
    bump = ease(u, 6.1, 6.4) * (1 - ease(u, 7.0, 7.7))
    sh = 5 * bump * sin(u * 47)
    go = ease(u, 9.8, 19.6)
    z = 1 + 0.3 * ease(u, 9.8, 13.0) + 0.55 * ease(u, 15.6, 19.6)
    av = 0.5 * ease(u, 6.35, 8.82) * (1 - ease(u, 9.4, 11.6)) + 0.12 * bump
    pa = ease(u, 6.2, 7.4) * (1 - ease(u, 9.4, 11.6))
    pg = ease(u, 6.2, 8.8)
    dim = 0.38 * ease(u, 20.3, 21.0)
    la = 0.82 + 0.18 * ease(u, 20.3, 21.0)
    tt = ease(u, 12.2, 12.6)
    nc = [7, 7, 7, 7, 6, 5, 3, 2]
    mound = ((460, 1372), (560, 1180, 980, 1140, 1110, 1372))
    peb = [(460 + 650 * t, 1372 - 600 * t * (1 - t) * (1 - 0.95 * r), 4 + 8 * s, c) for (t, r, s, c) in zip(rn[0:80], rn[80:160], rn[160:240], rn[240:320])]
    tl = [0.14 + 0.72 * rn[i + 320] for i in range(16)]
    lim = [(460 + 650 * t, 1372 - 600 * t * (1 - t) * (0.82 - 0.6 * r), 9 + 14 * s) for (t, r, s) in zip(tl, rn[340:356], rn[360:376])]
    bricks = [(j, i) for j in range(8) for i in range(7) if i < nc[j]]
    with vector_layer(img) as d:
        with d.group(770 - 110 * go + sh, 1360 - 40 * go + 0.6 * sh, s=z, anchor=(770, 1360)):
            d.rect('48423d/5e564c/7b6d59', -800, -900, 2700, 1960, k=0)
            d.oval('f6d58e', 160, 320, 760, 560, a=0.3 + 0.2 * lit, k=3)
            d.shape('5c544b/3f3934', (420, 1062), (600, 900), (740, 846), (860, 838), (960, 880), (1300, 1062), k=0)
            [d.oval('2a2622/4d463f', 820 + 60 * m * pg, 830 - 260 * m * pg, 70 + 90 * pg + 40 * m, 60 + 80 * pg + 30 * m, a=0.75 * pa, k=3) for m in range(4)]
            if pa > 0:
                d.oval('F58942', 813, 822, 144, 96, k=3, a=pa * 0.7)
                for n in range(38):
                    t = (n * 0.307 + u * 0.232) % 1
                    h = pg * t
                    r = 30 + h * 94
                    px = 817 - 110 * h * h + sin(n * 15.75) * h * 142
                    py = 827 - 872 * h
                    d.oval('76635A/2F2626/1D1921', px, py, r * (1.09 + 0.17 * cos(n)), r * 0.99, a=pa * 0.89)
                    d.oval('FCD5A5', px - r * 0.34, py - r * 0.49, r * 0.89, r * 0.54, k=3, a=0.32 * pa)
                for n in range(28):
                    t = (n * 0.423 + 1.16 * u) % 1
                    d.oval('FFD193', 814 + 243 * t * cos(n * 13.47), 834 - (539 + 150 * sin(n * 16)) * t + 771 * t * t, 3 + n % 4, a=(1 - t) * pa)
            d.rect('7f6f56/63563f/473d2f', -800, 1060, 2700, 1400, k=0)
            [d.line('51463a', 3, (-200 + 260 * m, 1062), (-700 + 520 * m, 2400), a=0.3) for m in range(9)]
            [d.line('51463a', 3, (-800, 1060 + v), (1900, 1060 + v), a=0.28) for v in (90, 230, 430, 700)]
            d.shape('f3cf86', (-300, 1062), (760, 1062), (1500, 1800), (100, 1960), a=0.08 * lit)
            d.shape('2a2520', (70, 1124), (600, 1124), (720, 1180), (160, 1186), a=0.12 + 0.3 * lit)
            d.shape('c2b59e/8f846f', (70, 1124), (70, 688), (222, 688), (222, 742), (330, 742), (330, 796), (444, 796), (444, 850), (552, 850), (552, 904), (600, 904), (600, 1124), k=0)
            [d.shape('b9a886/94835f/6c5b43', (x + 2 * rn[q], y + 3 * rn[q + 1]), (x + w - 3 * rn[q + 2], y + 2 * rn[q + 3]), (x + w - 2 * rn[q + 4], y + h - 2), (x + 3 * rn[q + 5], y + h - 3 * rn[q + 6]), k=0) for (j, i) in bricks for q in [(j * 9 + i * 5) % 390] for x in [76 + i * 74 + j % 2 * 34] for y in [1120 - (j + 1) * 54 + 4] for w in [min(68, 598 - x)] for h in [48]]
            d.shape('2e2924', (600, 904), (626, 916), (626, 1132), (600, 1124), a=0.55)
            d.line('f1d79a', 4, (70, 688), (222, 688), a=0.15 + 0.45 * lit)
            d.line('f1d79a', 3, (222, 742), (330, 742), (330, 796), (444, 796), a=0.1 + 0.35 * lit)
            d.oval('241f1a', 690, 1140, 70, 12, a=0.45, k=3)
            d.shape('b9a886/7d6c52', (640, 1090), (706, 1086), (710, 1134), (642, 1138), k=0)
            d.shape('a99877/6f5f48', (652, 1046), (712, 1052), (704, 1088), (648, 1090), k=0)
            d.oval('1e1a16', 440, 1378, 95, 18, a=0.5, k=3)
            d.shape('8a6a44/6b4f30/4a3520', (350, 1220), (490, 1220), (475, 1370), (365, 1370), k=1)
            [d.line('3e2c1a', 2, (350 + 20 * m, 1226), (365 + 18 * m, 1366), a=0.6) for m in range(1, 7)]
            d.line('3d3a36', 6, (352, 1252), (488, 1252))
            d.line('3d3a36', 6, (360, 1340), (480, 1340))
            d.oval('5a4128', 420, 1220, 70, 16)
            d.oval('7f9ea4/40606a', 420, 1222, 62, 12, k=2)
            d.oval('e8f2ee', 398, 1219, 16, 3, a=0.25 + 0.4 * lit)
            d.oval('231e19', 790, 1378, 340, 50, a=0.55, k=3)
            d.shape('a39b8d/7f776b/5a534a', *mound, k=0)
            d.shape('9a9284/c0b8a8', *mound, a=0.3, k=4)
            d.oval('f3dcaa', 680, 1260, 200, 80, a=0.05 + 0.22 * lit, k=3)
            [d.oval('7b4b38/4e2e22' if c < 0.35 else '5e5953/35322e', x, y, s * 1.2, s * 0.8, k=0) for (x, y, s, c) in peb]
            d.shape('2b2723', *mound, a=dim)
            [d.oval('2a241e', x + 3, y + 4, s * 1.2, s * 0.7, a=0.45, k=3) for (x, y, s) in lim]
            [d.shape('fffaf0/ece4d2/c7bda8', *[(x + s * (0.75 + 0.4 * rn[(j * 7 + m * 13) % 400]) * cos(m * tau / 6 + rn[j]), y + 0.8 * s * (0.75 + 0.4 * rn[(j * 5 + m * 11) % 400]) * sin(m * tau / 6 + rn[j])) for m in range(6)], a=la, k=2) for (j, (x, y, s)) in enumerate(lim)]
            [d.oval('ffffff', x - 0.3 * s, y - 0.3 * s, 0.3 * s, 0.2 * s, a=0.35 * la) for (x, y, s) in lim]
        if 7.15 < u < 11.65:
            buried = ease(u, 7.15, 9.41)
            alpha = 1 - ease(u, 9.8, 11.65)
            for n in range(5):
                yy = 1970 - 961 * buried + 114 * n
                d.shape('A29484/514C4A', (-55, yy + 175), (220, yy - 51, 416, yy + 102, 659, yy + 10), (847, yy - 66, 1027, yy + 13, 1148, yy - 66), (1148, 2010), (-55, 2010), a=alpha * 0.93)
        d.rect('3a3532/2a2624', 0, 0, 1080, 1920, a=av, k=0)
        [d.oval('d4ccbf', (1080 * rn[i] + 30 * sin(0.8 * u + i)) % 1080, (1920 * rn[i + 100] + u * (50 + 70 * rn[i + 200])) % 1920, 2 + 3 * rn[i + 300], a=1.7 * av) for i in range(90)]
        d.oval('15120f', 515, 440, 540, 180, a=0.34 * (1 - tt), k=3)
        d.oval('15120f', 505, 842, 540, 180, a=0.42 * tt, k=3)
        if u > 19.15:
            sl = ease(u, 19.15, 20.5)
            pick = min([(abs(v[0] - 700), v[0], v[1]) for v in lim])
            pinx = 660 + (pick[1] - 770) * 1.85
            piny = 1320 + (pick[2] - 1360) * 1.85
            d.oval('FEDC8C', pinx, piny, 98, 70, k=3, a=0.5 * sl)
            d.oval('291F17', 531, 1442, 394, 142, k=3, a=0.65 * sl)
            d.line('FFE6AC', 4, (531, 1395), (pinx, piny + 27), a=sl)
        d.oval('15120f', 789, 275, 150, 70, a=0.3 * ease(u, 5.3, 5.6) * (1 - ease(u, 15.5, 15.8)), k=3)
    if u > 19.45:
        blit(img, text('Vôi sống', BV_XBOLD, 52, (255, 227, 155)), 531, 1440)
    if 8.78 <= u < 15.8:
        blit(img, text('Pompeii', BV_XBOLD, 50, (255, 210, 122)), 789, 252)
    if 5.44 <= u < 15.8:
        blit(img, text('năm 79', BV_XBOLD, 38, (255, 240, 215)), 789, 305)
