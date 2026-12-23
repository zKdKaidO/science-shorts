from ..chung import *


def khung7(img, add, u, D):
    tinh, ba, quang, nam, yen, on_, dau = at(7, "người ta tính"), at(7, "ba vệ tinh"), at(7, "Có một quãng"), at(7, "hai nghìn không trăm"), at(7, "khi Mặt Trời"), at(7, "Tiếng ồn"), at(7, "dấu hiệu")
    y_ = ease(u, yen, on_+1.)
    with vector_layer(img) as d:
        nen(d, u)
        e = ease(u, .1, .8)
        # nhịp triều tính trước
        b = 1-ease(u, ba-.6, ba)
        if b > 0:
            giay(d, 900, a=e*b)
            ghi(d, 900, u, BIEN, ease(u, .2, tinh), a=e*b)
        for i, (x, yy) in enumerate(((270, 800), (560, 730), (800, 880))):
            k = pop(u, ba-.1+.2*i)*(1-ease(u, quang-.3, quang+.3))
            if k > .01:
                with d.group(x+20*sin(u*.7+i), yy+12*sin(u+i), -.08, .66*k):
                    vt(d)
        g = ease(u, quang-.2, quang+.5)
        if g > 0:
            R = 130
            r = 1-y_
            glow(d, VANG, 540, 860, 290, .7*g*(1-.35*y_))
            for i in range(10):
                w = tau*i/10+u*.2
                L = 60*r*(1+.5*sin(u*4+i*2))
                d.line("FF9A4A", 20, (540+(R-6)*cos(w), 860+(R-6)*sin(w)), (540+(R+L)*cos(w), 860+(R+L)*sin(w)), a=g*r)
            d.oval("FFE28A/FFB84A", 540, 860, R, a=g)
            for i in range(8):
                w, q = tau*rnd(i), .75*R*sqrt(rnd(i, 1))
                d.oval("B85A20", 540+q*cos(w), 860+q*sin(w), 15*(1-.85*y_), a=g*(1-.8*y_))
            # thước năm
            f = ease(u, quang, nam+.6)
            x0 = mix(1000, 540, f)
            for i in range(-5, 6):
                x = x0+i*170
                if 40 < x < 1040:
                    d.line("FFFFFF", 9 if i == 0 else 5, (x, 1075), (x, 1130 if i == 0 else 1112), a=g*(1 if i == 0 else .5))
            d.line("FFFFFF", 5, (40, 1075), (1040, 1075), a=.6*g)
        a = ease(u, ba-.2, ba+.4)
        if a > 0:
            y = 1500
            giay(d, y, 330, a)
            n = mix(.95, .10, y_)
            N = 160
            Q = []
            for i in range(N+1):
                t = i*.075+u*.5
                j = i+int(u*20)*0
                v = trieu(t)*.72+n*(sin(j*2.13+u*7+1.7*sin(j*.7))*.45+sin(j*3.7-u*5)*.4)
                Q.append((84+912*i/N, y-104*v))
            d.line("8A6AE8", 8, *Q, a=a)
            e = ease(u, dau, dau+.8)
            if e > 0:
                M = [(84+912*i/N, y-104*trieu(i*.075+u*.5)*.72) for i in range(N+1)]
                d.line("FF9A3A", 16, *part(M, e), a=.8)
    lab(img, "2017", 540, 1200, 84, VANG, ease(u, nam+.2, nam+.7), black=True)
