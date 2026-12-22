from ..chung import *


def khung2(img, add, u, D):
    con, mang, ket = at(2, "Còn một mảng"), at(2, "rất nổi"), at(2, "kết thúc ngay")
    if u < con-.1:
        anh(img, "pho1.jpg", u, -1, con+1, JPL, zoom=(1., 1.))
        with vector_layer(img) as d:
            mo(d)
            P = smooth(PHO, 14)
            f = ease(u, .1, con-.8)
            d.line("0C0A26", 40, *part(P, f), a=.5)
            d.line(LA, 18, *part(P, f), a=.95)
            for i in range(4):
                t = (u*.6+i/4) % 1
                if t < f:
                    d.oval("FFFFFF", *on(P, t), 12)
        return
    anh(img, "pho2.jpg", u, con-1, D+1, JPL, zoom=(1., 1.))
    with vector_layer(img) as d:
        mo(d, 640, .74)
        e = ease(u, mang-.5, mang)
        V = smooth([(640, 660), (770, 640), (850, 900), (870, 1010), (770, 980), (690, 800), (640, 660)], 10)
        d.line("0C0A26", 24, *part(V, e), a=.7)
        d.line(HONG, 13, *part(V, e))
        q = ease(u, ket-.1, ket+.6)
        if q > 0:
            glow(d, HONG, 815, 1000, 170, .5*q)
            ring(d, "FFFFFF", 12, 815, 1000, 96+7*sin(u*6), a=q)
