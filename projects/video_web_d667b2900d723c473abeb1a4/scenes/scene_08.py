from ..chung import *


def khung8(img, add, u, D):
    rut, dat, het, nhung, dau, mong, thoi, day = at(8, "Mình rút"), at(8, "Đặt chúng"), at(8, "cũng hết"), at(8, "Nhưng một chút"), at(8, "đâu có"), at(8, "Một miếng bìa"), at(8, "thổi một"), at(8, "Vậy mà")
    f = ease(u, rut+.2, dat)
    g = ease(u, mong-.3, mong+.4)
    with vector_layer(img) as d:
        nen(d, ban=False)
        Y = 1240
        if g < 1:
            with d.group(0, 0):
                d.rect("5C3A34/2E1C22", 0, Y, 1080, 1920-Y, a=1-g)
                d.line("B4806A", 8, (0, Y), (1080, Y), a=1-g)
                h = 14*(1-ease(u, dat-.3, dat+.1))
                dong(d, 290, Y-h, .98, T0+u, 1-g)
                dong(d, 790, Y, .98, T0+u, 1-g)
                if f < 1:
                    bia(d, mix(290, -260, f), Y)
                q = ease(u, dat+.2, dat+.8)*(1-g)
                L = 300+300*ease(u, dat+.2, mong)
                e = ease(u, nhung-.1, nhung+.3)
                vach(d, 150, 1450, L, 66, a=q, sang=e)
                vach(d, 150, 1580, L, 0, a=q)
                ring(d, "FFFFFF", 9, 150+L+33, 1450, 74+5*sin(u*6), a=e*(1-g))
                k = ease(u, het-.3, het+.2)*(1-e)
                d.line("FFFFFF", 12, (500, 1010), (580, 1010), a=k*q)
                d.line("FFFFFF", 12, (500, 1046), (580, 1046), a=k*q)
                w = win(u, dau, mong, .3)
                carr(d, HONG, 15, 890, 1520, 70, -.4, -pi*1.5, a=w)
                d.line(HONG, 18, (830, 1580), (950, 1460), a=w)
        if g > 0:
            v = ease(u, thoi, thoi+.5)*(1-ease(u, day-.4, day+.3))
            z = ease(u, day-.4, day+.5)
            x, y, r = 540+190*sin((u-thoi)*3.2)*v, 1120-150*v+60*sin((u-thoi)*5)*v, .5*sin((u-thoi)*4)*v
            for i in range(5):
                P = [(60+(u*420+i*170) % 800+q, 960+90*i+20*sin(q*.03+u*5)) for q in range(0, 260, 14)]
                d.line("FFFFFF", 8, *P, a=.55*v*g)
            with d.group(x, y, r, mix(1, 1.55, z)):
                hh = mix(26, 60, z)
                d.rect("4A3420", -256, -hh/2-5, 512, hh+10, a=g)
                d.rect("F0DDB0/C8A878", -250, -hh/2, 500, hh, a=g)
            e = ease(u, day+.2, day+.7)
            if e > 0:
                for s in (-1, 1):
                    d.line("FFFFFF", 8, (944, 1120+s*46), (1010, 1120+s*46), a=e)
                d.line("FFFFFF", 8, (977, 1074), (977, 1166), a=e)
                t = at(8, "thời gian trôi")
                vach(d, 190, 1450, 600, 66, a=e, sang=ease(u, t-.2, t+.3))
                vach(d, 190, 1580, 600, 0, a=e)
    lab(img, "1 mm", 930, 1250, 76, VANG, ease(u, day+.3, day+.8), black=True)
