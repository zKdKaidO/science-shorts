from ..chung import *


def khung8(img, add, u, D):
    voi, dua, no, chuyen, lam_, de_, khop = at(8, "đứng bên"), at(8, "vừa đưa"), at(8, "Nó nhận"), at(8, "rồi chuyển"), at(8, "làm thay"), at(8, "Và để"), at(8, "đổi xem")
    g = ease(u, no-.3, no+.4)
    h = ease(u, de_-.3, de_+.4)
    with vector_layer(img) as d:
        nen(d, u, .85*(1-.5*h) if g > .5 else .3)
        if g < 1:
            with d.group(-1150*g, 0):
                am_ = .5+.5*sin(u*1.1)
                c = blend("6AC8FF", "FF8A6A", am_)
                x = 560
                j = 6*sin(u*9)
                d.shape(c, (x-34, 1010), (x+34, 1010), (x+30+j, 1330), (x-30+j, 1330), a=.9)
                d.line("FFFFFF", 9, (x-12, 1020), (x-10+j, 1320), a=.7)
                for i in range(12):
                    t = (u*1.3+i/12) % 1
                    q = -2.8+2.5*rnd(i)
                    d.oval(c, x+230*t*cos(q), 1340+150*t*sin(q)+260*t*t, 13*(1-t)+3, a=1-t)
                for cc, e in (("0C0A20", 16), ("B8C4D8", 0)):
                    d.line(cc, 92+e, (980, 1060), (980, 860), (640, 860), a=1)
                    d.line(cc, 92+e, (610, 860), (560, 890), (560, 990), a=1)
                d.line("FFFFFF", 13, (640, 836), (960, 836), a=.6)
                with d.group(790, 780, .5*sin(u*1.1)):
                    rrect(d, "0C0A20", -100, -34, 200, 56, 26)
                    rrect(d, blend("6AC8FF", "FF6A4A", am_), -90, -25, 180, 38, 18)
                s = "F2B48C"
                e_ = ease(u, dua-.5, dua+.2)
                X, Y = mix(-420, 0, e_), 60
                for cc, e in ((tone(s, -.55), 14), (s, 0)):
                    than(d, cc, [(X-60, 1560), (X+200, 1500), (X+400, 1430)], (170+e, 170+e, 160+e))
                    for i in range(4):
                        than(d, cc, [(X+400, 1385+34*i), (X+560, 1366+32*i), (X+700-26*abs(i-1.4), 1372+34*i)], (52+e, 48+e, 38+e))
                    than(d, cc, [(X+330, 1390), (X+430, 1320), (X+520, 1300)], (60+e, 54+e, 40+e))
        if g > 0 and h < 1:
            with d.group(1150*(1-g)-1150*h, 0):
                rrect(d, "0C0A20", 30, 800, 1020, 800, 50)
                rrect(d, "4A4690/2E2A60", 46, 816, 988, 768, 38)
                m = ease(u, lam_, de_-.2)
                w = ease(u, chuyen, de_-.3)
                glow(d, "FF6A4A", 260, 1090, 250, .75*(1-.45*m))
                glow(d, "5AB8FF", 830, 1090, 250, .75*(1-.45*m))
                P = smooth([(200, 1000), (540, 930), (880, 1000), (900, 1180), (540, 1240), (180, 1180), (200, 1000)], 12)
                d.line("0C0A20", 74, *P)
                d.line("7A78C8", 56, *P)
                for i in range(16):
                    t = (i/16+.10*w*(u-chuyen) if u > chuyen else i/16) % 1
                    x, y = on(P, t)
                    d.oval(blend("FF7A5A", "6AC8FF", max(0, min(1, mix((x-200)/680, .5, .5*m)))), x, y, 21)
                hang(d, u, x0=130, n=9, dx=103, y=1500, s=.36, nguoc=False)
                ring(d, "FFFFFF", 11, 260, 1090, 60+8*sin(u*6), a=win(u, no, chuyen, .3))
        if h > 0:
            with d.group(1150*(1-h), 0):
                de(d)
                ng = u > khop+.5
                hang(d, u, nguoc=ng)
                x = 700+30*(u-de_)*(1 if not ng else 0)-(80*(u-khop-.5)-0 if ng else 0)
                cham(d, x, 1190+10*sin(u*5), 44)
                k = ease(u, khop-.2, khop+.3)
                sw = ease(u, khop+.3, khop+.9)
                for i, c in enumerate((VANG, XANH)):
                    q = pi*sw
                    X = 540+(-150 if i == 0 else 150)*cos(q)
                    Y = 880+(-60 if i == 0 else 60)*sin(q)
                    d.oval("0C0A20", X, Y, 84*k)
                    d.oval(c, X, Y, 72*k)
                arr(d, "FFFFFF", 16, (480, 880), (600, 880), a=k*(1-sin(pi*sw)))
