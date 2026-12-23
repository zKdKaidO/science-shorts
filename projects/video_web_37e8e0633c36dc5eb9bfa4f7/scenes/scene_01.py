from ..chung import *


def khung1(img, add, u, D):
    tim, bat, nho = at(1, "Người ta tìm"), at(1, "có cả những"), at(1, "nhô cao")
    if u < tim+.2:
        anh(img, "g2.jpg", u, -1, tim+1.2, ZEN, focus=(.30, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 720, .62, "0E2238")
        return
    with vector_layer(img) as d:
        troi_(d, u)
        d.rect("F6FCFF/BFE4F2/6FB0D0", 0, 1380, 1080, 540)
        for i in range(9):
            y = 1420+55*i
            d.line("8CC4DE", 6, (1080*rnd(i), y), (1080*rnd(i)+160+100*rnd(i, 1), y+8), a=.6)
        f = ease(u, bat-.2, nho+.2)
        for i, (x, k, r) in enumerate(((250, .95, -.35), (900, .85, .4), (400, 1.5, -.16), (690, 1.35, .22), (550, 2.0, .04))):
            g = ease(f, .1*i, .1*i+.5)
            if g > 0:
                khoi(d, i+3, x, 1410+30*(i % 2)+240*(1-g), k*g, r*g)
        d.rect("F6FCFF/BFE4F2", 0, 1450, 1080, 90, a=1)
        for i in range(26):
            g = max(0, u-bat)
            if 0 < g < 1.6:
                q = -pi*rnd(i)
                x, y = 540+420*g*cos(q)*rnd(i, 1)*1.4, 1420+500*g*sin(q)*rnd(i, 2)+420*g*g
                d.oval("FFFFFF", x, y, 6+8*rnd(i, 3), a=1-g/1.6)
        nguoi(d, 170, 1500, 36, ease(u, bat, bat+.4))
        e = ease(u, nho-.1, nho+.5)
        top = 1450-500
        d.line(HO, 11, (850, 1450), (850, mix(1450, top, e)), a=e)
        for y in (1450, mix(1450, top, e)):
            d.line(HO, 11, (822, y), (878, y), a=e)
    lab(img, "25 m", 950, 1180, 66, HO, ease(u, nho+.2, nho+.6), black=True)
