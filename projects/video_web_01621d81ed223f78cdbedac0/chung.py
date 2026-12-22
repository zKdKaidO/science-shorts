"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

ANH1 = "Ảnh: Andrew C, CC BY 2.0"
ANH2 = "Ảnh: Judy Gallagher, CC BY 2.0"
NANG = "FFC56B"
LUC = "FF7F50"
XOAY = "7FE3D0"


def rung(d, u, dx=0.):
    """Rừng cuối chiều: ba lớp thân cây, đốm nắng trôi chậm."""
    d.rect("2B4A38/16302A/081512", 0, 0, 1080, 1920)
    glow(d, "FFB45C", 830-dx*.2, 620, 900, .42)
    glow(d, "FFE0A0", 860-dx*.2, 560, 380, .38)
    for i in range(7):
        x = i*190-70-dx*.35+30*rnd(i)
        d.shape("35553F/1C3A30", (x, 0), (x+46+30*rnd(i, 1), 0), (x+66+30*rnd(i, 1), 1920), (x-14, 1920), a=.55)
    for i in range(26):
        x = (rnd(i)*1240+u*(6+9*rnd(i, 2))-dx*.5) % 1240-80
        y = rnd(i, 3)*1500+20*sin(u*.5+i)
        r = 14+46*rnd(i, 4)
        d.oval("FFD48A" if i % 3 else "A8D88C", x, y, r, r, a=.05+.10*rnd(i, 5), k=0 if i % 2 else 3)


def canh(d, x, y, r, rx=520, ry=-150):
    """Cành gỗ chạy vào chiều sâu, đầu cắt tròn hướng về người xem."""
    L = hypot(rx, ry)
    nx, ny = -ry/L*r, rx/L*r
    e = (x+rx, y+ry)
    d.shape("9A6A40/6A4328/3A2415", (x+nx, y+ny), (e[0]+nx*.55, e[1]+ny*.55), (e[0]-nx*.55, e[1]-ny*.55), (x-nx, y-ny))
    for i in range(7):
        t = -0.8+i*.26
        d.line("2C1A10", 3, (x+nx*t, y+ny*t), (e[0]+nx*t*.55, e[1]+ny*t*.55), a=.45)
    d.line("E0A870", 5, (x-nx*.72, y-ny*.72), (e[0]-nx*.4, e[1]-ny*.4), a=.5)
    d.oval("4B2F1C", x, y, r)
    d.oval("E9C08A/C89055/9A6236", x, y, r*.88)
    for i in range(4):
        ring(d, "8A5830", 3, x+r*.05, y+r*.03, r*(.2+.17*i), a=.6)


def khop(a, b, l1, l2, s):
    """Khớp gối giữa hai đầu chi."""
    L = min(max(hypot(b[0]-a[0], b[1]-a[1]), 1), l1+l2-1)
    t = atan2(b[1]-a[1], b[0]-a[0])
    c = (l1*l1+L*L-l2*l2)/(2*l1*L)
    t += s*acos(min(1, max(-1, c)))
    return a[0]+l1*cos(t), a[1]+l1*sin(t)


def day_(d, c, P, W, a=1):
    P = smooth(P, 6)
    n = len(P)
    w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(W)), W)
    d.line(c, w, *P, a=a)
    d.oval(c, *P[0], W[0]/2, a=a)
    d.oval(c, *P[-1], W[-1]/2, a=a)


