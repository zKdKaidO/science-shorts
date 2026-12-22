from ..chung import *


def khung6(img, add, u, D):
    ss, doi, hong, qua, tan, mot, xanh = at(6, "những con đường"), at(6, "Sóng dội"), at(6, "chúng nổi"), at(6, "Qua khu phố"), at(6, "sóng bị tản"), at(6, "Một phần"), at(6, "hiện ra")
    if u > mot-.1:
        anh(img, "pho1.jpg", u, mot-1.1, D+1, JPL, zoom=(1., 1.))
        with vector_layer(img) as d:
            mo(d)
            e = ease(u, xanh-.6, xanh+.2)
            V = smooth([(330, 1130), (560, 1090), (800, 1010), (930, 1190), (1010, 1330), (900, 1440), (700, 1370), (500, 1240), (330, 1130)], 10)
            d.line("0C0A26", 22, *part(V, e), a=.6)
            d.line(LA, 13, *part(V, e))
        return
    g = ease(u, qua-.3, qua+.6)
    with vector_layer(img) as d:
        nen(d, u)
        # đường bay ở bên trái, thẳng đứng
        X = 120
        dash(d, "C0B0FF", 9, (X, 660), (X, 1760), a=.9, step=40, off=-u*70)
        y = 1660-((u*62) % 900)
        with d.group(X, y, pi/2, .42):
            ve_tinh(d)
        cs = [(400+205*i, 800+205*j) for j in range(5) for i in range(4)]
        d.rect("2A2658", 280, 690, 820, 1040)
        for i in range(5):
            x = 297+205*i
            d.line(blend("FFFFFF", "6A62A8", 1-win(u, ss, qua, .4)), 14, (x, 690), (x, 1730), a=.55*(1-g)+.12)
        k = ease(u, hong-.3, hong+.4)*(1-g)
        l = ease(u, tan, tan+.8)
        for n, (x, yy) in enumerate(cs):
            r = g*(rnd(n, 4)-.5)*2.4
            c = blend(blend("E8DCC0", "F060F0", k), "7ADC4A", l*g)
            with d.group(x, yy, r):
                rrect(d, "0A0820", -66, -76, 132, 152, 8)
                rrect(d, c, -57, -67, 114, 134, 4)
                d.rect(tone(c, -.3), -57, -67, 16, 134)
            if n % 4 == 0 or n % 4 == 2:
                t = (u*.8+rnd(n)) % 1
                e = ease(u, doi-.2, doi+.2)*(1-g)
                if e > 0:
                    if t < .5:
                        a_ = (mix(X+40, x-70, t*2), yy)
                        d.line("FFFFFF", 10, *arc(a_[0]-50, yy, 50, -.7, .7), a=e)
                    else:
                        a_ = (mix(x-70, X+40, t*2-1), yy)
                        d.line(HONG, 15, *arc(a_[0]+50, yy, 50, pi-.7, pi+.7), a=e)
                e = ease(u, tan-.3, tan+.2)*g
                if e > 0:
                    if t < .4:
                        a_ = (mix(X+40, x-70, t/.4), yy)
                        d.line("FFFFFF", 10, *arc(a_[0]-50, yy, 50, -.7, .7), a=e)
                    else:
                        w = (t-.4)/.6
                        for q in range(4):
                            b = pi+r*2+(q-1.5)*.9
                            p0 = (x-60+cos(b)*170*w, yy+sin(b)*170*w)
                            d.line(LA, 10, p0, (p0[0]+34*cos(b), p0[1]+34*sin(b)), a=e*(1-w))
