from ..chung import *


def khung7(img, add, u, D):
    gan, xa, moi, vanh_, lop, kinh_ = at(7, "Vùng gần"), at(7, "Những chỗ"), at(7, "Mỗi chỗ"), at(7, "một vành"), at(7, "Lớp không khí"), at(7, "nên chiếc kính")
    k = ease(u, lop, lop+1.8)
    if u < xa:
        R = .30*ease(u, .3, xa)
    elif u < moi:
        R = mix(.30, 1.15, (u-xa)/(moi-xa))
    else:
        R = ((u-moi)*.42) % 1.45
    with vector_layer(img) as d:
        nen(d, u)
        bien_(d, u, 1660)
        giong(d, 540, 1610, .5, choc(u, 0))
        for i in range(3):
            r = (u*330+i*230) % 690
            P = arc(540, 1500, r+30, -pi*.80, -pi*.20, n=36)
            d.line("BFE0FF", 7, *P, a=.35*(1-r/690))
        X, Y = 540, 1010
        for lp in range(3 if k > .02 else 1):
            dz = (lp-1)*62*k if k > .02 else 0
            for (x, y, r, z) in luoi()[lp::(3 if k > .02 else 1)]:
                px = X+x*455
                py = Y+y*150-dz+(r*r)*95*k
                t = R-r-.03*abs(lp-1)*k
                s = exp(-t*13) if t > 0 else exp(t*40)
                if s > .06:
                    d.oval(DO, px, py, 9+13*s, 6+8*s, a=.55*s)
                    d.oval(blend("7A86D0", "FFD0D8", s), px, py, 6+5*s, 4.5+3*s)
                else:
                    d.oval("7A86D0", px, py, 6, 4.4, a=.6)
