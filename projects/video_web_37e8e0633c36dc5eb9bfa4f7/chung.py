"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

ZEN = "Ảnh: Christine Zenino, CC BY 2.0"
NASA = "Ảnh: NASA Goddard"
HO = "FFB454"
NUOC = "2FA8D8"
MAT = 960          # cao độ mặt băng
DAY = 1560         # cao độ đáy băng
SX, VX = 250, 700  # tâm vùng sụt, chỗ nước thoát


def troi_(d, u):
    d.rect("3A5E86/6E9CC0/B8D8E8", 0, 0, 1080, 1920)
    mo_tren(d, 940, 0.61, "14283E")
    for i in range(24):
        x = (1080*rnd(i)-u*26*(1+rnd(i, 3))) % 1100-10
        d.oval("FFFFFF", x, (900*rnd(i, 1)+u*30) % 960, 3+3*rnd(i, 2), a=.6)


def mat_bang(sut=0., vo=0., n=90):
    P = []
    for i in range(n+1):
        x = -10+1100*i/n
        y = MAT+5*sin(i*.45)+110*sut*exp(-((x-SX)/125)**4)
        P.append((x, y))
    return P


def day_bang(x):
    return DAY+22*sin(x*.006+1)-30*exp(-((x-480)/90)**2)


def cat_bang(d, u, day_=1., sut=0., vo=0., net=False, a=1.):
    """Mặt cắt: băng, hồ dưới băng, nền đá. day_ là lượng nước còn trong hồ."""
    P = mat_bang(sut)
    if net:
        d.line("F4F8FF", 13, *P, a=a)
        d.line("F4F8FF", 13, *[(x, day_bang(x)) for x in range(-10, 1100, 20)], a=a)
        return
    d.shape("F6FCFF/BFE4F2/78B8D8", *P, (1090, 1700), (-10, 1700), a=a)
    d.line("FFFFFF", 12, *P, a=a)
    for k in range(5):
        y = 1040+92*k
        d.line("FFFFFF", 5, *[(x, y+7*sin(x*.01+k)+70*sut*(1-k/6)*exp(-((x-SX)/140)**4)) for x in range(-10, 1100, 30)], a=.45*a)
    B = [(x, day_bang(x)) for x in range(-10, 1100, 20)]
    d.shape("5A4A46/2E2628", *B, (1090, 1930), (-10, 1930), a=a)
    d.line("8A7468", 9, *B, a=a)
    for i in range(24):
        d.oval("7A6660", 1080*rnd(i, 5), 1640+260*rnd(i, 6), 8+14*rnd(i, 7), a=.6*a)
    ho(d, u, day_, a)


def ho(d, u, v=1., a=1.):
    w, h = 165, 118*max(.12, v)
    y1 = day_bang(SX)+26
    P = [(SX-w, y1-16)]+[(SX+w*cos(pi-pi*i/20), y1-16-h*sin(pi*i/20)) for i in range(21)]+[(SX+w, y1-16), (SX+w*.6, y1+20), (SX-w*.6, y1+20)]
    d.shape("12385A", *[(SX+(x-SX)*1.05, y1+(y-y1)*1.05) for x, y in P], a=a)
    d.shape("4AC8F0/1A78B8", *P, a=a)
    for i in range(3):
        x = SX-80+70*i
        d.line("CFF4FF", 6, (x, y1-34-10*i*(v > .4)), (x+44, y1-34-10*i*(v > .4)), a=.7*a)


def khoi(d, i, x, y, s, r=0., a=1.):
    """Khối băng góc cạnh, đáy ở (x, y)."""
    with d.group(x, y, r, s):
        h = 200+70*rnd(i, 11)
        w = 80+34*rnd(i, 12)
        P = [(-w, 30), (-w*.9, -h*.55), (-w*.3, -h), (w*.5, -h*.86), (w, -h*.3), (w*.9, 30)]
        d.shape("2A5A78", *[(px*1.05, py*1.03) for px, py in P], a=a)
        d.shape("F0FBFF/A8D8EC", *P, a=a)
        d.shape("8CC4DE", (w*.5, -h*.86), (w, -h*.3), (w*.9, 30), (w*.2, 30), (w*.1, -h*.4), a=.85*a)
        d.line("FFFFFF", 6, (-w*.3, -h), (w*.1, -h*.4), (w*.2, 30), a=.8*a)


def vo_bang(d, u, f=1., x=VX, y=MAT, s=1., a=1.):
    """Cụm khối băng bị hất lên tại chỗ nước thoát."""
    for i, (dx, r, k) in enumerate(((-84, -.38, .52), (84, .42, .50), (-34, -.14, .68), (42, .12, .80), (4, .30, .44))):
        g = ease(f, i*.12, i*.12+.45)
        if g > 0:
            khoi(d, i, x+dx*s, y+18*s, s*k*g, r*g, a)


def duong_nuoc(k=40):
    """Đường nước từ hồ, men đáy, dốc lên chỗ thoát."""
    P = [(SX+130, day_bang(SX+130)-10)]
    for x in range(400, 641, 20):
        P.append((x, day_bang(x)-13))
    P += [(668, 1500), (686, 1380), (696, 1220), (VX, 1080), (VX, MAT)]
    return tuple(P[:-5]+smooth(P[-6:], 6)[1:])


TREN = tuple((x, MAT-6+5*sin(x*.05)) for x in range(VX, 961, 20))
XUONG = ((960, MAT), (972, 1100), (965, 1260), (985, 1420), (990, 1560))


def chay(d, u, P, f, w=34, a=1., v=.5):
    if f <= .01:
        return
    Q = part(P, f)
    d.line("0E3A5A", w+13, *Q, a=a)
    d.line(NUOC, w, *Q, a=a)
    n = 9
    for i in range(n):
        t = (u*v+i/n) % 1
        if t < f:
            d.oval("DFF8FF", *on(P, t), w*.20, a=.9*a)


def nguoi(d, x, y, h=50, a=1., c="E8583A"):
    with d.group(x, y, 0, h/100):
        d.line("14283E", 26, (-9, -40), (-11, 0), a=a)
        d.line("14283E", 26, (9, -40), (11, 0), a=a)
        rrect(d, c, -21, -80, 42, 48, 15, a=a)
        d.oval("F2C8A0", 0, -92, 14, a=a)
        d.line(c, 13, *arc(0, -93, 14, pi, tau), a=a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("14283E", 30, *P, a=.85*a)
        d.oval("14283E", 0, 56, 19, a=.85*a)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)


def giay(d):
    d.rect("24486A/1C3A58/142A42", 0, 0, 1080, 1920)
    for i in range(19):
        d.line("9AC8E8", 3, (60*i, 640), (60*i, 1920), a=.14)
    for i in range(23):
        d.line("9AC8E8", 3, (0, 640+60*i), (1080, 640+60*i), a=.14)
