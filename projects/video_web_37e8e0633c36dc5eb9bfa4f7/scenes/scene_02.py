from ..chung import *


def khung2(img, add, u, D):
    ve, dg, ct, md = at(2, "bạn thử"), at(2, "đường nước"), at(2, "Có một"), at(2, "Mặt đất")
    tren = at(2, "nằm ngay trên")
    with vector_layer(img) as d:
        giay(d)
        f1 = ease(u, .1, ve+.4)
        P = mat_bang()
        d.line("F4F8FF", 13, *part(P, f1))
        B = [(x, day_bang(x)) for x in range(-10, 1100, 20)]
        d.line("F4F8FF", 13, *part(B, f1))
        f2 = ease(u, ve+.2, dg)
        if f2 > 0:
            H = arc(SX, DAY+4, 165, pi, tau, 118)
            d.line("5AD0F4", 15, *part(H, f2))
            for i in range(4):
                d.line("5AD0F4", 9, (SX-110+30*i, DAY-14-18*i), (SX+40+20*i, DAY-14-18*i), a=.8*ease(f2, .6, 1))
        f3 = ease(u, dg, ct)
        Q = [(x, day_bang(x)-34) for x in range(430, 1000, 20)]
        if f3 > 0:
            dashp(d, "5AD0F4", 12, Q, 1-.6*ease(u, md, md+.5), f=f3)
        x, y = (on(P, f1) if f1 < 1 else (on(arc(SX, DAY+4, 165, pi, tau, 118), f2) if f2 < 1 else on(Q, f3)))
        k = 1-ease(u, ct, ct+.4)
        with d.group(x, y, .6):
            d.shape("14283E", (0, 0), (-28, -60), (-28, -330), (28, -330), (28, -60), a=k)
            d.shape(HO, (-20, -62), (-20, -322), (20, -322), (20, -62), a=k)
            d.shape("F4E4C8", (0, -8), (-20, -60), (20, -60), a=k)
        e = ease(u, tren-.2, tren+.6)
        if e > 0:
            R = [(x, MAT-20+8*sin(x*.05+u*2)) for x in range(600, 981, 12)]
            glow(d, HO, 790, MAT-10, 260, .5*e)
            d.line(HO, 30, *part(R, e))
            ring(d, "FFFFFF", 10, 790, MAT-10, 260, 92, a=e*(.7+.3*sin(u*5)))
            arr(d, "FFFFFF", 12, (790, 1300), (790, 1110), a=ease(u, tren+.5, tren+1))
