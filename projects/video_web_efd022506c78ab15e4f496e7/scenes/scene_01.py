from ..chung import *


def khung1(img, add, u, D):
    to, chi, lech_ = at(1, "Tổ nằm"), at(1, "căng một"), at(1, "bạn sẽ thấy")
    A, B = (150, 1330), (900, 800)
    P = lech(A, B, .22)
    t = .16+.44*ease(u, 0, D+1.5)*(u/D)**.4 if u > 0 else .16
    x, y = on(P, t)
    x2, y2 = on(P, t+.02)
    r = atan2(y2-y, x2-x)
    with vector_layer(img) as d:
        z = mix(1.12, 1., ease(u, 0, 2))
        with d.group(540, 1060, 0, z, anchor=(540, 1060)):
            hai_do(d, u)
            k = pop(u, to-.1)
            dao(d, *B, 1.12)
            ring(d, NANG, 8, B[0]+6, B[1], 112*max(.01, k), a=win(u, to-.1, chi+.4, .3))
            f = ease(u, chi-.1, chi+.7)
            if f > 0:
                d.line("6A1F1A", 12, A, mix2(A, (B[0]+14, B[1]+8), f), a=.35)
                d.line(CHI, 9, A, mix2(A, (B[0]+14, B[1]+8), f))
                d.oval(CHI, *A, 15)
            dashp(d, "FFFFFF", 7, P, a=.85, f=t)
            g = ease(u, lech_, lech_+.6)
            if g > 0:
                vx, vy = B[0]-A[0], B[1]-A[1]
                s = ((x-A[0])*vx+(y-A[1])*vy)/(vx*vx+vy*vy)
                fx, fy = A[0]+vx*s, A[1]+vy*s
                Q = [q for i, q in enumerate(P) if i/40 <= t]
                d.shape(NANG, A, *Q, (x, y), (fx, fy), a=.30*g)
                arr(d, NANG, 11, (fx, fy), (mix(fx, x, .8), mix(fy, y, .8)), f=g)
            chim(d, x, y, r, 1.0, u)
