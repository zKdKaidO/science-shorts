from ..chung import *


def khung1(img, add, u, D):
    chia, bay, cat_, doi = at(1, "Bạn chìa"), at(1, "Bây giờ"), at(1, "đổ xuống"), at(1, "Bạn vừa")
    with vector_layer(img) as d:
        nen(d, u)
        thang(d)
        if u > cat_:
            dong_cat(d, u-cat_+.1, v=330, keo=2.2, xmax=930)
        T = .62
        x, y, b = bong_vi_tri((u+.15) if u < 5*T else 9)
        vong = 5.4*T
        t = (u+.15)
        if u < bay:
            t = t % (6.2*T)
            x, y, b = bong_vi_tri(t)
            if x < 960:
                qua_bong(d, x, y, 62, b, t*4)
        k = ease(u, chia-.4, chia+.3)
        xo = 1-ease(u, doi-.3, doi+.5)
        bat_ = win(u, chia, bay, .3)
        if u >= bay-.0:
            pass
        tay(d, 905, mix(2100, 1560, k), 1.12, xo, -.14)
        if u > doi:
            f = ease(u, doi, D)
            for i in range(int(60*f)):
                q, r = rnd(i)*tau, 58*sqrt(rnd(i, 1))
                hat_cat(d, 918+r*cos(q), 1658+r*.75*sin(q), 8, i)
