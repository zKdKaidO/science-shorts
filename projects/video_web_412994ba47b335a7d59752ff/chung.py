"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

CGP = "Ảnh: CGP Grey, CC BY 2.0"
MO = "FF9E57"


def bai(d, u):
    """Bãi cát với dải biển ở xa."""
    d.rect("F6C9A0/F2DDB8", 0, 0, 1080, 760)
    mo_tren(d, 940, 0.41, "7A4A30")
    d.rect("3A8A94/57AEB0", 0, 700, 1080, 170)
    for i in range(7):
        x = (160*i+u*14) % 1200-60
        d.line("DFF6F0", 6, (x, 740+17*i), (x+90, 740+17*i), a=.6)
    d.rect("E8C890/C89A62/8A6440", 0, 860, 1080, 1060)
    P = [(0, 872)]+[(60*i, 868+8*sin(i*.9+u*1.1)) for i in range(19)]
    d.line("FFFFFF", 13, *P, a=.8)
    for i in range(60):
        d.oval("9A6E42" if i % 2 else "F8E2B4", 1080*rnd(i), 900+1000*rnd(i, 1), 3+4*rnd(i, 2), a=.6)


def sau(d, u, sang=.5):
    d.rect("0E4A54/0A2E3C/061A26", 0, 0, 1080, 1920)
    for i in range(5):
        x = 120+220*i+30*sin(u*.4+i)
        d.shape("8FE0D8", (x, -20), (x+90, -20), (x+210, 1100), (x-60, 1100), a=.055*sang)
    for i in range(40):
        d.oval("BFF0E8", (1080*rnd(i)+u*8) % 1080, (1920*rnd(i, 1)+u*10) % 1920, 2+3*rnd(i, 2), a=.35)


def ca(d, x, y, s=1., u=0., c="BFE8E0", a=1., trai=True):
    stamp(d, ca_goc, x, y, s, 0, a=a, args=(round(5*sin(u*11+x*.05)), c, bool(trai)))


def ca_goc(d, t2, c, trai):
    a = 1.
    with d.group():
        g = 1 if trai else -1
        t = 2*t2
        d.shape(tone(c, -.3), (g*30, 0), (g*66, -24+t), (g*58, t), (g*66, 24+t), a=a)
        P = smooth([(-g*46, 0), (-g*14, -21), (g*22, -12), (g*40, 0), (g*22, 12), (-g*14, 21), (-g*46, 0)], 5)
        d.shape(c, *P, a=a)
        d.oval("0A2028", -g*27, -5, 5, a=a)
        d.oval("FFFFFF", -g*4, 7, 4, 3, a=.7*a)


def hai_cau(d, x, y, s=1., r=0., beo=.5, u=0., boi=0., a=1., mo=0., trai=True, ha=0.):
    """Con ở xa dán từ hình dựng sẵn, con lớn vẽ trực tiếp để chuyển động mịn."""
    if s < .6 and mo <= 0:
        stamp(d, hai_cau_goc, x, y, s, r, a=a, args=(round(beo, 1), round(10*sin(u*5)*boi)/10, 0., bool(trai), round(ha*4)/4))
    else:
        with d.group(x, y, r, s):
            hai_cau_goc(d, beo, sin(u*5)*boi, mo, trai, ha, a)


def hai_cau_goc(d, beo, lac, mo, trai, ha, a=1.):
    """Hải cẩu voi cái nhìn nghiêng. beo 0..1, boi: vẫy đuôi, mo: lớp mỡ sáng dưới da, ha: há miệng."""
    g = 1 if trai else -1
    with d.group():
        q = 26*lac
        N = [(-300, -34), (-238, -20), (-120, 0), (30, 6), (180, 14+q*.3), (290, 24+q*.8), (356, 26+q)]
        W = [54, 116, 168+70*beo, 190+84*beo, 136+50*beo, 66, 34]
        N = [(g*px, py) for px, py in N]
        c, o = "8A7468", "2E221E"
        for k in (-1, 1):
            P = smooth([(g*340, 24+q), (g*400, 24+q+k*34), (g*462, 24+q*1.3+k*52), (g*430, 24+q*1.3+k*12), (g*350, 30+q)], 5)
            d.shape(o, *[(px, py+3) for px, py in P], a=a)
            d.shape(tone(c, -.2), *P, a=a)
        than(d, o, N, [w+14 for w in W], a, 8)
        than(d, c, N, W, a, 8)
        than(d, tone(c, .28), [(px, py+W[i]*.20) for i, (px, py) in enumerate(N[1:6])], [w*.46 for w in W[1:6]], .55*a, 8)
        if mo > 0:
            than(d, MO, N[1:6], [w*.90 for w in W[1:6]], .95*a*mo, 8)
            than(d, "9A4A3A", N[1:6], [w*mix(.80, .52, beo) for w in W[1:6]], a*mo, 8)
        F = smooth([(-g*150, 50+30*beo), (-g*120, 116+40*beo), (-g*60, 152+40*beo), (-g*46, 128+40*beo), (-g*84, 60+30*beo)], 5)
        d.shape(o, *[(px, py+4) for px, py in F], a=a)
        d.shape(tone(c, -.16), *F, a=a)
        d.oval(o, -g*300, -36, 62, 50, a=a)
        d.oval(c, -g*300, -36, 55, 43, a=a)
        if ha > 0:
            d.shape(o, (-g*300, -20), (-g*364, -30), (-g*352, -10+44*ha), (-g*296, 6+20*ha), a=a)
            d.shape("D86A6A", (-g*306, -16), (-g*354, -26), (-g*344, -14+36*ha), a=a)
        d.oval("14100E", -g*314, -50, 13, a=a)
        d.oval("FFFFFF", -g*318, -55, 4.5, a=a)
        d.oval("14100E", -g*350, -42, 10, 8, a=a)
        for k in (-1, 0, 1):
            d.line("E8DCD0", 3, (-g*338, -22), (-g*376, -8+13*k), a=.8*a)


def can(d, x, y, u=0., v=0., w=720, a=1., lun=0.):
    """Bàn cân thấp, mặt cân ở y. v là vị trí kim 0..1."""
    yy = y+lun
    rrect(d, "2E2A28", x-w/2-8, yy-8, w+16, 52, 16, a=a)
    rrect(d, "D8DEE0/98A4AA", x-w/2, yy, w, 36, 10, a=a)
    d.shape("2E2A28", (x-w*.36, yy+40), (x+w*.36, yy+40), (x+w*.42, y+150), (x-w*.42, y+150), a=a)
    d.shape("6A7A84/46545E", (x-w*.35, yy+48), (x+w*.35, yy+48), (x+w*.405, y+142), (x-w*.405, y+142), a=a)
    cx, cy = x, y+116
    d.oval("2E2A28", cx, cy, 104, a=a)
    d.oval("FFF8EA", cx, cy, 90, a=a)
    d.line(MO, 13, *arc(cx, cy, 72, pi*.8, pi*.8+pi*1.4*max(.01, v)), a=a)
    for i in range(11):
        q = pi*.8+pi*1.4*i/10
        d.line("2E2A28", 5, (cx+78*cos(q), cy+78*sin(q)), (cx+60*cos(q), cy+60*sin(q)), a=a)
    q = pi*.8+pi*1.4*v
    d.line("D8402E", 9, (cx, cy), (cx+66*cos(q), cy+66*sin(q)), a=a)
    d.oval("2E2A28", cx, cy, 11, a=a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("0A2028", 28, *P, a=.6*a)
        d.oval("0A2028", 0, 56, 18, a=.6*a)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
