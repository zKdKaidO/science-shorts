from ..chung import *


def khung5(img, add, u, D):
    vong, quanh, ngoai, them, nho, dao, doi = at(5, "những đường cho"), at(5, "Mà quanh"), at(5, "Vậy ngoài"), at(5, "bây giờ còn"), at(5, "nhỏ xíu"), at(5, "Khi dòng triều"), at(5, "phần tín hiệu ấy")
    k = 1-2*ease(u, dao, doi+.6)
    V = [P3(.72*cos(t), .66*sin(t), .45) for t in [tau*i/60 for i in range(61)]]
    with vector_layer(img) as d:
        nen(d, u)
        khoi(d, u if k > 0 else 40-u, 1.)
        arr(d, "FFFFFF", 22, P3(-.55*k, -1.32, .45), P3(.55*k, -1.32, .45), 1, .9*abs(k))
        e = ease(u, vong-.2, vong+1)
        d.line("3A2A7C", 24, *part(V, e), a=.6)
        d.line("FFF0A8", 11, *part(V, e))
        for i in range(8):
            t = (i/8+u*.12*(1 if k > 0 else -1)) % 1
            if t < e:
                p, q = on(V, t), on(V, (t+(.02 if k > 0 else -.02)) % 1)
                r = atan2(q[1]-p[1], q[0]-p[0])
                d.shape("FFFFFF", (p[0]+22*cos(r), p[1]+22*sin(r)), (p[0]-14*cos(r)-14*sin(r), p[1]-14*sin(r)+14*cos(r)), (p[0]-14*cos(r)+14*sin(r), p[1]-14*sin(r)-14*cos(r)), a=abs(k))
        e = ease(u, quanh, quanh+.8)
        if e > 0:
            for i in range(6):
                x, y = on(V, i/6+.04)
                ring(d, TIM, 9, x, y, 30, 66, a=e*.9, f=e)
        e = ease(u, ngoai, ngoai+.6)
        if e > 0:
            for x in (-.98, .98):
                arr(d, VANG, 20, P3(x, .2, 1.6), P3(x, .2, .55), e, 1)
        e = ease(u, them, nho+.2)
        if e > 0:
            # phần phụ do nước góp vào, nhỏ hơn hẳn, đảo theo dòng
            c = P3(0, 0, .45)
            L = 105*k*e
            glow(d, TIM, c[0], c[1]-60, 150, .5*e)
            arr(d, TIM, 18, (c[0], c[1]-40+L), (c[0], c[1]-40-L), 1, 1, head=44)
            ring(d, "FFFFFF", 8, c[0], c[1]-40, 150+5*sin(u*5), a=win(u, nho-.1, dao, .3))
