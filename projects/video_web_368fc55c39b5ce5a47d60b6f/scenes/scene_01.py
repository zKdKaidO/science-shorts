from ..chung import *


def khung1(img, add, u, D):
    thay, mo, nhac_, het = at(1, "bóng đèn"), at(1, "Trên mô"), at(1, "nhấc từng"), at(1, "Phía trên")
    with vector_layer(img) as d:
        xuong(d, u)
        z = mix(1.35, 1, ease(u, mo-.3, mo+.9))
        with d.group(540, 1290, 0, z, anchor=(540, 1290)):
            vom(d)
            day_dien(d)
            den(d, .85+.15*sin(u*3), u)
            for i in range(5):
                k = 4-i
                x, y = cho_can(i)
                f = ease(u, nhac_+.42*k, nhac_+.42*k+.75)
                yy = y-f**1.3*170
                if f < 1:
                    can(d, x+720*f**1.4*(-1 if x < 540 else 1), yy, .92, 1-ease(f, .6, 1))
            tam_ke(d, 1-ease(u, het-.4, het))
        e = win(u, het, D+1, .3)
        if e > 0:
            d.line(DEN, 10, *arc(CX, CY, RO+34, pi*1.28, pi*1.72, n=30), a=e*(.6+.4*sin(u*6)))
