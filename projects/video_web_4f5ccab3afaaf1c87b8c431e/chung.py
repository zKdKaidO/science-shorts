"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

GRA = "Ảnh: Chris Graham, AusAID, CC BY 2.0"
JUNI = "Ảnh: Juni, CC BY 2.0"
PRU = "Ảnh: D Sharon Pruitt, CC BY 2.0"
MAM = "B9F27C"
SONG = "A9E4FF"
VANG = "F2C76B"


def nen_mua(d, u):
    d.rect("1B3445/12283A/0A1722", 0, 0, 1080, 1920)
    glow(d, "4E8AA0", 540, 700, 760, .28)
    for i in range(16):
        x = rnd(i)*1080
        d.oval("9FD0DC", x, 200+rnd(i, 1)*1500, 30+60*rnd(i, 2), a=.05, k=3)


def hat(d, x, y, r=0., s=1., mam=0., a=1.):
    """Hạt lúa còn vỏ trấu. mam 0..1 là độ dài mầm và rễ."""
    with d.group(x, y, r, s):
        if mam > 0:
            m = min(1, mam)
            P = smooth([(50, -4), (74, -20*m-6), (84, -60*m), (76, -130*m-2)], 6)
            d.line("4E8A34", 17, *part(P, m), a=a)
            d.line(MAM, 11, *part(P, m), a=a)
            Q = smooth([(50, 4), (74, 22*m), (70, 56*m), (84, 96*m)], 6)
            d.line("D9CFA8", 10, *part(Q, m), a=a)
            d.line("FFFBEA", 6, *part(Q, m), a=a)
        d.shape("7A5420", (-70, 0), (-52, -30, 12, -36, 60, -6), (68, 0), (60, 8), (12, 38, -52, 30, -70, 0), a=a)
        d.shape("FFE6A4/E0AE54/A87430", (-64, -1), (-48, -26, 12, -31, 56, -5), (61, 0), (54, 6), (12, 32, -48, 25, -64, -1), a=a)
        for i in range(3):
            d.line("A87430", 3, (-54, -8+8*i), (-20, -16+16*i, 20, -14+14*i, 52, -2+2*i), a=.7*a)
        d.line("FFF6D8", 4, (-40, -15), (-10, -23, 14, -21, 36, -13), a=.6*a)


def khay(d, x, y, w, h, u, nuoc_=1., song=0., mam=None, so=7, a=1., seed=0):
    """Khay cắt ngang: (x, y) là góc trên trái, nuoc_ là độ đầy 0..1."""
    rrect(d, "051019", x-10, y+12, w+20, h+14, 22, a=.45*a)
    m = y+h-(h-46)*nuoc_
    P = [(x+10+(w-20)*i/40, m+song*7*sin(i*.75-u*9)*exp(-i/34)) for i in range(41)]
    if nuoc_ > .02:
        d.shape("7FC8DC/3E86A2/1F536E", *P, (x+w-10, y+h-8), (x+10, y+h-8), a=.88*a)
        d.line("E8FBFF", 5, *P, a=a)
    d.rect("B98A52/7A5630", x+10, y+h-22, w-20, 16, a=.8*a)
    for i in range(so):
        k = i+seed*9
        hx_ = x+52+(w-104)*i/(so-1)
        j = song*3*sin(u*31+i*2)
        hat(d, hx_+j, y+h-40-8*rnd(k), -.25+.5*rnd(k, 1)+song*.05*sin(u*27+i), .52, 0 if mam is None else mam[i], a)
    for q in ((x, y, 12, h), (x+w-12, y, 12, h)):
        d.rect("DCEFF4", *q, a=.62*a)
    rrect(d, "DCEFF4", x, y+h-10, w, 14, 6, a=.7*a)


def giot(d, x, y, r, a=1.):
    d.shape("E6FAFF/8FD2EA/3E8FB4", (x, y-r*2.1), (x+r*.35, y-r*1.1, x+r, y-r*.5, x+r, y), (x+r, y+r*.6, x+r*.5, y+r, x, y+r), (x-r*.5, y+r, x-r, y+r*.6, x-r, y), (x-r, y-r*.5, x-r*.35, y-r*1.1, x, y-r*2.1), a=a)
    d.oval("FFFFFF", x-r*.35, y-r*.05, r*.22, r*.35, a=.9*a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("06121C", 26, *P, a=.5*a)
        d.line(c, 17, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
