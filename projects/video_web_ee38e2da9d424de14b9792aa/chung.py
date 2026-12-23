"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

BOU = "Ảnh: Denis Bourez, CC BY 3.0"
STO = "Ảnh: rob Stoeltje, CC BY 2.0"
PHAN = "FFE04D"
DUONG, AM = "FF6B5A", "4FA8FF"


def vuon(d, u, ban=0):
    d.rect("BFE8B0/7CC48A/2F7A5C", 0, 0, 1080, 1920)
    mo_tren(d, 940, 0.51, "0E3A2C")
    for i in range(16):
        x, y, r = 1080*rnd(i), 1920*rnd(i, 1), 60+130*rnd(i, 2)
        glow(d, "F4FFD0" if i % 3 else "FFFFFF", x+14*sin(u*.5+i), y, r, .20)
    if ban:
        d.rect("C89468/8A5A3C", 0, ban, 1080, 1920-ban)
        d.rect("F0C89A", 0, ban, 1080, 9)


def hat_goc(d):
    x, y, r, a, q = 0, 0, 10., 1., 0.
    for i in range(10):
        t = q+tau*i/10
        d.line("9A7010", r*.34, (x+r*.8*cos(t), y+r*.8*sin(t)), (x+r*1.3*cos(t), y+r*1.3*sin(t)), a=a)
    d.oval("9A7010", x, y, r*1.08, a=a)
    d.oval(PHAN, x, y, r*.94, a=a)
    d.oval("FFFBD0", x-r*.3, y-r*.32, r*.30, a=.9*a)
    for i in range(5):
        t = q+tau*i/5+.3
        d.oval("D8AC20", x+r*.5*cos(t), y+r*.5*sin(t), r*.13, a=a)


def hat(d, x, y, r=26, a=1., q=0.):
    """Một hạt phấn có gai, dán từ hình đã dựng sẵn."""
    stamp(d, hat_goc, x, y, r/10, q, a=a)


def dau_(d, x, y, r, duong=True, a=1.):
    c = DUONG if duong else AM
    d.oval("FFFFFF", x, y, r*1.16, a=a)
    d.oval(c, x, y, r, a=a)
    d.line("FFFFFF", r*.28, (x-r*.52, y), (x+r*.52, y), a=a)
    if duong:
        d.line("FFFFFF", r*.28, (x, y-r*.52), (x, y+r*.52), a=a)


def buom(d, x, y, s=1., vo=0., r=0., c="F08A3C", a=1., than_="4A3428", soi=True):
    """Bướm nhìn nghiêng, bay sang trái, chân thõng xuống. vo từ -1 (cánh hạ) tới 1 (cánh giơ)."""
    with d.group(x, y, r, s):
        for lop, dx, cc in ((0, 34, tone(c, -.28)), (1, 0, c)):
            ky = mix(-.45, 1, (vo+1)/2)-.08*(1-lop)
            for P, c2 in (((( -20, -20), (-60, -150), (-10, -330), (150, -360), (230, -340), (170, -170), (60, -30)), cc), (((20, -16), (110, -140), (230, -170), (290, -90), (250, 10), (110, 20)), tone(cc, -.10))):
                Q = smooth([(px+dx, py*ky) for px, py in P], 6)
                d.shape("3A2018", *[(qx*1.0+(5 if qx > 60 else -5), qy+(-7 if ky > 0 else 7)) for qx, qy in Q], a=a)
                d.shape(c2, *Q, a=a)
            if lop:
                for k in range(3):
                    d.line("3A2018", 8, (10+20*k, -26*ky), (70+70*k, -290*ky), a=.6*a)
                d.oval("FFF4D8", 170, -300*ky, 26, 26*abs(ky)+3, a=.95*a)
                d.oval("3A2018", 178, -92*ky, 40, 40*abs(ky)+3, a=.9*a)
                d.oval("8FD0F0", 178, -92*ky, 24, 24*abs(ky)+2, a=.95*a)
        for k in range(3):
            d.line("3A2018", 8, *smooth([(-30+34*k, 18), (-60+34*k, 62), (-44+34*k, 112), (-62+34*k, 132)], 5), a=a)
        than(d, "2E1C14", [(-76, -6), (0, 0), (90, 10), (196, 30)], (62, 74, 56, 22), a, 6)
        than(d, than_, [(-76, -6), (0, 0), (90, 10), (194, 29)], (50, 62, 44, 14), a, 6)
        if soi:
            for i in range(20):
                t = i/19
                bx, by = mix(-80, 180, t), mix(-6, 28, t)
                g = 1 if i % 2 else -1
                hh = (36-20*t)*g
                d.line(tone(than_, .35), 4, (bx, by+hh*.6), (bx+10, by+hh*1.25), a=.8*a)
        d.oval("2E1C14", -112, -16, 38, a=a)
        d.oval(than_, -112, -16, 31, a=a)
        d.oval("12100E", -124, -20, 17, a=a)
        d.oval("FFFFFF", -129, -26, 5, a=a)
        for k in (0, 1):
            Q = smooth([(-128, -44), (-170+20*k, -110), (-214+34*k, -150)], 5)
            d.line("2E1C14", 6, *Q, a=a)
            d.oval("2E1C14", *Q[-1], 10, a=a)
        d.line("2E1C14", 6, *smooth([(-136, 4), (-160, 40), (-140, 66), (-118, 54)], 6), a=a)


