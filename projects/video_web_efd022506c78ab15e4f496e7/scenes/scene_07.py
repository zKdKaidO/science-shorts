from ..chung import *


def khung7(img, add, u, D):
    so, con_, nam, ss, dh, hon, tt = at(7, "hơn ba"), at(7, "của hơn"), at(7, "ghi lại"), at(7, "Họ so"), at(7, "Cách giải"), at(7, "khớp dữ"), at(7, "phương án")
    B = (540, 1000)
    m = ease(u, ss-.2, ss+1)
    with vector_layer(img) as d:
        hai_do(d, u)
        n = 90
        for i in range(n):
            t0 = .1+(nam+1.2)*(i/n)**.8
            f = ease(u, t0, t0+1.1)
            if f <= 0:
                continue
            q = i*2.39996
            L = 270+150*rnd(i)
            A = (B[0]+L*1.15*cos(q), B[1]+L*sin(q)*.95)
            P = lech(A, B, .15+.14*rnd(i, 1), 14)
            d.line(("FFFFFF", "BFEFEA", NANG)[i % 3], 3.5, *part(P, f), a=.50)
        dao(d, *B, .62)
        if m > 0:
            # dự đoán đặt lên dữ liệu
            for i in range(10):
                q = i*tau/10+.2
                A = (B[0]+425*cos(q), B[1]+370*sin(q))
                k = ease(u, ss+.08*i, ss+.08*i+.9)
                d.line(CHI, 8, *part(lech(A, B, .22, 20), k), a=.95)
        k = pop(u, dh-.1)
        s = ease(u, hon, hon+.5)
        if k > 0:
            glow(d, NANG, 330, 1560, 260, .55*s)
            dong_ho(d, 330, 1560, 132*k, 7.2+.1*u)
        c = pop(u, tt-.1)
        if c > 0:
            a = mix(1, .5, ease(u, tt+.6, tt+1.4))
            with d.group(760, 1560, 0, c):
                d.oval("0B2A36", 0, 0, 128, a=a)
                d.oval("C9D6DA", 0, 0, 118, a=a)
                d.oval("F4F8F8", 0, 0, 98, a=a)
                with d.group(0, 0, .5+.12*sin(u*2.4)):
                    d.shape("D9483B", (0, -84), (20, 0), (-20, 0), a=a)
                    d.shape("8396A0", (0, 84), (20, 0), (-20, 0), a=a)
                d.oval("33505E", 0, 0, 11, a=a)
    a = (1-m)
    if a > 0:
        lab(img, "3.688 chuyến", 330, 1560, 62, NANG, ease(u, so, so+.4)*a, black=True)
        lab(img, "1.045 con", 790, 1560, 62, "FFFFFF", ease(u, con_, con_+.4)*a, black=True)
