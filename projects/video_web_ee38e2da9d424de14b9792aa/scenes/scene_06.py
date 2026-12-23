from ..chung import *


MAUB = ("F08A3C", "5AA8F0", "F4E060", "FFFFFF", "C86AD8", "E85A5A", "7AD8A0", "B88A5A", "F4A8C8", "8A9AF0", "D8D0B8")


def buom_nho(d, c):
    for sg in (-1, 1):
        d.shape(c, (0, 0), (sg*36, -32), (sg*42, -2), (sg*22, 20))
    d.line("3A2018", 6, (0, -14), (0, 16))


def khung6(img, add, u, D):
    ks, so, loai, muc, luc, mm, xa = at(6, "đã khảo sát"), at(6, "hai trăm"), at(6, "mười một loài"), at(6, "Mức điện"), at(6, "lực hút"), at(6, "vài milimét"), at(6, "còn xa hơn")
    g = ease(u, at(6, "Khi xét")-.3, at(6, "Khi xét")+.5)
    with vector_layer(img) as d:
        vuon(d, u)
        if g < 1:
            with d.group(0, 1300*g):
                m = ease(u, loai-.2, loai+.6)
                e = ease(u, muc, muc+.8)
                for i in range(11):
                    x = 150+196*(i % 5) if i < 10 else 540
                    if i >= 10:
                        x = 540
                    y = 850+250*(i//5)
                    # mỗi loài một màu, phía sau là các cá thể cùng loài
                    if m < 1:
                        n = 25
                        for j in range(n):
                            t = ks-.3+1.6*rnd(i*31+j, 3)
                            k = ease(u, t, t+.25)
                            if k > 0:
                                X = mix(40+1000*rnd(i*31+j), x, m)
                                Y = mix(740+900*rnd(i*31+j, 1), y, m)
                                q = .5+.5*sin(u*9+j)
                                stamp(d, buom_nho, X, Y, .12+.88*q, 0, 1, k*(1-m), (MAUB[i],))
                    if m > 0:
                        buom(d, x-14, y+30, .36*m, .6+.4*sin(u*5+i), 0, MAUB[i], soi=False)
                        if e > 0:
                            n = 1+int(5*rnd(i, 7))
                            for j in range(n):
                                dau_(d, x-62+28*j, y+96, 13*ease(e, j/6, j/6+.3)+.1, True)
        if g > 0:
            with d.group(0, -1300*(1-g)):
                f = ease(u, luc-.1, mm+.1)
                f2 = ease(u, xa-.2, xa+.4)
                x0 = 210
                # khe nằm ngang: nhị bên trái, bướm bên phải, thước dưới
                rrect(d, "0E3A2C", 40, 830, 1000, 520, 40, a=.45)
                d.line("F4E8A0", 28, (-20, 1240), (150, 1100))
                d.oval("8A6010", 160, 1090, 72, 58)
                d.oval("E8B428", 160, 1086, 62, 48)
                for i, (dx, dy) in enumerate(((30, -40), (46, 26), (-10, -52))):
                    hat(d, 160+dx, 1086+dy, 22)
                xb = mix(700, 930, f2)
                than(d, "2E1C14", [(xb+90, 850), (xb+60, 1080), (xb+110, 1340)], (120, 170, 120))
                than(d, "4A3428", [(xb+94, 850), (xb+66, 1080), (xb+114, 1340)], (100, 146, 100))
                for i in range(13):
                    y = 880+34*i
                    d.line("8A6A50", 7, (xb+10+30*abs(i/6-1)**2, y), (xb-26+30*abs(i/6-1)**2, y-10))
                for i in range(4):
                    dau_(d, xb+70, 930+92*i, 24, True)
                x = mix(x0+14, xb-34, f)
                hat(d, x, 1080-60*sin(pi*f)*(1-f2), 30, 1, u)
                for i in range(5):
                    t = i/5
                    if t < f:
                        d.oval(PHAN, mix(x0+14, x, t), 1080-60*sin(pi*f*t)*(1-f2), 8, a=.6*t)
                rrect(d, "FFFFFF", 60, 1420, 960, 130, 14)
                for i in range(41):
                    xx = 230+20*i-0
                    if xx < 1000:
                        d.line("22384A", 5, (xx, 1420), (xx, 1450 if i % 5 else 1484))
                e = ease(u, mm-.2, mm+.3)
                d.line("E8453A", 16, (230, 1396), (mix(230, xb-34, e), 1396), a=e)
                for xx in (230, mix(230, xb-34, e)):
                    d.line("E8453A", 12, (xx, 1372), (xx, 1420), a=e)
    lab(img, "269 con, 11 loài", 540, 1560, 66, "FFFFFF", ease(u, loai, loai+.4)*(1-g), black=True)
    lab(img, "vài milimét", 540, 1520, 56, "22384A", ease(u, mm, mm+.4)*g, black=True)
