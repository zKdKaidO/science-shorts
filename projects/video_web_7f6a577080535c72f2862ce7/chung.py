"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

STAN = "Ảnh: David Stanley, CC BY 2.0"
HONG = "FF8FB4"
BAC = "86EBC2"
DUONG = "FFB054"
AM = "7CC8FF"


def phong(d, u, ban=1500):
    d.rect("3A3468/2A2852/1A1B3A", 0, 0, 1080, 1920)
    glow(d, "8A7FD0", 540, 900, 760, .30)
    if ban:
        d.rect("6B4A3A/3E2A26", 0, ban, 1080, 1920-ban)
        d.rect("A87A5C", 0, ban, 1080, 8, a=.8)


def giay(d, x, y, w, h, a=1.):
    d.rect("0A0A1C", x+12, y+16, w, h, a=.4*a)
    d.rect("FBF5E4/EADFC6", x, y, w, h, a=a)
    n = round(w/58)
    for i in range(1, n):
        d.line("5F8FC0", 4, (x+w*i/n, y), (x+w*i/n, y+h), a=.75*a)
    m = round(h/58)
    for i in range(1, m):
        d.line("5F8FC0", 4, (x, y+h*i/m), (x+w, y+h*i/m), a=.75*a)


def coc(d, x, y, w, h, u, a=1.):
    """Cốc nước. (x, y) là tâm miệng cốc."""
    P = [(x-w/2+14+(w-28)*i/24, y+90+5*sin(i*.8+u*2.2)) for i in range(25)]
    d.shape("9FDDEC", *P, (x+w/2-26, y+h-16), (x-w/2+26, y+h-16), a=.34*a)
    d.line("FFFFFF", 7, *P, a=.95*a)
    d.line("FFFFFF", 16, (x-w/2, y), (x-w/2+20, y+h), (x+w/2-20, y+h), (x+w/2, y), a=.85*a)
    d.line("9FDDEC", 6, (x-w/2, y), (x-w/2+20, y+h), (x+w/2-20, y+h), (x+w/2, y), a=.9*a)
    d.line("FFFFFF", 14, (x-w/2+52, y+140), (x-w/2+62, y+h-110), a=.55*a)


def tam(d, x, y, w, h, u, con=1., vien=0., mau="FFF2C8", a=1.):
    """Tấm trong suốt, con là phần chưa rã 0..1."""
    if con <= .02:
        return
    P = []
    for i in range(72):
        q = i*tau/72
        e = 3.2
        cx = abs(cos(q))**(2/e)*(1 if cos(q) > 0 else -1)
        cy = abs(sin(q))**(2/e)*(1 if sin(q) > 0 else -1)
        k = con**.6*(1-.28*(1-con)*rnd(i//3)-.10*(1-con)*rnd(i, 3))
        P.append((x+w/2*cx*k+6*sin(u*.9), y+h/2*cy*k+5*sin(u*1.2+1)))
    d.shape(mau, *P, a=.36*a*min(1, con*3))
    d.line("C98A3A", 13, *P, P[0], a=.55*a*min(1, con*2))
    d.line(blend("FFFFFF", "FFC46B", vien), 7+4*vien, *P, P[0], a=a*min(1, con*2))
    d.line("FFFFFF", 8, (x-w*.32*con, y-h*.30*con), (x-w*.10*con, y-h*.36*con), a=.8*a*con)


def soi(d, x, y, r, s, c, u, k=0, a=1., dau=True):
    """Một phân tử: đoạn sợi có ba chỗ mang điện."""
    with d.group(x, y, r, s):
        P = [(-88+22*i, 15*sin(i*1.15+u*2.1+k)) for i in range(9)]
        d.line(tone(c, -.5), 25, *P, a=a)
        d.line(c, 17, *P, a=a)
        if dau:
            for i in (0, 4, 8):
                px, py = P[i]
                d.oval(tone(c, -.5), px, py, 21, a=a)
                d.oval(tone(c, .35), px, py, 17, a=a)
                d.line("2A1F3A", 5, (px-9, py), (px+9, py), a=a)
                if c == HONG:
                    d.line("2A1F3A", 5, (px, py-9), (px, py+9), a=a)


def ion(d, x, y, c, s=1., a=1.):
    ball(d, c, x, y, 23*s, a)
    d.line("20203A", 5*s, (x-11*s, y), (x+11*s, y), a=a)
    if c == DUONG:
        d.line("20203A", 5*s, (x, y-11*s), (x, y+11*s), a=a)


def mang(cot=5, hang=5, x0=170, y0=830, dx=185, dy=165):
    """Vị trí phân tử trong mạng ghép: hồng nằm ngang, bạc hà nằm dọc."""
    out = []
    for j in range(hang):
        for i in range(cot):
            out.append((x0+dx*i, y0+dy*j, HONG if (i+j) % 2 else BAC, 0 if (i+j) % 2 else pi/2))
    return tuple(out)


def noi(d, x, y, a=1., s=1.):
    glow(d, "FFF0B0", x, y, 46*s, .7*a)
    d.oval("FFF6D0", x, y, 12*s, a=a)


def lup(d, x, y, r, a=1.):
    d.line("1A1428", 46, (x+r*.75, y+r*.75), (x+r*1.6, y+r*1.6), a=a)
    d.line("E89A4A", 30, (x+r*.78, y+r*.78), (x+r*1.57, y+r*1.57), a=a)
    d.oval("FFFFFF", x, y, r, a=.16*a)
    ring(d, "1A1428", 34, x, y, r, a=a)
    ring(d, "F6E3B4", 20, x, y, r, a=a)
    d.line("FFFFFF", 9, *arc(x, y, r*.76, pi*1.08, pi*1.42), a=.8*a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("120E22", 28, *P, a=.6*a)
        d.oval("120E22", 0, 56, 17, a=.6*a)
        d.line(c, 17, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
