from math import sin, cos, pi, tau, sqrt, atan2, floor, ceil
from core.visual import vector_layer, ease, cycle, look_at, Mesh3D, lighting
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh
from core.engine import blit, text
from core.the_chu import BV_XBOLD
from core.cong_thuc import draw_formula

def khung8(img, add, u, D):
    L = ease(u, 4.74, 5.5)
    H = ease(u, 4.74, 6.6)
    fa = 1 - ease(u, 3.9, 4.5)
    hg = ease(u, 1.8, 2.1)
    dg = ease(u, 3.4, 3.7)
    ox = 470
    oy = 800
    px = 470
    pyp = 905
    mv = ease(u, 4.6, 10.4)
    mx = 925 + 95 * mv
    my = 722 + 6 * mv
    run = 1 - ease(u, 9.8, 10.8)
    st = sin(tau * cycle(u, 0.2)) * run
    br = 1 + 0.02 * sin(tau * cycle(u, 2.6))
    hr = 0.05 * sin(tau * cycle(u, 3.4))
    rs = ease(u, 14.1, 14.3) * (1 - ease(u, 14.7, 15.1))
    rot = 0.06 * sin(tau * cycle(u, 0.14)) * rs
    pul = 0.5 + 0.5 * sin(tau * cycle(u, 1.3))
    rr = 30 + 70 * ease(u, 14.15, 15.0)
    with vector_layer(img) as d:
        d.rect('0b0e24/06081a', 0, 0, 1080, 1920)
        d.rect('b9b0a1/a39b8e/7e786e', 0, 0, 1080, 1920, a=L)
        d.oval('fff5df/e6d9bf/a99f8f', 540, 840, 160 + 1300 * H, 160 + 1300 * H, a=0.8 * L, k=2)
        d.rect('2c2f3c/8c8679', 0, 0, 1080, 1920, a=0.14, k=4)
        for i in range(1, 4):
            d.rect('5f5a52', 270 * i - 1, 0, 3, 1920, a=0.35 * L)
        for j in range(1, 7):
            d.rect('5f5a52', 0, 274 * j - 1, 1080, 3, a=0.35 * L)
        for (cx, cy, cr) in ((px, pyp, 130), (840, 680, 72)):
            for i in range(24):
                a0 = tau * i / 24
                a1 = a0 + tau / 48
                d.line('efe4cc', 4, (cx + cr * cos(a0), cy + cr * sin(a0)), (cx + cr * cos(a1), cy + cr * sin(a1)), a=0.15 + 0.5 * L)
        d.line('efe4cc', 3, (581, 837), (778, 717), a=0.15 + 0.35 * L)
        for i in range(8):
            q = (i + 0.5) / 8
            d.oval('5d554b', 840 + (mx - 60 - 840) * q, 690 + (my - 690) * q + (9 if i % 2 else -9), 5, 4, a=0.5 * L * (0.4 + 0.6 * q))
        d.oval('000000', ox + 8, oy - 10, 320, 120, a=0.32 * L, k=3)
        d.oval('000000', mx + 4, my + 8, 90, 36, a=0.35 * L, k=3)
        with d.group(px, pyp, r=rot):
            d.shape('fbf7ee/e2dccf/c4bcab', (-44, -8), (-26, -36), (2, -28), (30, -40), (46, -10), (38, 22), (12, 36), (-16, 30), (-44, 16))
            d.shape('ece6d8/cfc7b6', (2, -28), (30, -40), (46, -10), (14, -2))
            d.line('aaa192', 2, (-26, -36), (-6, -6), (14, -2), (38, 22))
            d.line('aaa192', 2, (-44, 16), (-6, -6), (12, 36))
            d.line('b9b0a0', 2, (2, -28), (-6, -6))
        with d.group(ox, oy):
            for sg in (-1, 1):
                with d.group(0, 0, s=sg * br, sy=1):
                    d.shape('dcb87e/c29a5e/8c6a42', (-40, -110), (-140, -175, -270, -140, -305, -70), (-255, -50, -185, -20, -125, -2), (-80, 8, -48, -20, -40, -110), k=1)
                    d.line('efdcb4', 5, (-44, -108), (-140, -168, -250, -142, -300, -74), a=0.7)
                    for k in range(7):
                        x = -130 - 26 * k
                        y = -4 - 10 * k
                        d.oval('f1e2c2', x, y, 16, 8, a=0.7)
                        d.line('7a5a38', 3, (x + 10, y - 2), (x + 40, y - 70 + 6 * k), a=0.55)
                    for k in range(9):
                        d.oval('5e4c3c', -90 - 22 * k, -120 + 18 * (k % 3) + 3 * k, 3.5, a=0.8)
            d.shape('d7b277/b88c52', (-24, -150), (0, -208), (24, -150))
            d.oval('dab57a/c29858/94703f', 0, -70, 70, 98)
            for k in range(12):
                d.oval('6b5847', -40 + 16 * (k % 6), -130 + 26 * int(k / 6) + 8 * (k % 2), 3, a=0.8)
            for sg in (-1, 1):
                for t0 in (-0.5, 0, 0.5):
                    ang = pi / 2 + t0 * 0.6 + sg * 0.15
                    tx = sg * 20 + 50 * cos(ang)
                    ty = 70 + 50 * sin(ang)
                    d.line('8b8379', 7, (sg * 20, 70), (tx, ty))
                    d.line('2a2622', 4, (tx, ty), (tx + 9 * cos(ang + 1.2 * sg), ty + 9 * sin(ang + 1.2 * sg)))
            with d.group(0, 30, r=hr):
                d.oval('d6ae73/b98d55', 0, 0, 56, 50)
                d.line('f4ecdc', 7, (-46, 14), (-24, 52, 0, 36), (24, 52, 46, 14))
                d.shape('c9b8a4', (-5, 42), (5, 42), (0, 54))
                for k in range(5):
                    d.oval('6b5847', -24 + 12 * k, -18 + 6 * (k % 2), 2.5, a=0.8)
        d.line('fff3d6', 3, (mx - 80, my - 14), (mx - 170, my - 14), a=0.35 * L * run)
        d.line('fff3d6', 3, (mx - 86, my + 12), (mx - 150, my + 12), a=0.3 * L * run)
        with d.group(mx, my):
            d.line('c39d92', 5, (-46, 2), (-95, 10 + 26 * st, -150, -8))
            for (lx, ly, ph) in ((26, -24, 1), (26, 24, -1), (-28, -26, -1), (-28, 26, 1)):
                d.oval('dcb6ab', lx + 9 * st * ph, ly, 9, 6)
            d.oval('a39282/7c6c5e', 0, 0, 50, 28)
            d.oval('8e7d6f', -6, 0, 30, 12, a=0.5)
            d.oval('a89686/85776a', 46, 0, 26, 19)
            d.oval('ecbcb2/c48f88', 38, -18, 11, 9)
            d.oval('ecbcb2/c48f88', 38, 18, 11, 9)
            d.oval('d6aaa0', 70, 0, 9, 7)
            d.oval('140c0c', 56, -9, 3.5)
            d.oval('140c0c', 56, 9, 3.5)
            d.line('e8ddd0', 1.5, (68, -4), (90, -14), a=0.7)
            d.line('e8ddd0', 1.5, (68, 4), (90, 14), a=0.7)
        d.rect('070a1c', 0, 0, 1080, 1920, a=0.93 * (1 - L))
        d.oval('ff8a40/ff4a1e/6a160c', mx, my, 58, 34, a=0.85 * (1 - L), k=2)
        d.oval('ffc85e/ff9a2a/4a2006', px, pyp, 80 + 14 * pul, a=0.55 - 0.3 * L, k=3)
        d.oval('fff1c8/ffb347', px, pyp, 10 + 2 * pul, a=0.95 - 0.35 * L, k=2)
        ring = [(px + rr * cos(tau * i / 32), pyp + rr * sin(tau * i / 32)) for i in range(33)]
        d.line('ffc46b', 3, *ring, a=0.7 * rs)
        d.line('ffc46b', 6 + 3 * hg, (90, 905), (418, 905), a=fa * (0.55 + 0.45 * hg))
        d.shape('ffc46b', (446, 905), (414, 887), (414, 923), a=fa * (0.55 + 0.45 * hg))
        for i in range(10):
            q0 = i / 10
            q1 = q0 + 0.055
            d.line('8fd6ff', 5 + 3 * dg, (150 + 278 * q0, 640 + 231 * q0), (150 + 278 * q1, 640 + 231 * q1), a=fa * (0.55 + 0.45 * dg))
        d.shape('8fd6ff', (450, 889), (418.8, 882.7), (438, 859.6), a=fa * (0.55 + 0.45 * dg))
        arc = [(px + 70 * cos(pi + 0.69 * i / 12), pyp + 70 * sin(pi + 0.69 * i / 12)) for i in range(13)]
        d.line('8fd6ff', 3, *arc, a=fa * 0.8)
    if u < 4.2:
        blit(img, text('độ trễ: hướng', BV_XBOLD, 38, (255, 196, 107)), 250, 965)
        blit(img, text('độ mạnh: góc chúi', BV_XBOLD, 38, (143, 214, 255)), 280, 612)
