from ..chung import *


def khung1(img, add, u, D):
    ve, them = at(1, "vẽ một cây"), at(1, "Có thêm")
    with vector_layer(img) as d:
        ban_ve(d, u)
        f = ease(u, ve-.1, them-.5)
        P = part(NET1, max(.004, f))
        d.line("0C2038", 50, *[(x+5, y+7) for x, y in P], a=.35)
        d.line("FFFFFF", 40, *P)
        d.oval("FFFFFF", *P[0], 20)
        d.oval("FFFFFF", *P[-1], 20)
        x, y = P[-1]
        g = ease(u, them-.2, them+.5)
        z = ease(u, 0, .7)
        but(d, mix(x+260*(1-z), x-60, g), mix(y-200*(1-z), y-90, g), .46+.05*sin(u*5)*(1-g), 1.05)
