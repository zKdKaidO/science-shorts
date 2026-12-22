from ..chung import *


def khung6(img, add, u, D):
    tren, rieng, doc, nhieu, gam, dong, che = at(6, "Trên chiếc"), at(6, "riêng mũi"), at(6, "Dọc đường"), at(6, "thành nhiều"), at(6, "Gầm được"), at(6, "còn động cơ"), at(6, "nơi cánh")
    if u < rieng-.15:
        p = ease(u, 0, rieng)
        the(img, "b1.jpg", u, -1, rieng+1, "Ảnh: NASA/Jim Ross", y=1130, w=1080, crop=(.05, .1, .92, .9), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 660, .6, "101A2C")
        return
    z = ease(u, dong-.5, dong+.5)
    with vector_layer(img) as d:
        troi(d, u)
        X, Y, s = mix(540, 260, z), mix(1000, 1120, z), mix(1.08, 2.3, z)
        e = ease(u, nhieu-.6, nhieu+.8)
        if e > 0:
            X0 = [X+s*q for q in (-440, -330, -220, -110, 20, 150, 290, 420)]
            song_xien(d, X0, Y+14*s, 1760, [q+340 for q in X0], u, .8*e*(1-z), "FFFFFF", 7, xong=e)
        with d.group(X, Y, 0, s):
            x59(d)
            e = ease(u, rieng, rieng+.5)*(1-z)
            if e > 0:
                d.shape(XANH, (-450, 0), (-300, -16), (-150, -30), (-150, 18), a=.55*e)
            e = win(u, gam, dong+.3)
            d.line(XANH, 10, *part([(-450, 10), (-150, 30), (60, 38), (300, 38), (436, 20)], ease(u, gam, gam+1)), a=e)
            e = ease(u, dong+.1, dong+.6)
            if e > 0:
                ring(d, XANH, 6, 285, -66, 150, 50, a=e*(1-ease(u, che+.6, che+1)))
            e = ease(u, che-.2, che+.4)
            if e > 0:
                for q in range(3):
                    r = 20+((u*60+q*28) % 84)
                    d.line(DO, 6, *arc(205, -62, r, .15*pi, .85*pi), a=e*(1-r/115))
                d.line(XANH, 9, (-20, 26), (400, 34), a=e)
                for q in range(4):
                    dash(d, DO, 4, (150+q*40, 44), (140+q*44, 100), a=.35*e, step=16)
        e = ease(u, rieng, rieng+.6)*(1-ease(u, doc+.3, doc+.9))
        if e > 0:
            L, R, M = X-450*s, X+450*s, X-150*s
            y = Y+130
            for p, q, c in ((L, M, XANH), (M, R, "FFFFFF")):
                d.line(c, 10, (p+4, y), (mix(p, q, ease(u, rieng+(.0 if p == L else .5), rieng+(.6 if p == L else 1.2)))-4, y), a=e)
                d.line(c, 10, (p+4, y-22), (p+4, y+22), a=e)
            d.line("FFFFFF", 10, (R, y-22), (R, y+22), a=e*ease(u, rieng+1, rieng+1.3))
    lab(img, "gần 1/3", X-300*s, Y+205, 62, XANH, e, black=True)
