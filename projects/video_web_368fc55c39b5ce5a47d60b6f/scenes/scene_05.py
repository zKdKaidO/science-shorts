from ..chung import *


def khung5(img, add, u, D):
    ddich, tt, bo, kenh, cang, bochung = at(5, "có dung dịch"), at(5, "Tưởng tượng"), at(5, "một bên là"), at(5, "bên cạnh"), at(5, "Càng nhiều"), at(5, "Ở đây")
    pho = ease(u, tt, bo+.3)*(1-ease(u, bochung-.4, bochung+.4))
    nuoc = ease(u, ddich-.3, ddich+1.2)
    them = ease(u, cang, cang+1.2)
    vien = ease(u, at(5, "những bờ")-.2, at(5, "những bờ")+.7)
    with vector_layer(img) as d:
        xi_mang(d, u)
        if pho > 0:
            d.rect("5E8A5A/4A7248", 0, 760, 1080, 1000, a=pho)
        for b, P in enumerate(NHANH):
            phu = b >= 3
            f = nuoc if not phu else max(.0, min(1, nuoc*(.45)+them*.6))
            if phu and b % 2 == 0:
                f = nuoc*(1 if pho < .01 and them > .9 else them)
            Q = [(x, y+58) for x, y in P] if not phu else [(x+56, y) for x, y in P]
            if f > 0:
                d.line("1F5E88", 66, *part(Q, f), a=.95)
                d.line(LAM, 52, *part(Q, f), a=.95)
                for i in range(5 if not phu else 2):
                    t = (i/5+u*.05+b*.1) % 1
                    if t < f:
                        x, y = on(Q, t)
                        if pho > .5:
                            d.shape("FFFFFF", (x-20, y-4), (x+20, y-4), (x+10, y+9), (x-10, y+9), a=pho)
                        else:
                            c = "FF9A5A" if i % 2 else "BFE8FF"
                            d.oval("123A5A", x, y, 18)
                            d.oval(c, x, y, 15)
                            d.line("123A5A", 4, (x-7, y), (x+7, y))
                            if i % 2:
                                d.line("123A5A", 4, (x, y-7), (x, y+7))
        for b, P in enumerate(NHANH):
            c = blend(VANG, "5A5550", pho)
            d.line(tone(c, -.4), 52, *P)
            d.line(c, 38, *P)
            if pho > 0:
                dashp(d, "FFE9A0", 5, P, a=pho, on=2, off=2)
                for i in range(4 if b < 3 else 1):
                    t = (u*.10+i/4+b*.17) % 1
                    x, y = on(P, t)
                    x2, y2 = on(P, t+.02)
                    with d.group(x, y, atan2(y2-y, x2-x)):
                        rrect(d, ("F0604A", "F4F0E8", "6DB8F0")[i % 3], -21, -12, 42, 24, 8, a=pho)
                        d.rect("1A2A3A", 2, -8, 9, 16, a=pho)
            else:
                for i in range(4 if b < 3 else 1):
                    e_(d, *on(P, (u*.12+i/4+b*.17) % 1), .95)
        if pho > 0:
            for i in range(26):
                x, y = 60+960*rnd(i, 3), 800+930*rnd(i, 4)
                if min(hypot(x-p[0], y-p[1]-20) for P in NHANH for p in P[::3]) > 92:
                    d.rect("2A2422", x-24, y-24, 52, 52, a=.5*pho)
                    d.rect(("E8D8B8", "D88A6A", "C8D0D8")[i % 3], x-26, y-30, 48, 48, a=pho)
        if vien > 0:
            for b, P in enumerate(NHANH):
                Q = [(x, y+28) for x, y in P] if b < 3 else [(x+27, y) for x, y in P]
                d.line("FFFFFF", 26, *part(Q, vien), a=.30)
                d.line("FFFFFF", 12, *part(Q, vien), a=.95)
