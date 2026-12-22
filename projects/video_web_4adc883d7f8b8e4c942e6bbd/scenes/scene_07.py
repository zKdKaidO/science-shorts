from ..chung import *


def khung7(img, add, u, D):
    duong, phan, nghieng, ca, nghi, nguoi, moi = at(7, "cả hai đường"), at(7, "có phần"), at(7, "phần khác"), at(7, "Cả hai nhóm"), at(7, "Hãy nghĩ"), at(7, "hai người"), at(7, "nhưng mỗi")
    g = ease(u, nghi-.3, nghi+.5)
    with vector_layer(img) as d:
        nen(d, u, "3A4E8A/2C3468/1A1C40")
        if g < 1:
            with d.group(-1150*g, 0):
                h = ease(u, ca-.5, ca+.3)
                x, y, s = 540, mix(1150, 1010, h), mix(1.25, .92, h)
                nao(d, x, y, s)
                f = ease(u, duong-.2, duong+1.0)
                for b, P in enumerate((((325, 30), (260, -110), (130, -190), (-10, -200)), ((325, 40), (230, 85), (100, 80), (-50, 90)))):
                    Q = [(x+s*px, y+s*py) for px, py in smooth(P, 8)]
                    d.line("14162E", 62*s, *part(Q, f), a=.8)
                    d.line("FFFFFF", 46*s, *part(Q, f))
                    n = len(Q)
                    f1, f2 = ease(u, phan, phan+.7), ease(u, nghieng, nghieng+.7)
                    A, B = Q[2:n//2], Q[n//2+1:n-3]
                    if b:
                        A, B = B, A
                    if f1 > 0:
                        d.line(BONG, 36*s, *part(A, f1))
                    if f2 > 0:
                        d.line(CAT, 36*s, *part(B, f2))
                    if f > .95:
                        p, q = Q[-1], Q[-4]
                        r = atan2(p[1]-q[1], p[0]-q[0])
                        with d.group(p[0], p[1], r, s):
                            d.shape("14162E", (-14, -62), (72, 0), (-14, 62))
                            d.shape("FFFFFF", (-6, -48), (58, 0), (-6, 48))
                if h > 0:
                    for i, (x0, a1, a2) in enumerate(((310, 1., .58), (770, .58, 1.))):
                        k = ease(u, ca-.2+.2*i, ca+.7+.2*i)
                        rrect(d, "14162E", x0-190, 1330, 380, 370, 36, a=.6*h)
                        for x1, c, v in ((x0-80, BONG, a1), (x0+80, CAT, a2)):
                            H = 270*v*k*(1+.02*sin(u*3+x1))
                            rrect(d, tone(c, -.5), x1-52, 1664-H-6, 104, H+12, 18, a=h)
                            rrect(d, c, x1-46, 1664-H, 92, H, 14, a=h)
        if g > 0:
            with d.group(1150*(1-g), 0):
                # sân bóng nhìn chéo
                d.shape("14162E", (120, 1210), (270, 790), (810, 790), (960, 1210))
                d.shape("5FB86A/3E8E50", (134, 1200), (278, 800), (802, 800), (946, 1200))
                for i in range(4):
                    a0, a1 = i/4, (i+.5)/4
                    q = lambda f, y: mix(mix(278, 134, (y-800)/400), mix(802, 946, (y-800)/400), f)
                    d.shape("7ACC80", (q(a0, 800), 800), (q(a1, 800), 800), (q(a1, 1200), 1200), (q(a0, 1200), 1200), a=.35)
                d.line("FFFFFF", 7, (540, 800), (540, 1200))
                ring(d, "FFFFFF", 7, 540, 985, 82, 46)
                d.line("FFFFFF", 7, (134, 1200), (278, 800), (802, 800), (946, 1200), (134, 1200))
                for i in range(12):
                    x = 250+580*rnd(i)+26*sin(u*1.4+i*2)
                    y = 860+280*rnd(i, 1)+14*cos(u*1.7+i)
                    d.oval("14162E", x, y+22, 17, 6, a=.4)
                    d.oval(BONG if i % 2 else CAT, x, y, 17, 25)
                    d.oval("F2B48C", x, y-31, 12)
                bx, by = 540+240*sin(u*1.1), 990+90*sin(u*1.7)
                ball(d, "FFFFFF", bx, by, 17)
                k = ease(u, moi-.2, moi+.5)
                for x, c, tx in ((300, BONG, 330), (780, CAT, 750)):
                    d.shape(c, (x, 1430), (tx-130, 1010), (tx+130, 1010), a=.42*k)
                    ring(d, c, 10, tx, 1000, 150, 84, a=k)
                    d.shape("14162E", (x-170, 1800), (x-165, 1640, x-90, 1590, x, 1585), (x+90, 1590, x+165, 1640, x+170, 1800))
                    d.shape(c, (x-158, 1800), (x-153, 1648, x-84, 1602, x, 1597), (x+84, 1602, x+153, 1648, x+158, 1800))
                    d.oval("14162E", x, 1480, 112, 118)
                    d.oval("3A2430", x, 1480, 101, 107)
                    d.oval("F2B48C", x-104, 1490, 15, 25)
                    d.oval("F2B48C", x+104, 1490, 15, 25)
