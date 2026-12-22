from ..chung import *


def khung7(img, add, u, D):
    tan, nhieu, mot, rung, thay, hai, ly = at(7, "Trong tán"), at(7, "khiến sóng đổi"), at(7, "trước khi"), at(7, "Rừng ở đây"), at(7, "Bạn thấy"), at(7, "Hai nơi"), at(7, "vì hai lý do")
    if u < tan-.1 or rung-.1 <= u < thay-.1:
        a, b = (-1, tan+1) if u < tan else (rung-1.1, thay+1)
        anh(img, "rung.jpg", u, a, b, JPL, zoom=(1.0, 1.10) if u < tan else (1.12, 1.2))
        with vector_layer(img) as d:
            mo(d)
        return
    if u >= thay-.1:
        with vector_layer(img) as d:
            nen(d, u)
        w = 470
        for x, f, cr in ((285, "rung.jpg", (0, .10, 1, .75)), (795, "pho1.jpg", (.25, .45, 1, .9375))):
            the(img, f, u, thay-.4, D+1, JPL, y=1010, w=w, crop=cr, zoom=(1, 1), nen=False, x=x)
        with vector_layer(img) as d:
            e = ease(u, hai, hai+.4)
            for x in (285, 795):
                h = 543/2
                P = [(x-w/2, 1010-h), (x+w/2, 1010-h), (x+w/2, 1010+h), (x-w/2, 1010+h), (x-w/2, 1010-h)]
                d.line(LA, 14, *P, a=e)
            q = ease(u, ly-.6, ly+.1)
            if q > 0:
                with d.group(285, 1520, 0, q):
                    cay(d, u, .62)
                with d.group(795, 1520, 0, q):
                    for i, (x, r) in enumerate(((-130, .5), (0, -.4), (130, .2))):
                        with d.group(x, 60, r):
                            rrect(d, "0A0820", -58, -66, 116, 132, 8)
                            rrect(d, "E8DCC0", -50, -58, 100, 116, 4)
                            d.rect("B09C7A", -50, -58, 16, 116)
                    for i in range(5):
                        t = (u*.6+i/5) % 1
                        b = -pi/2+(i-2)*.55
                        p = ((i-2)*60+150*t*cos(b), -20+150*t*sin(b))
                        d.line(LA, 11, p, (p[0]+36*cos(b), p[1]+36*sin(b)), a=1-t)
        return
    with vector_layer(img) as d:
        nen(d, u)
        d.rect("1A2A2A", 0, 1700, 1080, 220)
        with d.group(540, 1400, 0, 1.55):
            cay(d, u, 1, song=False)
        P = [(-20, 660), (330, 1080), (560, 1010), (470, 1230), (720, 1180), (640, 1360), (800, 1060), (1010, 660)]
        S_ = []
        for p, q in zip(P, P[1:]):
            S_ += [mix2(p, q, i/8) for i in range(8)]
        S_.append(P[-1])
        f = ease(u, tan+.6, nhieu+.6)*.78+.22*ease(u, mot, mot+1)
        Q = part(S_, f)
        d.line("FFFFFF", 36, *Q, a=.2)
        d.line("FFFFFF", 12, *Q)
        for p in P[1:-1]:
            i = P.index(p)*8/len(S_)
            if f > i:
                ring(d, LA, 9, *p, 32+5*sin(u*7), a=1)
        for i in range(8):
            t = (u*.5+i/8) % 1
            b = tau*i/8
            e = ease(u, nhieu, nhieu+.5)
            d.line(LA, 9, (560+(120+260*t)*cos(b), 1190+(120+260*t)*sin(b)), (560+(160+260*t)*cos(b), 1190+(160+260*t)*sin(b)), a=.7*e*(1-t))
