from ..chung import *


def khung1(img, add, u, D):
    de, hen = at(1, "có dễ tìm"), at(1, "Mình hẹn")
    if u >= hen-.1:
        anh(img, "h1.jpg", u, hen-1.1, D+1, CGP, focus=(.55, .6), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 720, .66, "2A1A10")
        return
    with vector_layer(img) as d:
        sau(d, u, 1)
        for i in range(46):
            q = u*.25+i*.37
            x = 540+(430-3*i)*cos(q+i)+30*sin(u+i)
            y = 1180+(300-2*i)*sin(q*1.1+i*1.7)
            ca(d, x, y, .7+.7*rnd(i), u, ("BFE8E0", "8FC8D0", "E8F0D0")[i % 3], .55+.45*rnd(i, 1), sin(q+i) > 0)
        hoi(d, 540, 1160, 2.0*pop(u, de-.1), 1, MO)
