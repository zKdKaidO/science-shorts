from ..chung import *


def khung2(img, add, u, D):
    gio_, them, la = at(2, "Gió thổi"), at(2, "chồng thêm"), at(2, "người ta nhận")
    B = (540, 1130)
    with vector_layer(img) as d:
        hai_do(d, u)
        w = win(u, -.5, them, .5)
        for i in range(8):
            x = (u*520+i*330) % 1700-350
            y = 700+110*i
            d.line("FFFFFF", 6, *[(x+20*j, y+14*sin(j*.45+i)) for j in range(15)], a=.42*w)
        n = 15
        for i in range(n):
            q = 2.75+i*tau/n
            L = 440+70*rnd(i)
            A = (B[0]+L*cos(q), B[1]+L*sin(q))
            P = lech(A, B, .17+.10*rnd(i, 1))
            f = ease(u, them+.13*i, them+.13*i+1.2) if i else 1.
            if f <= 0:
                continue
            g = ease(u, la+.3, la+1.4)
            d.line(CHI, 4, A, mix2(A, B, f), a=.55*(1 if i else 1))
            c = blend("FFFFFF", NANG, g)
            d.line(c, 7, *part(P, f), a=.92)
            if g > 0:
                d.shape(NANG, A, *P[1:-1], B, a=.17*g)
            t = min(.58, f) if i else .45
            x, y = on(P, t)
            x2, y2 = on(P, t+.02)
            chim(d, x, y, atan2(y2-y, x2-x), .40 if i else .62, u+i, a=f)
        dao(d, *B, .95)
        g = ease(u, la+.6, la+1.8)
        carr(d, NANG, 13, *B, 165, -2.6, 1.2, f=g)
