"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

HONG, LA, KEM = "F39BFF", "A6F06A", "FFF2D8"
JPL = "Ảnh radar: NASA/JPL-Caltech"
PHO = tuple((x*1080/425, y*1920/756) for x, y in ((165, 440), (250, 500), (330, 560), (425, 640)))


def nen(d, u=0):
    bg(d, "15123C/241C5E/2E2A6E", [("6A4AC8", 540, 1150, 700, .26)])


def mo(d, h=760, a=.80):
    mo_tren(d, h, a, "0C0A26")


def ve_tinh(d, s=1):
    with d.group(0, 0, 0, s):
        for sg in (-1, 1):
            d.line("0A0820", 16, (sg*50, 0), (sg*90, 0))
            rrect(d, "0A0820", 90 if sg > 0 else -270, -46, 180, 92, 8)
            d.rect("4A78D8/2C4A98", 98 if sg > 0 else -262, -38, 164, 76)
            for i in range(1, 4):
                d.line("9CC0FF", 4, (sg*(90+44*i), -38), (sg*(90+44*i), 38), a=.7)
        rrect(d, "0A0820", -58, -62, 116, 124, 16)
        rrect(d, "FFD98A/C89448", -49, -53, 98, 106, 10)
        d.line("0A0820", 14, (0, 60), (0, 96))
        d.oval("0A0820", 0, -110, 122, 40)
        d.oval("F4F0FF/A8A0D8", 0, -110, 112, 31)
        d.line("0A0820", 12, (0, -62), (0, -84))


def nha(d, x, y, w, h, c="E8DCC0", cua=1):
    d.rect("0A0820", x-7, y-h-7, w+14, h+7)
    d.rect(c+"/"+tone(c, -.25), x, y-h, w, h)
    for i in range(int(w//46)):
        for j in range(int(h//64)):
            d.rect("FFD070" if cua and rnd(i+x, j) > .45 else "5A5480", x+14+46*i, y-h+18+64*j, 22, 34)


def tan_la(d):
    d.line("0A0820", 60, (0, 190), (0, 40))
    d.line("7A5A48", 44, (0, 190), (0, 40))
    for x, y, r in ((-150, 0, 95), (150, 0, 95), (-70, -90, 110), (80, -95, 110), (0, 10, 120)):
        d.oval("0A0820", x, y, r+9)
    for i, (x, y, r) in enumerate(((-150, 0, 95), (150, 0, 95), (-70, -90, 110), (80, -95, 110), (0, 10, 120))):
        d.oval(("4AA04A", "5AB24E", "6AC45A")[i % 3], x, y, r)
    for a, b in (((0, 60), (-120, -40)), ((0, 40), (120, -50)), ((0, 20), (-30, -140)), ((0, 10), (60, -130)), ((-70, 0), (-180, 10)), ((70, 0), (180, 10))):
        d.line("7A5A48", 12, a, b)
    for i in range(70):
        t, q = tau*rnd(i), sqrt(rnd(i, 1))
        x, y = 215*q*cos(t), -40+130*q*sin(t)
        r = pi*rnd(i, 2)
        d.line("A6F06A" if i % 3 else "2E7A3A", 13, (x-13*cos(r), y-13*sin(r)), (x+13*cos(r), y+13*sin(r)))


def cay(d, u, s=1, song=True):
    stamp(d, tan_la, 0, 0, s, .015*sin(u*1.4))
    if song:
        for i in range(6):
            t = (u*.6+i/6) % 1
            b = -pi/2+(i-2.5)*.5
            p = ((90+170*t)*cos(b), -40+(90+130*t)*sin(b))
            d.line(LA, 11, p, (p[0]+34*cos(b), p[1]+34*sin(b)), a=1-t)
