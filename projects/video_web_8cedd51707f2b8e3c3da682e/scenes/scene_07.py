from ..chung import *


def khung7(img, add, u, D):
    cat, gap, noi, khac, giong, tung, nhe, kho = at(7, "được cắt"), at(7, "gấp riêng"), at(7, "nối lại"), at(7, "dù hình"), at(7, "cách nối"), at(7, "Từng phần"), at(7, "vừa nhẹ"), at(7, "khó bị")
    g = ease(u, gap-.2, gap+.6)
    h = ease(u, khac-.4, khac+.4)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            a = 1-g
            rrect(d, "2A1A26", 90, 790, 900, 740, 14, a=a)
            rrect(d, "D8DEE4/A8B2BC", 100, 800, 880, 720, 8, a=a)
            for i in range(9):
                d.line("FFFFFF", 5, (130+100*i, 830), (60+100*i, 1500), a=.18*a)
            x, y = 540, 1190
            V = []
            for k in range(3):
                q = tau*k/3-pi/2
                V += [(x+225*cos(q-tau/6), y+225*sin(q-tau/6)), (x+318*cos(q), y+318*sin(q))]
            V.append(V[0])
            f = ease(u, cat-.3, gap-.1)
            d.line("2A1A26", 12, *part(V, f), a=a)
            px, py = on(V, f)
            glow(d, "FFD08A", px, py, 80, .9*a)
            d.oval("FFFFFF", px, py, 13, a=a)
        if g > 0 and h < 1:
            with d.group(-1150*h, 0):
                m = mix(1.98, 1, ease(u, gap, noi))
                f = ease(u, noi-.3, noi+.5)
                kieng(d, 540, mix(1190, 1130, f), 300*g, m, .3, a=g)
                if f > 0:
                    kieng(d, 540, mix(1900, 1196, f), 300, 1, .8, True, tone(NHOM, -.12))
                    kieng(d, 540, 1130, 300, 1, .3)
                    n = ease(u, noi+.4, noi+1.5)
                    for i in range(3):
                        for j, r in enumerate(((1.0, -.40), (.80, .16))):
                            q = tau*i/3+(tau/6 if j else 0)
                            k = ease(n, (2*i+j)/6, (2*i+j+1)/6)
                            p = chieu3((r[0]*cos(q), r[1], r[0]*sin(q)), .3)
                            d.oval("1A3A30", 540+300*p[0], 1130+300*p[1], 27*k)
                            d.oval(KHOA, 540+300*p[0], 1130+300*p[1], 20*k)
        if h > 0:
            with d.group(1150*(1-h), 0):
                f = mix(.34, 1, ease(u, tung-.3, nhe))
                j = 5*sin(u*28)*win(u, kho-.1, D, .3)
                with d.group(j*.6, 0):
                    dai(d, u, y0=1150, s=128, f=f, khoa=1 if u > giong else .001, day=False)
                e = win(u, kho-.2, D+1, .3)
                arr(d, "FFFFFF", 22, (40, 1470), (250+j, 1330), a=e)
                arr(d, "FFFFFF", 22, (1040, 1470), (830+j, 1330), a=e)
