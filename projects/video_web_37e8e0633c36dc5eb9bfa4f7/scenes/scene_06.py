from ..chung import *


def khung6(img, add, u, D):
    duoi, them, de, muon, tinh, kq = at(6, "Dưới băng"), at(6, "thêm sức"), at(6, "đè bên"), at(6, "Muốn biết"), at(6, "người ta phải"), at(6, "Kết quả")
    P = duong_nuoc()
    with vector_layer(img) as d:
        troi_(d, u)
        if u < duoi-.1:
            R = tuple(smooth([(210, 900), (300, 960), (400, 1240), (520, 1500), (660, 1540), (780, 1440), (830, 1240), (840, 1060)], 10))
            d.rect("7A8EA0/4A5E72", 0, 1640, 1080, 280)
            d.shape("3E9AD0", (90, 820), (330, 820), (330, 1000), (90, 1000))
            d.line("F4FBFF", 14, (82, 760), (82, 1008), (338, 1008), (338, 760))
            d.line("14283E", 60, *R)
            d.line("E8F4F8", 46, *R)
            d.line("2FA8D8", 34, *R)
            for i in range(12):
                d.oval("DFF8FF", *on(R, (u*.4+i/12) % 1), 7)
            d.line(HO, 38, *part(R[-26:], ease(u, .3, 1.6)), a=.9)
            dash(d, "FFFFFF", 9, (90, 820), (980, 820), a=.8)
            arr(d, "FFFFFF", 16, (950, 1540), (950, 1100), a=ease(u, .8, 1.4))
            return
        cat_bang(d, u, .8, .15)
        f = ease(u, kq, kq+2.2)
        chay(d, u, P, .62+.38*f)
        if f > .9:
            vo_bang(d, u, ease(u, kq+2.0, kq+2.8), a=1)
        e = ease(u, them-.1, de+.3)*(1-.6*ease(u, muon, muon+.5))
        for i, x in enumerate((130, 250, 370)):
            j = 14*sin(u*4+i)
            arr(d, "D8402E", 30, (x, 1110), (x, 1360+j), a=e, head=66)
        # các điểm tính thế năng: độ cao và áp suất
        for i, t in enumerate((.06, .40, .74)):
            k = pop(u, tinh-.2+.35*i)
            if k > 0:
                x, y = on(P, t)
                d.oval("14283E", x, y, 34*k)
                d.oval(HO, x, y, 26*k)
                h = (day_bang(480)-y+60)
                X = x+(78 if i else 90)
                d.line("14283E", 34, (X, y-20), (X, y-20-(60, 90, 150)[i]*k))
                d.line("FFFFFF", 22, (X, y-20), (X, y-20-(60, 90, 150)[i]*k))
                d.line("14283E", 34, (X+42, y-20), (X+42, y-20-(210, 170, 90)[i]*k))
                d.line("5AD0F4", 22, (X+42, y-20), (X+42, y-20-(210, 170, 90)[i]*k))
