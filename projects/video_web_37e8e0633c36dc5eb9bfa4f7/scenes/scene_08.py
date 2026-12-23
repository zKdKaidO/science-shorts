from ..chung import *


def khung8(img, add, u, D):
    v1, v2, cung, neu, dong = at(8, "Một nét võng"), at(8, "Một nét vọt"), at(8, "Cùng một"), at(8, "Nếu chỉ"), at(8, "dòng nước ở")
    g = ease(u, neu-.3, neu+.6)
    P = duong_nuoc()
    with vector_layer(img) as d:
        giay(d)
        d.line("F4F8FF", 13, *mat_bang(), a=.45)
        d.line("F4F8FF", 13, *[(x, day_bang(x)) for x in range(-10, 1100, 20)])
        d.line("5AD0F4", 15, *arc(SX, DAY+4, 165, pi, tau, 118))
        if g > 0:
            troi_(d, u) if g >= 1 else None
            if g >= 1:
                cat_bang(d, u, .12, 1)
            else:
                cat_bang(d, u, .12, 1, a=g)
            vo_bang(d, u, 1, a=g)
        f1 = ease(u, v1-.1, v1+1.0)
        S = [(x, MAT+110*exp(-((x-SX)/125)**4)-(16 if g else 0)*g) for x in range(40, 461, 12)]
        if f1 > 0:
            d.line("14283E", 40, *part(S, f1), a=.5)
            d.line(HO, 28, *part(S, f1))
        f2 = ease(u, v2-.1, v2+1.0)
        T = smooth([(560, MAT), (640, MAT-8), (680, MAT-130), (715, MAT-190), (750, MAT-120), (800, MAT-6), (900, MAT)], 8)
        if f2 > 0:
            d.line("14283E", 40, *part(T, f2), a=.5*(1-g))
            d.line(HO, 28, *part(T, f2), a=1-.35*g)
        f3 = ease(u, cung, cung+1.8)
        if f3 > 0:
            chay(d, u, P, f3, 26)
            chay(d, u, TREN, ease(u, cung+1.6, cung+2.4), 22)
        if g > 0:
            nguoi(d, SX, MAT+96, 74, g)
        e = ease(u, dong-.1, dong+.5)
        if e > 0:
            glow(d, HO, 830, MAT-10, 210, .55*e)
            chay(d, u, TREN, 1, 34, e)
