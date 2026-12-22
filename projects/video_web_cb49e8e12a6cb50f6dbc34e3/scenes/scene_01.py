from ..chung import *


def khung1(img, add, u, D):
    chia, cho, set_ = at(1, "mình sẽ chĩa"), at(1, "Cơn giông"), at(1, "tia sét")
    with vector_layer(img) as d:
        nen(d, u)
        bien_(d, u, 1420)
        L = choc(u) if u > set_-.3 or u < .8 else .25*choc(u, 2)
        giong(d, 690, 1290, .72, L)
        for i in range(12):
            d.line(SET, 6, (690-90*rnd(i), 1440+13*i), (690+90*rnd(i, 1), 1440+13*i), a=.6*min(1, L)*(1-i/14))
        # máy quay trên chân máy
        r = mix(-.16, .02, ease(u, chia, cho))
        for x in (-110, 0, 110):
            d.line("04060F", 24, (200, 1680), (200+x*1.2, 2080))
        with d.group(200, 1650, r):
            rrect(d, "04060F", -150, -90, 270, 170, 20)
            rrect(d, "3A4270/1C2146", -140, -80, 250, 150, 14)
            rrect(d, "04060F", 104, -62, 130, 112, 12)
            d.rect("2A3058", 112, -54, 60, 96)
            d.oval("6AB8FF", 226, -6, 14, 44)
            d.oval("FF5A6A", -106, -46, 13, a=.4+.6*(sin(u*5) > 0))
            d.line("04060F", 26, (-90, -96), (60, -124))
        y = mix(980, 1330, ease(u, chia-.1, cho))
        ngam(d, 690, y, 600, 400, ease(u, .3, .8))
