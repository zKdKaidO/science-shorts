from ..chung import *


def khung2(img, add, u, D):
    bat, duoi, con = at(2, "bật đèn"), at(2, "một mẩu"), at(2, "Còn con vật")
    b = ease(u, bat, bat+.25)
    X, Y = 420, 1390
    with vector_layer(img) as d:
        bien(d, u, .30*b)
        tau_lan(d, mix(-260, 150, ease(u, .1, bat)), 1640, 1.0, b, -.72)
        t = ease(u, bat-1, D+.6)
        x, y = mix(560, 800, t), mix(1240, 890, t)
        sen(d, x, y, -.55, mix(.98, .74, t), u, .75+.2*sin(u*2), b, than_=1, uon=.8, thieu=3)
        z = 1+.5*win(u, duoi, con, .4)
        ngon(d, X-34*z, Y+16*z, -.42, 1.35*z, b, 0)
        sang(d, X, Y, mix(40, 20, b)*z*(1+.08*sin(u*4)))
        e = win(u, duoi, con+.1, .3)
        ring(d, "FFE6A0", 9, X, Y, 118*z, a=e)
        e = ease(u, con+.2, con+1)
        if e > 0:
            P = [(mix(X+110, x-150, i/12), mix(Y-70, y+150, i/12)-30*sin(pi*i/12)) for i in range(13)]
            dashp(d, "FFFFFF", 8, P, a=.8*e, on=1, off=1, f=e)