def hoa(d, x, y, s=1., u=0., a=1., phan=True, bo=-1):
    """Hoa nhìn nghiêng, nhị vươn lên; đầu nhị giữa ở (x, y)."""
    stamp(d, hoa_goc, x, y, s, .02*sin(u*1.3), a=a, args=(phan, bo))


def hoa_goc(d, phan, bo):
    a = 1.
    with d.group():
        d.line("1E5A3A", 34, (0, 420), (10, 1300), a=a)
        d.line("4AA060", 22, (0, 420), (10, 1300), a=a)
        for g, w in ((-1, 330), (1, 330), (-1, 200), (1, 200)):
            P = [(0, 440), (g*w*.5, 420), (g*w*1.1, 210), (g*w*1.3, 70), (g*w*.7, 130), (g*w*.2, 260)]
            Q = smooth(P, 6)
            d.shape("8A2A6A", *[(qx*1.03, qy+4) for qx, qy in Q], a=a)
            d.shape("E070B8/B8489A" if w > 250 else "F49AD0/D060A8", *Q, a=a)
        for i, q in enumerate((-150, -76, 0, 76, 150)):
            top = 26+abs(q)*.22
            d.line("F4E8A0", 12, *smooth([(q*.18, 380), (q*.6, 200), (q, top+16)], 6), a=a)
            d.oval("8A6010", q, top+8, 42, 23, a=a)
            d.oval("E8B428", q, top+6, 36, 18, a=a)
            if phan:
                for j in range(4):
                    if (i, j) == (2, bo):
                        continue
                    hat(d, q-27+18*j, top-9-3*(j % 2), 10, a)


def thuoc(d, x, y, r=0., s=1., a=1., tich=0.):
    """Thước nhựa trong; cạnh dưới đi qua (x, y), tâm ở giữa."""
    with d.group(x, y, r, s):
        rrect(d, "1A4A6A", -426, -106, 852, 112, 14, a=.9*a)
        rrect(d, "9FD8F0", -418, -98, 836, 96, 9, a=.92*a)
        d.rect("E8FAFF", -410, -92, 820, 18, a=.7*a)
        for i in range(41):
            d.line("1A4A6A", 4 if i % 5 else 6, (-400+20*i, -4), (-400+20*i, -26 if i % 5 else -48), a=a)
        for i in range(11):
            k = ease(tich, i/11, (i+1)/11)
            if k > 0:
                dau_(d, -370+74*i, -60, 21*k, False, a)


def vun(d, x, y, r=0., s=1., i=0, a=1.):
    c = ("FFFFFF", "FFE8F0", "E8F4FF")[i % 3]
    with d.group(x, y, r, s):
        P = [(-34, -10), (-6, -22), (36, -12), (30, 12), (-10, 18), (-36, 10)]
        d.shape("5A4A3C", *[(px*1.12, py*1.25) for px, py in P], a=a)
        d.shape(c, *P, a=a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("0E3A2C", 28, *P, a=.8*a)
        d.oval("0E3A2C", 0, 56, 18, a=.8*a)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)


HX, HY = 480, 1330          # đầu nhị giữa của bông hoa trong hình dừng
BX, BY = 540, 1030          # tâm bướm trong hình dừng
