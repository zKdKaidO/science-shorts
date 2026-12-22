from ..chung import *


def khung1(img, add, u, D):
    cat, muc = at(1, "hạt ở cả")-.12, at(1, "Mực nước")
    if u < cat:
        anh(img, "lua1.jpg", u, -1, cat+1, GRA, focus=(.555, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 660, .62, "0A1722")
        return
    with vector_layer(img) as d:
        nen_mua(d, u)
        n = ease(u, cat+.4, cat+2.4)*.72
        Y = 960
        for i, x in enumerate((60, 560)):
            khay(d, x, Y, 460, 400, u, n, .12, seed=i)
        if n < .7 and u > cat+.3:
            for x in (120, 620):
                d.line("BFEFFF", 14, (x, 700), (x+4, Y+400-354*n), a=.7*(1-ease(u, cat+1.9, cat+2.4)))
        f = ease(u, muc, muc+.8)
        yy = Y+400-354*n
        dash(d, MAM, 8, (30, yy), (30+1020*f, yy), a=ease(u, muc, muc+.2))
        d.oval(MAM, 30, yy, 13, a=ease(u, muc, muc+.2))
        d.oval(MAM, 30+1020*f, yy, 13, a=ease(u, muc, muc+.2))
