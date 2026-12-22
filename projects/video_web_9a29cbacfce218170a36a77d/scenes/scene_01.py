from ..chung import *


def khung1(img, add, u, D):
    cham, ca, lao = at(1, "có một chấm"), at(1, "bạn là"), at(1, "Bạn sẽ lao")
    with vector_layer(img) as d:
        bien(d, u)
        k = .35+.65*pop(u, cham-.2)
        r = np.interp(u, [0, ca, lao, D], [16, 18, 24, 62])
        sang(d, 540+8*sin(u*1.1), 1180+10*sin(u*.8), r*(1+.08*sin(u*4)), k)
        if u > lao:
            for i in range(26):
                q = i*2.4
                f = ((u-lao)*1.1+rnd(i)) % 1
                R = 130+700*f*f
                d.line("9FD8E8", 4, (540+R*cos(q), 1180+R*sin(q)), (540+(R+80*f)*cos(q), 1180+(R+80*f)*sin(q)), a=.6*f*ease(u, lao, lao+.4))
        a = ease(u, ca-.3, ca+.5)
        if a > 0:
            with d.group(0, 0):
                m = 1-.35*ease(u, lao+.3, D+.3)
                ham_ca(d, m+(1-a)*.9, u, a)
