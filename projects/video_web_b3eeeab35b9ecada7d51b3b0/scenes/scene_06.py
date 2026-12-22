from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung6(img, add, u, D):
    pan = ease(u, 15.1, 16.5)
    kick = min(1.0, max(0.0, (u - 13.36) * 40.0)) * max(0.0, 1.0 - (u - 13.36) / 0.35)
    ox = 140.0 - 340.0 * pan + 6.0 * sin(u * 95.0) * kick
    oy = 4.0 * cos(u * 83.0) * kick
    bob = 5.0 * sin(u * 2.4) * (1.0 - ease(u, 3.6, 4.2))
    q1 = min(1.0, max(0.0, (u - 4.2) / 2.16))
    p1 = min(1.0, max(0.0, (u - 6.36) / 1.0))
    s1 = 140.0 * (1.0 - (1.0 - p1) * (1.0 - p1))
    ay1 = 996.0 + 300.0 * q1 * q1 + bob
    ax1 = 372.0 + 32.0 * ease(u, 4.2, 6.36)
    hy1 = ay1 - 285.0 + s1
    toe1 = 0.28 * (1.0 - ease(u, 5.8, 6.36))
    al1 = (1.0 - 0.68 * ease(u, 11.02, 11.5)) * (1 - ease(u, 14.5, 16))
    on2 = ease(u, 11.02, 11.4)
    q2 = min(1.0, max(0.0, (u - 11.2) / 2.16))
    p2 = min(1.0, max(0.0, (u - 13.36) / 0.1))
    s2 = 14.0 * (1.0 - (1.0 - p2) * (1.0 - p2))
    ay2 = 996.0 + 300.0 * q2 * q2
    ax2 = 372.0 + 32.0 * ease(u, 11.2, 13.36)
    hy2 = ay2 - 296.0 + s2
    toe2 = 0.28 * (1.0 - ease(u, 12.8, 13.36))
    q3 = min(1.0, max(0.0, (u - 18.0) / 0.66))
    p3 = min(1.0, max(0.0, (u - 18.66) / 0.7))
    sq = 16.0 * (1.0 - (1.0 - p3) * (1.0 - p3))
    eb = 1235.0 + 95.0 * q3 * q3
    eh = 250.0 - sq
    ew = 95.0 + 0.35 * sq
    ef = 3.0 + 2.2 * sq
    slide = ease(u, 20.3, 21.5)
    bxs = 250.0 + 650.0 * slide
    glow = ease(u, 22.0, 22.4)
    ceil_y = 575.0 + 400.0 * ease(u, 13.1, 13.5)
    ba = 1.0 - ease(u, 14.6, 15.0)
    figs = [(ax1 - 12.0, hy1, ax1, ay1, toe1, al1, u >= 11.25)]
    figs = figs + ([(ax2 - 6.0, hy2, ax2, ay2, toe2, on2, False)] if on2 > 0.0 else [])
    with vector_layer(img) as d:
        d.rect('1b110b/2e1d13/402a1c', 0, 0, 1080, 1920, k=0)
        d.oval('ffcf8f', 60, 260, 620, 560, a=0.1, k=3)
        for i in range(4):
            x0 = -260.0 + i * 190.0
            d.shape('ffd9a0', (x0, 0.0), (x0 + 120.0, 0.0), (x0 + 1180.0, 1920.0), (x0 + 980.0, 1920.0), a=0.035)
        with d.group(ox, oy):
            d.rect('6a4430/4a2e1f/2f1c12', -900, 1330, 3400, 600, k=0)
            rows = (1330.0, 1366.0, 1412.0, 1470.0, 1544.0, 1634.0, 1744.0, 1880.0)
            for i in range(7):
                y0 = rows[i]
                y1 = rows[i + 1]
                w = 110.0 + 34.0 * i
                off = i % 2 * w * 0.5
                d.rect('7d5038', -900, y0 + 2.0, 3400, y1 - y0 - 4.0, a=0.3 + 0.08 * (i % 2))
                d.line('2a170e', 3, (-900.0, y0), (2500.0, y0), a=0.8)
                for j in range(32):
                    x = -900.0 + off + j * w
                    if x < 2500.0:
                        d.line('2a170e', 3, (x, y0), (x, y1), a=0.7)
            d.shape('f6c98b', (330.0, 1330.0), (1500.0, 1330.0), (1800.0, 1920.0), (560.0, 1920.0), a=0.07)
            d.rect('0d0805', 330, 1330, 150, 40, a=0.35)
            d.rect('b5ab9a/8b8173/5f574c', -900, 1040, 1230, 290, k=0)
            d.rect('e2d8c6/b9ae9c', -900, 1028, 1236, 16, k=0)
            d.rect('3f3830', 300, 1044, 30, 286, a=0.55)
            d.line('4a433b', 2.5, (140.0, 1046.0), (156.0, 1110.0, 118.0, 1172.0))
            d.line('4a433b', 2.0, (-120.0, 1046.0), (-96.0, 1150.0, -140.0, 1240.0))
            d.line('4a433b', 2.0, (230.0, 1180.0), (262.0, 1230.0, 250.0, 1300.0))
            d.oval('7c7366', 352, 1334, 14, 7)
            d.oval('968c7d', 372, 1336, 9, 5)
            for (hx, hy, ax, ay, toe, al, g) in figs:
                hgt = max(0.0, 1296.0 - ay)
                d.oval('0a0604', ax + 40.0 + 0.35 * hgt, 1336.0, 95.0 + 0.12 * hgt, 13.0, a=al * max(0.12, 0.5 - 0.0012 * hgt), k=3)
            egh = max(0.0, 1330.0 - eb)
            d.oval('0a0604', 1090.0 + 0.3 * egh, 1336.0, 115.0 + 0.2 * egh, 15.0, a=max(0.15, 0.5 - 0.003 * egh), k=3)
            if 6.36 < u < 7.4:
                e1 = ease(u, 6.36, 7.3)
                for i in range(5):
                    d.oval('d8b48c', ax1 + 40.0 + (i - 2) * (30.0 + 50.0 * e1), 1322.0 - 14.0 * e1, 14.0 + 26.0 * e1, 8.0 + 12.0 * e1, a=0.22 * (1.0 - e1), k=3)
            if 13.36 < u < 13.75:
                e2 = (u - 13.36) / 0.39
                for i in range(6):
                    an = pi + (i + 0.5) * pi / 6.0
                    r0 = 50.0 + 40.0 * e2
                    r1 = r0 + 40.0
                    d.line('fff0d6', 4, (ax2 + 40.0 + r0 * cos(an), 1328.0 + r0 * sin(an) * 0.6), (ax2 + 40.0 + r1 * cos(an), 1328.0 + r1 * sin(an) * 0.6), a=0.9 * (1.0 - e2))
            for (hx, hy, ax, ay, toe, al, g) in figs:
                for (bo, ao, back) in ((-14.0, -30.0, 1), (0.0, 0.0, 0)):
                    sk = '7a5a45' if g else '8a5236/a8663f/c08259' if back else 'b8724c/d99a70/f2bf96'
                    sh = '7a5a45' if g else '26364a/1a2533' if back else '4a6382/2c3b4d'
                    so = '7a5a45' if g else 'b9af9f' if back else 'efe6d6'
                    pa = '7a5a45' if g else '2a3a50/1d2838' if back else '3d536f/27354a'
                    if back == 0:
                        top = max(hy - 150.0, ceil_y)
                        d.rect('7a5a45' if g else '21150e/5f7466', hx - 72.0, top, 144.0, max(2.0, hy - top + 10.0), a=al, k=0)
                    HX = hx + bo
                    AX = ax + ao
                    dx = AX - HX
                    dy = ay - hy
                    dc = min(298.0, max(1.0, sqrt(dx * dx + dy * dy)))
                    c = dc / 300.0
                    an = atan2(sqrt(max(0.0, 1.0 - c * c)), c)
                    th = atan2(dy, dx) - an
                    kx = HX + 150.0 * cos(th)
                    ky = hy + 150.0 * sin(th)
                    t2 = atan2(ay - ky, AX - kx)
                    ls = max(20.0, sqrt((AX - kx) ** 2 + (ay - ky) ** 2))
                    with d.group(HX, hy, r=th):
                        d.shape(sk, (0.0, -34.0), (75.0, -38.0, 150.0, -24.0), (158.0, 0.0), (150.0, 24.0), (75.0, 36.0, 0.0, 34.0), a=al, k=0)
                        d.shape(pa, (-14.0, -42.0), (78.0, -44.0), (84.0, 40.0), (-14.0, 44.0), a=al, k=0)
                        d.line('1c2636', 4, (80.0, -43.0), (85.0, 41.0), a=al)
                    with d.group(kx, ky, r=t2):
                        d.shape(sk, (0.0, -24.0), (ls * 0.5, -22.0, ls, -15.0), (ls, 15.0), (ls * 0.32, 44.0, 0.0, 26.0), a=al, k=0)
                        d.rect('7a5a45' if g else 'e9e2d6', ls - 26.0, -17.0, 26.0, 34.0, a=al)
                    d.oval(sk, kx + 4.0, ky, 25, 23, a=al, k=2)
                    with d.group(AX, ay, r=toe):
                        d.shape(sh, (-34.0, -14.0), (-38.0, 26.0), (110.0, 26.0), (122.0, 18.0, 108.0, 2.0), (52.0, -16.0), (10.0, -26.0), a=al, k=0)
                        d.rect(so, -40.0, 22.0, 156.0, 12.0, a=al)
                        d.line('7a5a45' if g else 'dfe6ec', 3, (18.0, -18.0), (38.0, -4.0), a=al)
                        d.line('7a5a45' if g else 'dfe6ec', 3, (32.0, -22.0), (54.0, -8.0), a=al)
                        d.line('7a5a45' if g else '8fa7c2', 3, (-28.0, 8.0), (58.0, 14.0), a=al * 0.8)
            if u >= 6.36:
                y1 = 1439.0
                d.rect('120a06', bxs - 26.0, y1 - 28.0, 318.0, 56.0, a=0.55)
                d.oval('ffd9a0', bxs + 133.0, y1, 200.0, 50.0, a=0.3 * glow, k=3)
                d.rect('f6c98b', bxs, y1 - 7.0, max(1.0, 1.9 * s1), 14.0)
                for k in range(7):
                    pk = k / 6.0
                    if pk <= p1:
                        d.rect('fff0d6', bxs + 266.0 * (1.0 - (1.0 - pk) ** 2) - 2.0, y1 - 17.0, 4.0, 34.0)
                if 8.4 < u < 11.2:
                    pp = min(1.0, (u - 8.4) / 2.2)
                    d.oval('fff6e6', bxs + 266.0 * (1.0 - (1.0 - pp) ** 2), y1, 11, a=1.0 - ease(u, 10.8, 11.2))
                if ba > 0.0:
                    xb = ax1 - 112.0
                    d.line('f6c98b', 4, (xb, 1011.0), (xb, max(1012.0, hy1)), a=ba)
                    d.rect('f6c98b', xb - 12.0, 1009.0, 24.0, 4.0, a=ba)
                    d.rect('f6c98b', xb - 12.0, max(1012.0, hy1) - 2.0, 24.0, 4.0, a=ba)
            if 13.36 <= u < 18.0:
                y2 = 1439.0
                d.rect('120a06', 559.0, y2 - 24.0, 291.0, 48.0, a=0.55)
                d.rect('e46a4b', 582.0, y2 - 7.0, max(1.0, 1.9 * s2), 14.0)
                for k in range(7):
                    pk = k / 6.0
                    if pk <= p2:
                        d.rect('ffd2c2', 582.0 + 26.6 * (1.0 - (1.0 - pk) ** 2) - 1.5, y2 - 15.0, 3.0, 30.0)
                if ba > 0.0:
                    xb2 = ax2 - 128.0
                    d.line('e46a4b', 4, (xb2, 1000.0), (xb2, max(1001.0, hy2)), a=ba)
                    d.rect('e46a4b', xb2 - 12.0, 998.0, 24.0, 4.0, a=ba)
                    d.rect('e46a4b', xb2 - 12.0, max(1001.0, hy2) - 2.0, 24.0, 4.0, a=ba)
            if u < 18.0:
                for i in range(5):
                    d.line('f6c98b', 2, (1060.0, 1245.0 + i * 18.0), (1060.0, 1254.0 + i * 18.0), a=0.5 * pan)
            eo = ((ef, 0.0), (ef + ew * 0.5, 0.0, ew, -eh * 0.2, ew, -eh * 0.45), (ew, -eh * 0.74, ew * 0.56, -eh, 0.0, -eh), (-ew * 0.56, -eh, -ew, -eh * 0.74, -ew, -eh * 0.45), (-ew, -eh * 0.2, -ef - ew * 0.5, 0.0, -ef, 0.0))
            with d.group(1060.0, eb):
                d.shape('fff4e4/ecd2b0/a88262', *eo, k=1)
                for (sx, sy, sr) in ((0.3, 0.55, 4.0), (-0.4, 0.3, 3.0), (0.55, 0.25, 3.0), (-0.1, 0.78, 2.5), (0.15, 0.15, 3.5)):
                    d.oval('a07a5a', sx * ew, -sy * eh, sr, sr * 0.8, a=0.45)
                d.oval('ffffff', -0.42 * ew, -0.66 * eh, 18, 36, a=0.35, k=3)
                d.line('fff0d6', 2, *eo, (ef, 0.0), a=0.8)
                if sq > 0.5:
                    d.line('5a3a26', 4, (-ef, -1.0), (ef, -1.0), a=0.8)
            if u >= 18.66:
                d.rect('120a06', 874.0, 1358.0, 82.0, 44.0, a=0.55)
                d.rect('f6c98b', 900.0, 1373.0, max(1.0, 1.9 * sq), 14.0)
                for k in range(7):
                    pk = k / 6.0
                    if pk <= p3:
                        d.rect('fff0d6', 900.0 + 30.4 * (1.0 - (1.0 - pk) ** 2) - 1.5, 1365.0, 3.0, 30.0)
            if glow > 0.0:
                d.line('f6c98b', 3, (900.0, 1335.0), (900.0, 1440.0), a=0.85 * glow)
                d.oval('ffd9a0', 1060.0, 1332.0, 90.0, 18.0, a=0.35 * glow, k=3)
    tc = (246, 201, 139)
    if u >= 6.5:
        blit(img, text('khuỵu gối', BV_XBOLD, 41, tc), int(bxs + 133.0 + ox), 1490)
    if 13.4 <= u < 18.0:
        blit(img, text('chân cứng', BV_XBOLD, 41, (255, 168, 133)), int(707.0 + ox), 1490)
    if u >= 18.8:
        blit(img, text('vỏ lún', BV_XBOLD, 39, tc), int(1060.0 + ox), 1394)
