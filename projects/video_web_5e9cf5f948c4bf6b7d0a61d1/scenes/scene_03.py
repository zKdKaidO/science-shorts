from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit
from core.scene_labels import text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung3(img, add, u, D):
    sx = 800 - 0.6 * u
    sy = 395 + 0.3 * u
    rot = -0.1
    ex = 175 - 0.25 * u
    ey = 1108
    ax = sx + 0.9 * (-32 * cos(rot) - 40 * sin(rot))
    ay = sy + 0.9 * (-32 * sin(rot) + 40 * cos(rot))
    wx = sx + 0.9 * 4 * sin(rot)
    wy = sy - 0.9 * 4 * cos(rot)
    th = atan2(ey - ay, ex - ax)
    tx = ax + 78 * cos(th)
    ty = ay + 78 * sin(th)
    L = sqrt((ex - tx) ** 2 + (ey - ty) ** 2)
    ux = (ex - tx) / L
    uy = (ey - ty) / L
    nx = -uy
    ny = ux
    reach = min(L - 44, max(0, u - 9.25) * 170)
    bx = tx + ux * reach
    by = ty + uy * reach
    landed = ease(u, 13.7, 14.1)
    tx_on = ease(u, 8.95, 9.15)
    ia = ease(u, 1.15, 1.6) * (1 - ease(u, 10.2, 10.9))
    mq = min(1, max(0, (u - 15.3) / 1.4))
    nb = int(101 * mq)
    bcx = sx + 105
    bcy = sy + 245
    acx = ex + 239
    acy = 1170
    ab = ease(u, 13.6, 14.0)
    aa = ease(u, 13.9, 14.3)
    pb = ease(u, 15.1, 15.5) * (1 - ease(u, 16.6, 17.0))
    pa = ease(u, 16.0, 16.4) * (1 - ease(u, 17.8, 18.4))
    sp = ease(u, 17.15, 17.55)
    wglow = ease(u, 5.2, 5.6)
    with vector_layer(img) as d:
        d.rect('050a1c/0a1431/0d1838', 0, 0, 1080, 1920)
        d.oval('fff0c8', 1060, 40, 460, a=0.22, k=3)
        d.oval('5b3f9e', 260, 1520, 520, 380, a=0.14, k=3)
        d.oval('1f5f7a', 840, 1260, 420, 300, a=0.1, k=3)
        for i in range(170):
            px0 = (i * 379.31 + 53 - u * (1.5 + i % 3)) % 1080
            py0 = (i * 911.73 + 37 * (i % 7) * i) % 1920
            sz = 0.7 + i * 0.618 % 1 * 1.8
            d.oval('e6ecff', px0, py0, sz, a=0.45 + 0.4 * sin(u * 1.7 + i * 2.3))
        d.oval('5aa8ff', ex, ey, 62, a=0.35, k=3)
        d.oval('c9b6ff', ex, ey, 64 + 6 * sin(u * 4), a=0.3 * landed, k=3)
        d.oval('0a1f3f/071530', ex, ey, 46, k=2)
        d.oval('bfe6ff/3d8fe0/14427e', ex + 7, ey - 7, 37, k=2)
        d.oval('6fa865/2f6a3a', ex + 14, ey - 12, 12, 8, a=0.85, k=2)
        d.oval('6fa865/2f6a3a', ex - 6, ey + 6, 9, 6, a=0.8, k=2)
        d.oval('ffffff', ex + 18, ey + 6, 11, 3, a=0.55)
        d.oval('ffffff', ex - 2, ey - 20, 9, 2.5, a=0.5)
        if ia > 0.01:
            d.line('ffcf8a', 3, (ex + 12, ey + 50), (232, 1182), a=0.6 * ia)
            with d.group(255, 1330, s=0.8 + 0.2 * ia):
                d.oval('ffcf8a', 0, 0, 156, a=ia)
                d.oval('ffe2ad/e8a25a/7a3f1e', 0, 0, 150, a=ia, k=2)
                fl = [(150 * cos(0.33 + i * (pi - 0.66) / 20), 150 * sin(0.33 + i * (pi - 0.66) / 20)) for i in range(21)]
                d.shape('a8643a/6b3920', *fl, a=ia)
                d.oval('fff3c4', -70, -72, 70, a=0.5 * ia, k=3)
                d.oval('3a1a10', 0, 62, 80, 10, a=0.35 * ia, k=3)
                d.shape('8c3a4f/5a2234', (-58, 30), (-62, -40), (-50, -70), (50, -70), (62, -40), (58, 30), a=ia)
                d.line('3a1a10', 5, (-60, 50), (-64, 70), a=ia)
                d.line('3a1a10', 5, (60, 50), (64, 70), a=ia)
                d.rect('a24a60/6e2c3e', -70, 20, 140, 30, a=ia)
                d.rect('7a3044', -82, -10, 26, 60, a=ia)
                d.rect('7a3044', 56, -10, 26, 60, a=ia)
                tw = 10 * sin(u * 2.2)
                d.line('e0802c', 7, (28, 18), (62, 12 + tw, 50, -26 + tw), a=ia)
                d.oval('ffb15a/e0802c/9a4d16', 0, -2, 34, 30, a=ia, k=2)
                d.line('9a4d16', 3, (-20, -18), (-10, -10), a=ia)
                d.line('9a4d16', 3, (-24, -4), (-12, 2), a=ia)
                d.line('9a4d16', 3, (18, -18), (10, -10), a=ia)
                d.shape('e0802c', (-14, -52), (-12, -72), (0, -58), a=ia)
                d.shape('e0802c', (8, -58), (20, -72), (22, -50), a=ia)
                d.oval('ffb867/e0802c', 4, -42, 22, 19, a=ia)
                d.oval('ffe7c4', 4, -35, 8, 5.5, a=ia)
                d.oval('2a1a08', -4, -45, 2.5, 3.5, a=ia)
                d.oval('2a1a08', 12, -45, 2.5, 3.5, a=ia)
        with d.group(sx, sy, r=rot, s=0.9):
            d.line('aab0bc', 2, (46, 30), (92, 72))
            for w in (-1, 1):
                d.line('c3c8d4', 4, (w * 46, 0), (w * 150, 0))
                for (ox, oy) in ((0, 0), (58, 0), (-58, 0), (0, 58), (0, -58)):
                    cx = w * 235 + ox
                    d.rect('9aa2b5', cx - 29, oy - 29, 58, 58)
                    d.rect('3a63b8/1d3a7c/0c1b44', cx - 27, oy - 27, 54, 54)
                    d.line('7f9ee0', 1.2, (cx - 27, oy - 9), (cx + 27, oy - 9), a=0.45)
                    d.line('7f9ee0', 1.2, (cx - 27, oy + 9), (cx + 27, oy + 9), a=0.45)
                    d.line('7f9ee0', 1.2, (cx, oy - 27), (cx, oy + 27), a=0.45)
                    d.rect('d8e6ff', cx - 27, oy - 27, 54, 18, a=0.1 + 0.05 * w + 0.04 * sin(u * 0.6 + cx * 0.01))
            d.rect('f6d98a/d9a43e/7b5216', -46, -40, 92, 80, k=1)
            d.rect('2a1c08', -46, -40, 24, 80, a=0.35)
            d.line('fff2c2', 1.5, (-30, -30), (-10, -24, 10, -34), a=0.5)
            d.line('fff2c2', 1.5, (4, 22), (20, 30, 38, 18), a=0.45)
            d.line('cfd3da', 3, (12, -40), (12, -56))
            d.oval('f2f4f7/b9c1cd/6d7686', 12, -62, 30, 10, k=2)
            d.rect('120c24', -22, -20, 44, 32)
            d.rect('c9b6ff', -22, -20, 44, 32, a=0.25 * wglow)
            d.rect('e9e0ff', -22, -20, 44, 32, a=0.35 * tx_on * (1 - ease(u, 9.6, 10.5)))
            d.rect('e9e0ff', -14, -13, 28, 18, a=wglow)
            d.rect('8e78d8', -10, -8, 20, 8, a=wglow)
            for j in range(4):
                d.rect('120c24', -12 + j * 7, -12, 3, 3, a=wglow)
                d.rect('120c24', -12 + j * 7, 1, 3, 3, a=wglow)
        if u > 8.95:
            for j in range(4):
                q = ((u - 8.95) * 1.8 + j / 4) % 1
                d.oval('efe8ff', wx + (ax - wx) * q, wy + (ay - wy) * q, 3.5, a=0.75)
        with d.group(ax, ay, r=th):
            d.rect('dfe3ea/8d95a3/4a505c', 0, -11, 66, 22)
            d.rect('aeb5c2', 62, -15, 16, 30)
            d.oval('1a0f2e', 78, 0, 4, 13)
            d.oval('e3d6ff', 78, 0, 5, 14, a=tx_on)
        if u > 9.08:
            fk = 1 - ease(u, 9.08, 9.9)
            d.oval('e3d6ff', tx, ty, 12 + 40 * (1 - fk), a=0.8 * fk, k=3)
        if reach > 0:
            d.line('b49cff', 18, (tx, ty), (bx, by), a=0.16)
            d.line('c9b6ff', 7, (tx, ty), (bx, by), a=0.45)
            d.line('f4efff', 2.2, (tx, ty), (bx, by), a=0.95)
            d.oval('e7dcff', bx, by, 14, a=0.8 * (1 - landed), k=3)
            for j in range(7):
                dd = (u * 0.9 + j / 7) % 1 * L
                if dd + 4 < reach:
                    de = min(reach, dd + 18)
                    d.line('ffffff', 3, (tx + ux * dd, ty + uy * dd), (tx + ux * de, ty + uy * de), a=0.8)
        if mq > 0:
            for j in range(40):
                s0 = j / 40
                if s0 < mq:
                    s1 = min(mq, s0 + 0.013)
                    d.line('8fd3ff', 3, (tx + ux * (L - 44) * s0 + nx * 16, ty + uy * (L - 44) * s0 + ny * 16), (tx + ux * (L - 44) * s1 + nx * 16, ty + uy * (L - 44) * s1 + ny * 16), a=0.9)
            mx = tx + ux * (L - 44) * mq + nx * 16
            my = ty + uy * (L - 44) * mq + ny * 16
            d.oval('8fd3ff', mx, my, 16, a=0.5, k=3)
            d.oval('dff4ff', mx, my, 6)
        if 2.95 < u < 5.45:
            tb = ease(u, 3.3, 4.9)
            k2 = ease(u, 4.9, 5.4)
            sc = ease(u, 2.95, 3.3) * (1 - 0.75 * k2)
            ca = 1 - ease(u, 4.95, 5.25)
            for j in range(1, 8):
                tj = max(0, tb - j * 0.035)
                mj = 1 - tj
                qx = mj ** 3 * 205 + 3 * mj * mj * tj * 700 + 3 * mj * tj * tj * 1040 + tj ** 3 * 990
                qy = mj ** 3 * 1075 + 3 * mj * mj * tj * 1160 + 3 * mj * tj * tj * 1000 + tj ** 3 * 620
                d.oval('c9b6ff', qx, qy, 3.5, a=0.4 * (1 - j / 8) * (1 - k2) * min(1, tb * 8))
            mt = 1 - tb
            px = mt ** 3 * 205 + 3 * mt * mt * tb * 700 + 3 * mt * tb * tb * 1040 + tb ** 3 * 990
            py = mt ** 3 * 1075 + 3 * mt * mt * tb * 1160 + 3 * mt * tb * tb * 1000 + tb ** 3 * 620
            px = px + (wx - px) * k2
            py = py + (wy - py) * k2
            with d.group(px, py, r=0.08 * sin(u * 3) * (1 - k2), s=max(0.01, sc)):
                d.rect('c9b6ff', -40, -32, 80, 64, a=0.35, k=3)
                d.rect('f1ecff', -32, -24, 64, 48)
                d.rect('1a1230', -28, -20, 56, 40)
                for j in range(6):
                    d.rect('f1ecff', -26 + j * 9.5, -18, 4, 3)
                    d.rect('f1ecff', -26 + j * 9.5, 15, 4, 3)
                d.rect('8e78d8', -24, -13, 48, 26, a=1 - ca)
                d.rect('ffd99a/e3954a', -24, -13, 48, 26, a=ca)
                d.rect('8c3a4f', -12, 2, 24, 10, a=ca)
                d.oval('e0802c', 0, 1, 8, 7, a=ca)
                d.oval('ffb867', 1, -6, 6, 5, a=ca)
                d.shape('e0802c', (-5, -8), (-4, -14), (0, -10), a=ca)
                d.shape('e0802c', (2, -10), (6, -14), (6, -7), a=ca)
        if sp > 0.01:
            with d.group(acx, 1040, s=0.6 + 0.4 * sp):
                d.oval('ffbf4a', 0, 0, 120, 80, a=0.18 * sp, k=3)
                d.line('6a707c', 4, (0, 56), (0, 66), a=sp)
                d.rect('3a3f4a', -92, -56, 184, 112, a=sp)
                d.rect('ffd99a/e3954a/6b3a1e', -86, -50, 172, 100, a=sp)
                d.rect('8c3a4f/5a2234', -32, -14, 64, 40, a=sp)
                d.line('e0802c', 4, (14, 10), (30, 4 + 5 * sin(u * 2.2), 26, -14 + 5 * sin(u * 2.2)), a=sp)
                d.oval('ffb15a/e0802c', 0, 4, 17, 15, a=sp, k=2)
                d.shape('e0802c', (-9, -20), (-8, -32), (0, -24), a=sp)
                d.shape('e0802c', (4, -24), (11, -32), (12, -19), a=sp)
                d.oval('ffb867', 2, -16, 11, 9, a=sp)
                d.rect('2a1a10', -80, 40, 160, 5, a=sp)
                d.rect('ffbf4a', -80, 40, max(1, 160 * min(1, (u - 17.2) / 15)), 5, a=sp)
        for (cx, cy, rim, fl2, al, ang, pl) in ((bcx, bcy, '8fd3ff', '5fb4ff', ab, tau * 101 * mq / 60, pb), (acx, acy, 'ffbf4a', 'ffa62e', aa, pi / 2, pa)):
            if al > 0.01:
                d.oval(rim, cx, cy, 72 + 10 * pl, a=(0.12 + 0.3 * pl) * al, k=3)
                d.oval(rim, cx, cy, 56, a=al)
                d.oval('1a2c46/0b1424', cx, cy, 50, a=al, k=2)
                wa = ang % tau
                if wa > 0.06:
                    d.shape(fl2, (cx, cy), *[(cx + sin(wa * i / 24) * 46, cy - cos(wa * i / 24) * 46) for i in range(25)], a=0.35 * al)
                for i in range(12):
                    a0 = tau * i / 12
                    d.line(rim, 2.5 if i % 3 == 0 else 1.5, (cx + sin(a0) * 40, cy - cos(a0) * 40), (cx + sin(a0) * 47, cy - cos(a0) * 47), a=al)
                d.line('ffffff', 3.5, (cx, cy), (cx + sin(ang) * 38, cy - cos(ang) * 38), a=al)
                d.oval(rim, cx, cy, 4.5, a=al)
    blit(img, text('Psyche', BV_XBOLD, 34, (233, 226, 255)), int(sx - 10), 262)
    if u > 9.1:
        blit(img, text('DSOC', BV_XBOLD, 30, (201, 182, 255)), int(ax - 5), 578)
    if u > 9.3:
        blit(img, text('Tia hồng ngoại vô hình', BV_XBOLD, 28, (215, 205, 240)), 300, 650)
    if ab > 0.3:
        blit(img, text('%d s' % nb, BV_XBOLD, 30, (143, 211, 255)), int(bcx), int(bcy + 80))
    if aa > 0.3:
        blit(img, text('15 s', BV_XBOLD, 30, (255, 191, 74)), int(acx + 92), acy)
