"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

PIC = "Ảnh: Picturepest, CC BY 2.0"
FAI = "Ảnh: Fairbanks24, CC0"
VANG, XANH, CHAM = "FFD23F", "54E0E8", "FF8A3D"


def nen(d, u, am_=0.):
    d.rect("2E2A5C/221E48/14122E", 0, 0, 1080, 1920)
    if am_ > 0:
        d.rect("7A3448/5A2844/2E1630", 0, 0, 1080, 1920, a=am_)
    glow(d, blend("7A8AF0", "FFA070", am_), 540, 1080, 760, .20)
    for i in range(26):
        x = (1080*rnd(i)+18*sin(u*.6+i)) % 1080
        d.oval("BFC8FF", x, 1920*rnd(i, 1), 3+4*rnd(i, 2), a=.22)


def gap(p, nguoc=False):
    """Góc hai khớp theo pha p (vòng). Bốn phách: vàng gập, xanh gập, vàng mở, xanh mở."""
    p = p % 1
    def bac(q):
        q = q % 1
        return ease(q, 0, .25)-ease(q, .5, .75)
    a, b = bac(p), bac(p-.25)
    if nguoc:
        a, b = bac(p-.25), bac(p)
    return a, b


def cheo(d, x, y, s=1., a=0., b=0., al=1., khop=True, w=1.):
    """Mái chèo hai khớp gắn ở (x, y), dài 2 đoạn. a, b từ 0 (thẳng) tới 1 (gập). Trả về đầu chèo."""
    L1, L2 = 150*s, 150*s
    q1 = -pi/2-.62+1.24*a
    q2 = q1-.75+1.5*b
    K = (x+L1*cos(q1), y+L1*sin(q1))
    T = (K[0]+L2*cos(q2), K[1]+L2*sin(q2))
    for c, e in (("0C0A20", 13*s), ("D8DCF4", 0)):
        d.line(c, 34*s*w+e, (x, y), K, a=al)
        d.line(c, 34*s*w+e, K, T, a=al)
        d.oval(c, *T, 17*s*w+e/2, a=al)
    if khop:
        for (px, py), c in (((x, y), VANG), (K, XANH)):
            d.oval("0C0A20", px, py, 30*s, a=al)
            d.oval(c, px, py, 24*s, a=al)
    return T


def hang(d, u, x0=-20, n=12, dx=100, y=1560, s=.62, nguoc=False, pha=None, toc=.9, al=1.):
    p = u*toc if pha is None else pha
    for i in range(n):
        a, b = gap(p-i*.09*(1 if not nguoc else -1), nguoc)
        cheo(d, x0+dx*i, y, s, a, b, al)


def de(d, y=1560, h=400, a=1.):
    d.rect("3E3A78/2A2656", 0, y, 1080, h, a=a)
    d.rect("7A78C8", 0, y, 1080, 8, a=a)
    for i in range(9):
        x = 60+120*i
        d.line("5E5AA8", 7, (x, y+30), (x, y+90), (x+50, y+140), (x+50, y+h), a=.7*a)


def cham(d, x, y, r=42, a=1.):
    glow(d, CHAM, x, y, r*2.6, .5*a)
    d.oval("6A2A10", x, y, r+5, a=a)
    d.oval(CHAM, x, y, r, a=a)
    d.oval("FFE0C0", x-r*.32, y-r*.34, r*.28, a=.9*a)


def troi(u, t0, x0, v, toc=.9):
    """Chấm lắc theo nhịp chèo và nhích dần."""
    t = max(0, u-t0)
    return x0+v*t+20*sin(tau*toc*t)*(1 if v >= 0 else -1)*min(1, t*2)


def vong_nhip(d, x, y, r, p, a=1., cung=0.):
    """Vòng nhịp: kim vàng đi trước, kim xanh sau 1/4 vòng."""
    d.oval("0C0A20", x, y, r+18, a=a)
    d.oval("3A3670", x, y, r, a=a)
    for i in range(4):
        q = -pi/2+i*pi/2
        d.line("FFFFFF", 10, (x+r*.86*cos(q), y+r*.86*sin(q)), (x+r*cos(q), y+r*sin(q)), a=a)
    qv = -pi/2+tau*p
    qx = qv-pi/2
    if cung > 0:
        d.shape("FFFFFF", (x, y), *arc(x, y, r*.62, qx, qv, n=14), a=.30*a*cung)
        d.line("FFFFFF", 11, *arc(x, y, r*.62, qx, qv, n=14), a=a*cung)
    for q, c in ((qx, XANH), (qv, VANG)):
        d.line("0C0A20", 34, (x, y), (x+r*.80*cos(q), y+r*.80*sin(q)), a=a)
        d.line(c, 22, (x, y), (x+r*.80*cos(q), y+r*.80*sin(q)), a=a)
        d.oval(c, x+r*.80*cos(q), y+r*.80*sin(q), 25, a=a)
    d.oval("FFFFFF", x, y, 20, a=a)


def kim_nhiet(d, x, y, h, v, a=1., nguong=None):
    rrect(d, "0C0A20", x-38, y-h-12, 76, h+30, 38, a=a)
    rrect(d, "D8DCF4", x-26, y-h, 52, h+10, 26, a=a)
    d.oval("0C0A20", x, y+34, 62, a=a)
    d.oval("FF5A4A", x, y+34, 50, a=a)
    d.line("FF5A4A", 28, (x, y+20), (x, y-h*.92*v), a=a)
    if nguong is not None:
        d.line("FFFFFF", 9, (x-74, y-h*.92*nguong), (x+74, y-h*.92*nguong), a=a)
