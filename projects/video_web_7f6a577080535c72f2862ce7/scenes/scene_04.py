from ..chung import *


def khung4(img, add, u, D):
    lk, moi, hai_, tim, mang_, thao = at(4, "các liên kết"), at(4, "Một nhóm"), at(4, "hai loại"), at(4, "Khi các chỗ"), at(4, "Cả một"), at(4, "có thể tháo")
    M = mang()
    with vector_layer(img) as d:
        phong(d, u, 0)
        a = 1-ease(u, hai_-.7, hai_)
        if a > 0:
            for r, y in enumerate((960, 1240)):
                P = [(-60+135*i+(-60 if r else 0)+10*sin(u), y+26*sin(i*.9+u*1.2+r)) for i in range(11)]
                g = ease(u, lk-.2, lk+.4)*(1-.75*ease(u, moi, moi+.6)*(.5+.5*sin(u*3+r*pi)))
                for p, q in zip(P, P[1:]):
                    d.line("3A2A20", 44, p, q, a=a)
                    d.line(blend("B08A5A", "FFC46B", g), 32, p, q, a=a)
                    d.line("FFF0D0", 7, (p[0], p[1]-7), (q[0], q[1]-7), a=a*(.4+.5*g))
                for p in P:
                    ball(d, "C9B8E8", *p, 50, a)
        b = ease(u, hai_-.5, hai_+.5)
        if b > 0:
            f = ease(u, tim, mang_+.4)
            for i, (x, y, c, r) in enumerate(M):
                side = -1 if c == HONG else 1
                sx = 540+side*(150+300*rnd(i))
                sy = 760+rnd(i, 1)*840
                g = ease(f, .5*rnd(i, 2), .5*rnd(i, 2)+.5)
                X = mix(sx+22*sin(u*1.3+i), x, g)+side*(1-b)*700
                Y = mix(sy+20*cos(u*1.1+i), y, g)
                soi(d, X, Y, mix((rnd(i, 3)-.5)*2.6, r, g), mix(.86, 1.0, g), c, u*(1-.7*g), i, b)
            for i in range(5):
                for j in range(5):
                    for dx, dy in ((1, 0), (0, 1)):
                        if i+dx > 4 or j+dy > 4:
                            continue
                        n = i*10+j+50*dx
                        e = ease(u, mang_-.8+.8*rnd(n), mang_-.4+.8*rnd(n))
                        X, Y = 170+185*(i+dx/2), 830+165*(j+dy/2)
                        if (i, j, dx) == (2, 2, 1):
                            o = .5-.5*cos(max(0, u-thao)*3.2)
                            noi(d, X, Y, e*(1-o), 1.5)
                            ring(d, "FFFFFF", 9, X, Y, 48+22*o, a=ease(u, thao, thao+.3))
                        else:
                            noi(d, X, Y, e*.9)
