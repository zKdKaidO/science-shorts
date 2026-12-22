from ..chung import *


def khung5(img, add, u, D):
    thay, cao, ra, bang, kiem = at(5, "thay cả"), at(5, "độ cao"), at(5, "Họ còn")-.1, at(5, "Bằng cách")-.1, at(5, "có giống")
    if ra <= u < bang:
        anh(img, "mua2.jpg", u, ra-1, bang+1, JUNI, focus=(.62, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 660, .55, "06121C")
            k = ease(u, ra+.3, ra+1.2)
            x, y = 760, mix(1500, 1420, k)
            d.line("0B1720", 14, (x, y+30), (x+40, 1930))
            rrect(d, "0B1720", x-44, y-110, 88, 190, 40, a=k)
            rrect(d, "C7D6DC/7E95A0/40535E", x-36, y-102, 72, 174, 34, a=k)
            for i in range(5):
                d.line("22313A", 5, (x-24, y-10+14*i), (x+24, y-10+14*i), a=k)
            for i in range(3):
                f = (u*.9+i/3) % 1
                ring(d, MAM, 6, x, y, 70+150*f, a=k*(1-f)*.8)
        return
    with vector_layer(img) as d:
        nen_mua(d, u)
        if u < ra:
            co = np.interp(u, [0, thay, cao-.2, cao+2], [13, 14, 34, 34])
            yv = np.interp(u, [0, cao-.3, cao+1.3], [1080, 1080, 730])
            M = 1330
            # giá treo và ống nhỏ giọt
            d.line("0B1720", 24, (880, 1640), (880, 690))
            d.line("8FA9B4", 14, (880, 1640), (880, 690))
            d.line("8FA9B4", 14, (880, yv-60), (330, yv-60))
            rrect(d, "0B1720", 846, yv-90, 68, 60, 12)
            rrect(d, "FFC56B", 852, yv-84, 56, 48, 10)
            rrect(d, "DCEFF4", 296, yv-150, 68, 120, 16, a=.75)
            d.rect("5FB4CE", 304, yv-110, 52, 72, a=.9)
            d.shape("DCEFF4", (312, yv-30), (348, yv-30), (336, yv+12), (324, yv+12), a=.85)
            chu = 1.05
            t = u % chu
            T = .55
            if t < T:
                giot(d, 330, mix(yv+30, M, (t/T)**2), co)
            khay(d, 110, 1230, 700, 330, u, .80, .25+.5*(co/34)*exp(-max(0, t-T)*3)*(t > T), so=9)
            if t > T:
                f = (t-T)/(chu-T)
                ring(d, "FFFFFF", 6, 330, M-30, (60+co*5)*f, (12+co*.8)*f, a=1-f)
                for i in range(6):
                    q = -pi/2+(i-2.5)*.33
                    d.oval("E6FAFF", 330+co*4.5*f*cos(q), M-30+co*5*f*sin(q)+150*f*f, 6, a=1-f)
            h = ease(u, cao, cao+1.3)
            arr(d, MAM, 11, (570, 1230), (570, yv), f=h, a=ease(u, cao, cao+.3))
        else:
            g = ease(u, kiem-.3, kiem+1.0)
            y1, y2 = mix(860, 1040, g), mix(1290, 1040, g)
            a = ease(u, bang, bang+.4)
            rrect(d, "06121C", 60, y1-150, 960, 300, 36, a=.75)
            if g < 1:
                rrect(d, "06121C", 60, y2-150, 960, 300, 36, a=.75*(1-g))
            L = 220
            for c, y, sd in ((MAM, y1, 0), (SONG, y2, 1)):
                Q = []
                for i in range(L+1):
                    z = i*.042-(u-bang)*1.1
                    e = 0
                    for n in range(-14, 12):
                        s = z-n*.92-.3*rnd(n+40)-.03*sd
                        if 0 < s < .8:
                            e += (0.5+.5*rnd(n+40, 1))*exp(-s*7)*sin(s*62+sd*.35)
                    Q.append((90+i*4.1, y+118*e+(4*sin(i*2.1+u*17) if sd else 0)))
                d.line(c, 7, *Q, a=.92*a)
            # nhận ra từng đường bằng hình gắn cạnh
            b = 1-g
            giot(d, 120, y1-190, 20, a*b)
            for i in range(5):
                giot(d, 110+34*i, y2-190-16*(i % 2), 11, a*b)