def soc(d, x, y, th, truoc=None, sau=None, s=1., duoi=0., a=1., toi=0.):
    """Con sóc nhìn ngang. (x, y) là vai, th là hướng thân, truoc/sau là chỗ đặt bàn chân trên màn hình."""
    def ve(p):
        dx, dy = (p[0]-x)/s, (p[1]-y)/s
        return dx*cos(th)+dy*sin(th), -dx*sin(th)+dy*cos(th)
    m = lambda c: blend(c, "0A1A16", toi)
    lung, bung, long_, dam = m("8C6B48"), m("EE9450"), m("C9793C"), m("5A412B")
    T = ve(truoc) if truoc else (118, 78)
    H = ve(sau) if sau else (-250, 96)
    with d.group(x, y, th, s):
        # đuôi
        q = duoi
        P = [(-226, -6), (-300, -46+30*q), (-372, -150+90*q), (-352, -262+150*q), (-420, -330+230*q)]
        day_(d, dam, P, (34, 84, 128, 118, 46), a)
        day_(d, long_, [(p[0]+6, p[1]+3) for p in P], (22, 58, 92, 82, 22), a*.95)
        Q = smooth(P, 5)
        for i in range(2, len(Q)-1):
            t = atan2(Q[i][1]-Q[i-1][1], Q[i][0]-Q[i-1][0])
            for k in (-1, 1):
                w = 30+22*sin(i/len(Q)*pi)
                e = (Q[i][0]+w*cos(t+k*1.0), Q[i][1]+w*sin(t+k*1.0))
                d.line(m("F2B27A"), 3, Q[i], e, a=a*.5)
        # chân phía xa
        for j, (B, F, l1, l2, sg) in enumerate((((-6, 22), (T[0]-16, T[1]-5), 74, 78, 1), ((-214, 26), (H[0]+18, H[1]-6), 88, 92, -1))):
            K = khop(B, F, l1, l2, sg)
            d.line(dam, 34 if j == 0 else 46, B, K, a=a)
            d.line(dam, 22, K, F, a=a)
            d.oval(dam, *K, 14, a=a)
        # thân
        day_(d, dam, [(14, 2), (-90, -14), (-214, 6)], (96, 118, 128), a)
        day_(d, lung, [(14, 0), (-90, -16), (-212, 2)], (86, 106, 114), a)
        day_(d, bung, [(20, 26), (-90, 30), (-190, 34)], (38, 44, 40), a*.95)
        for i in range(24):
            px, py = -225+rnd(i)*230, -52+rnd(i, 1)*52
            d.line(m("C8A070"), 3, (px, py), (px-20, py+5), a=.45*a)
        # chân sau gần
        d.oval(lung, -206, 22, 62, 52, a=a)
        d.oval(m("A8794C"), -202, 14, 44, 34, a=.6*a, k=3)
        K = khop((-206, 34), H, 88, 92, -1)
        day_(d, lung, [(-206, 34), K, H], (60, 38, 22), a)
        d.shape(bung, (H[0]-16, H[1]-10), (H[0]+14, H[1]-12), (H[0]+44, H[1]+6), (H[0]+40, H[1]+12), (H[0]-14, H[1]+12), a=a)
        # chân trước gần
        K = khop((4, 24), T, 74, 78, 1)
        day_(d, lung, [(4, 20), K, T], (52, 32, 22), a)
        with d.group(T[0], T[1], atan2(T[1]-K[1], T[0]-K[0])-.9):
            for i in range(4):
                d.line(bung, 9, (0, 0), (26, -14+9*i), a=a)
            d.oval(bung, 4, 0, 16, 14, a=a)
        # đầu
        with d.group(74, -34, -th*.42):
            d.oval(dam, 0, 0, 62, 54, a=a)
            d.shape(dam, (-26, -34), (-34, -92), (6, -48), a=a)
            d.shape(bung, (-20, -40), (-26, -76), (0, -48), a=a)
            d.oval(lung, 0, -2, 57, 49, a=a)
            d.oval(lung, 40, 10, 36, 28, a=a)
            d.oval(bung, 30, 24, 40, 20, a=a)
            d.oval(m("1A120C"), 73, 6, 8, 7, a=a)
            d.oval(m("F6D9AE"), 16, -8, 17, 16, a=a)
            d.oval(m("120C08"), 17, -8, 12, 12, a=a)
            d.oval("FFFFFF", 21, -12, 4, a=a)
            for i in range(3):
                d.line(m("F0D8B8"), 2, (58, 16+4*i), (96, 8+14*i), a=.6*a)


def lac(d, x, y, s=1., r=-.3):
    with d.group(x, y, r, s):
        d.oval("8A5A28", -20, 3, 31, 25)
        d.oval("8A5A28", 22, 3, 28, 22)
        d.oval("F0CC88/D8A050/A87030", -20, 0, 30, 24, k=2)
        d.oval("F0CC88/D8A050/A87030", 22, 0, 27, 21, k=2)
        for i in range(5):
            d.line("9A6A30", 2, (-40+18*i, -14), (-38+18*i, 14), a=.5)


def the_dap(cx, cy, th, s=1., voi=118):
    """Vai của con sóc khi hai chân trước tì lên đỉnh cành tại (cx, cy)."""
    g = th-.42
    return cx-voi*s*cos(g)*.9, cy-voi*s*sin(g)-10*s
