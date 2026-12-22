"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

MIS = "Ảnh: Misanthropic One, CC BY 2.0"
CAM = "FFB13D"
VUA = "CFC6B8"
DECK = ((100, 985), (980, 985))
VOM = tuple(smooth([(150, 1370), (260, 1240), (400, 1140), (540, 1105), (680, 1140), (820, 1240), (930, 1370)], 6))
NAN = (((262, 1238), (190, 985)), ((262, 1238), (335, 985)), ((402, 1139), (440, 985)), ((540, 1105), (540, 985)), ((678, 1139), (640, 985)), ((818, 1238), (745, 985)), ((818, 1238), (890, 985)))


def ban_ve(d, u):
    d.rect("2A6AA0/1F5488/163C66", 0, 0, 1080, 1920)
    glow(d, "7FB8E8", 540, 1100, 760, .20)
    for i in range(19):
        d.line("BFE0FF", 4 if i % 4 == 0 else 2, (60*i, 0), (60*i, 1920), a=.16)
    for i in range(33):
        d.line("BFE0FF", 4 if i % 4 == 0 else 2, (0, 60*i), (1080, 60*i), a=.16)


def ke(d, a=1.):
    for x in (150, 930):
        d.shape("0C2038", (x-66, 1440), (x-34, 1372), (x+34, 1372), (x+66, 1440), a=a)
        d.shape("FFFFFF", (x-56, 1434), (x-30, 1378), (x+30, 1378), (x+56, 1434), a=.92*a)
    d.line("FFFFFF", 7, (40, 1444), (1040, 1444), a=.7*a)


def cau(d, w=22, c="FFFFFF", a=1., f=1., vien=True, bo=()):
    """Cây cầu dạng mạng thanh. w là bề rộng thanh."""
    P = [DECK, VOM]+[n for i, n in enumerate(NAN) if i not in bo]
    for lop in ((0, 1) if vien else (1,)):
        for Q in P:
            if f >= 1 or Q is DECK:
                R = Q
            else:
                R = part(Q, f)
            cc = tone(c, -.62) if lop == 0 else c
            d.line(cc, w+(9 if lop == 0 else 0), *R, a=a)
            if Q is VOM or Q is DECK:
                for p in (R[0], R[-1]):
                    d.oval(cc, *p, (w+(9 if lop == 0 else 0))/2, a=a)


def but(d, x, y, r=.5, s=1., mo=0., a=1., nho=1.):
    """Cây bút to, đầu nằm ở (x, y). mo mở vỏ để lộ vòi in. nho là cỡ đầu bút."""
    with d.group(x, y, r, s):
        n = nho
        if mo > 0:
            d.shape("1A1A20", (-24*n, 0), (-34*n, -90), (-62, -170), (-62, -620), (62, -620), (62, -170), (34*n, -90), (24*n, 0), a=a*mo)
            d.shape("AAB4C0/6A7480", (-18*n, -4), (-28*n, -90), (-54, -170), (-54, -612), (54, -612), (54, -170), (28*n, -90), (18*n, -4), a=a*mo)
            d.rect(VUA, -20*n, -560, 40*n, 470, a=a*mo)
            for i in range(9):
                d.oval("9A9082", (rnd(i)-.5)*26*n, -540+50*i, 6, a=a*mo)
        for g in (-1, 1):
            o = g*150*mo
            aa = a*(1-.55*mo)
            d.shape("3A2008", (o, 0), (o+g*22*n, -6), (o+g*74, -150), (o+g*74, -640), (o, -640), a=aa)
            d.shape(CAM+"/D8821E" if g < 0 else "FFC76E/E8952C", (o, -128), (o+g*66, -152), (o+g*66, -632), (o, -632), a=aa)
            d.shape("F4E4C8", (o, -128), (o+g*62, -150), (o+g*20*n, -12), (o, -4), a=aa)
        if mo < .3:
            d.oval("1A1A20", 0, -8, 21*n, 15*n, a=a*(1-mo*3))
            d.rect("FFFFFF", -66, -470, 132, 26, a=.8*a*(1-mo*3))


def ta(d, x, y, w=120, h=92, a=1.):
    rrect(d, "0C1626", x-w/2-5, y-h-5, w+10, h+8, 10, a=a)
    rrect(d, "7E8A98/4E5966", x-w/2, y-h, w, h, 7, a=a)
    d.line("B8C4D2", 6, (x-w*.36, y-h*.72), (x+w*.36, y-h*.72), a=.8*a)
    d.line("2E3844", 6, (x-w*.36, y-h*.30), (x+w*.36, y-h*.30), a=.8*a)


def tai(d, u, t0, dy=0., n=7, hang=2, y=970):
    for j in range(hang):
        for i in range(n):
            f = ease(u, t0+.10*i+.35*j, t0+.10*i+.35*j+.4)
            if f > 0:
                ta(d, 540+(i-(n-1)/2)*124, y-j*98-300*(1-f)**2+dy, 118, 92, min(1, 2*f))


NET1 = tuple([(980, 985)]+[(980-880*i/20, 985) for i in range(1, 21)]+list(smooth([(100, 985), (70, 1100), (90, 1290), (150, 1370)], 6))[1:]+list(VOM)[1:])
