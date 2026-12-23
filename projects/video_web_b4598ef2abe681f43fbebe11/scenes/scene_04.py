from ..chung import *


def khung4(img, add, u, D):
    keo, khi, luc, nhin, cung, lech = at(4, "Dòng triều đang"), at(4, "Khi chúng"), at(4, "lực từ"), at(4, "Bạn nhìn"), at(4, "Chúng cùng"), at(4, "nhưng lại")
    with vector_layer(img) as d:
        nen(d, u)
        s = ease(u, -.3, .6)
        khoi(d, u*ease(u, keo-.5, keo+.5), 1., s)
        arr(d, "FFFFFF", 24, P3(-.9, -1.3, .45), P3(.3, -1.3, .45), ease(u, keo, keo+.6), win(u, keo, luc, .4))
        f = ease(u, khi, khi+1.)
        if f > 0:
            tu(d, u, .95-.35*ease(u, nhin, nhin+.4), f)
        q = ease(u, luc, nhin)
        for i in range(5):
            for sg in (-1, 1):
                t = (u*.17+i/5) % 1
                y = sg*(.10+.72*t**1.4*q)+(1-q)*.0
                x = -1.05+2.1*t
                a = min(1, 6*t)*min(1, 6*(1-t))*ease(u, keo-.2, keo+.4)
                if u > nhin:
                    a *= .28
                hat(d, *P3(x, y, .45), sg, 24, a)
        if u > nhin-.1:
            e = ease(u, nhin-.1, nhin+.4)
            t = .06+.86*((u-nhin)/(D-nhin+.4))
            for sg, c in ((1, DUONG), (-1, AM)):
                Q = [P3(-1.05+2.1*w, sg*(.08+.80*w**1.4), .45) for w in [t*j/20 for j in range(21)]]
                d.line(c, 12, *Q, a=e)
                hat(d, *Q[-1], sg, 44, e)
