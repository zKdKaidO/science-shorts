from ..chung import *


def khung1(img, add, u, D):
    ranh, neu, xanh, khoan = at(1, "ranh giới"), at(1, "Nếu bạn"), at(1, "xanh lá"), at(1, "khoan đã")
    anh(img, "pho1.jpg", u, -1, D+1, JPL, zoom=(1., 1.))
    with vector_layer(img) as d:
        mo(d)
        V = smooth([(330, 1130), (560, 1090), (800, 1010), (930, 1190), (1010, 1330), (900, 1440), (700, 1370), (500, 1240), (330, 1130)], 10)
        f = ease(u, ranh-.2, neu+.4)
        P = part(V, f)
        d.line("0C0A26", 22, *P, a=.7)
        dashp(d, "FFFFFF", 12, P, 1, on=3, off=1)
        if .02 < f < 1:
            d.oval("FFFFFF", *P[-1], 20)
        e = ease(u, xanh-.3, xanh+.5)
        if e > 0:
            d.shape(LA, *V, a=.34*e)
        k = pop(u, khoan)
        if k > 0:
            with d.group(680, 1230, .02*sin(u*22)*(u < khoan+.4), k):
                d.oval("0C0A26", 0, 0, 150, a=.86)
                P = arc(0, -34, 52, -pi, .62, n=20)+[(12, 48), (0, 78)]
                d.line(HONG, 30, *P)
                d.oval(HONG, 0, 118, 19)
