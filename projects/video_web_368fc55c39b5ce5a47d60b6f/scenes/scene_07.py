from ..chung import *


def khung7(img, add, u, D):
    sang, von, tai, tang, nhay, ep, tim = at(7, "đèn sáng"), at(7, "chín vôn"), at(7, "Nó vừa"), at(7, "tăng tải"), at(7, "nhấp nháy"), at(7, "Có thể"), at(7, "nhưng họ")
    lap = 1.
    if u > tang+.6:
        lap = .35+.65*abs(sin(u*9)*sin(u*5.3+1))
    s0 = ease(u, sang-.3, sang)
    with vector_layer(img) as d:
        xuong(d, u)
        vom(d, day=.9, u=u, rung_=win(u, tang+.3, tang+1, .15))
        day_dien(d)
        den(d, s0*lap, u)
        w = ease(u, 0, .4)
        P = list(DAY1[::-1])+list(DAY2)
        for i in range(12):
            t = (u*.22+i/12) % 1
            e_(d, *on(P, t), 1.05, w*(1 if .02 < t < .98 else 0))
        n = 0
        for i in range(5):
            t0 = tai+.35*i if i < 3 else tang+.1+.35*(i-3)
            f = ease(u, t0, t0+.4)
            x, y = cho_can(i)
            if f > 0:
                can(d, x, y-300*(1-f)**2, .92, f)
        tam_ke(d, ease(u, tai-.3, tai))
        k = win(u, ep, D+1, .4)
        if k > 0:
            q = pi*1.727
            x, y = CX+335*cos(q), CY+335*sin(q)
            X, Y = 830, 1610
            d.line("FFFFFF", 7, (x+20, y+40), (X, Y-130), a=k)
            ring(d, "FFFFFF", 9, x, y, 46, a=k)
            d.oval("16120F", X, Y, 150, a=k)
            p = 7+5*sin(u*9)
            for g in (-1, 1):
                for j in range(3):
                    d.oval(VANG, X+g*(30+p), Y-60+60*j, 29, a=k)
                d.shape("A9A299", (X+g*(60+p), Y-104), (X+g*110, Y-80), (X+g*126, Y+60), (X+g*(60+p), Y+110), a=.55*k)
            ring(d, "FFFFFF", 11, X, Y, 150, a=k)
            hoi(d, 560, 1640, 1.15*pop(u, tim), 1, VANG)
    lab(img, "9 V", 250, 1600, 104, DEN, ease(u, von, von+.3), black=True)
