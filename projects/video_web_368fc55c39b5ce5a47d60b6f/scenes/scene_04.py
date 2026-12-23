from ..chung import *


def khung4(img, add, u, D):
    cho, to, vai, noi_, duong = at(4, "cho vào"), at(4, "Mình tô"), at(4, "Ở một chỗ"), at(4, "Nhưng khi"), at(4, "những đường")
    with vector_layer(img) as d:
        xi_mang(d, u)
        sang = ease(u, to, to+.8)
        g = ease(u, noi_-.1, duong+.2)
        n = 0
        for b, P in enumerate(NHANH):
            m = max(3, len(P)//3) if b < 3 else 4
            for i in range(m):
                n += 1
                tx, ty = on(P, i/(m-1))
                sx, sy = tx+150*(rnd(n)-.5), ty+130*(rnd(n, 1)-.5)
                t0 = cho-.3+1.3*rnd(n, 2)
                f = ease(u, t0, t0+.8)
                if f <= 0:
                    continue
                k = ease(g, .55*rnd(n, 4), .55*rnd(n, 4)+.45)
                x, y = mix(sx, tx, k), mix(mix(640, sy, f), ty, k)
                r = 19+9*rnd(n, 5)
                c = blend("17151A", VANG, sang)
                d.oval("0A080A", x, y, r+4, a=f)
                d.oval(c, x, y, r, a=f)
                d.oval(tone(c, .4), x-r*.3, y-r*.3, r*.35, a=.7*f)
            if g > .5:
                d.line(tone(VANG, -.35), 40, *P, a=(g-.5)*2)
                d.line(VANG, 27, *P, a=(g-.5)*2)
        w = win(u, vai-.1, noi_+.2, .3)
        if w > 0:
            x, y = 300, 1060
            for i in range(3):
                q = u*3+i*2.1
                e_(d, x+44*cos(q), y+34*sin(q*1.3), 1.15, w)
            ring(d, "FFFFFF", 9, x, y, 118, a=w)
        w = ease(u, duong-.4, duong+.1)
        if w > 0:
            for b, P in enumerate(NHANH):
                m = 7 if b < 3 else 2
                for i in range(m):
                    t = ((u-duong)*(.22 if b < 3 else .5)+i/m+.13*b) % 1
                    e_(d, *on(P, t), 1.1, w*win(t, -.1, 1.02, .12))
