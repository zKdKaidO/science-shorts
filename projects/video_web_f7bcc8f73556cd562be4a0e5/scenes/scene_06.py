from ..chung import *


def khung6(img, add, u, D):
    boc, gio, quat, bep, cung, chia = at(6, "Mình thử bọc"), at(6, "Những luồng gió"), at(6, "giống cách quạt"), at(6, "từ một góc bếp"), at(6, "Cùng nhận"), at(6, "chia bớt")
    g = ease(u, boc-.3, boc+.5)
    b = win(u, quat-.2, cung, .4)
    if g < 1:
        with vector_layer(img) as d:
            nen(d, u)
            with d.group(-1150*g, 0):
                thuoc(d, 300, 1580, 800, .60)
                y1, y2 = 1580-780*.60, 1580-780*.90
                e = ease(u, -.2, .5)
                glow(d, LANH, 420, (y1+y2)/2, 190, .6*e)
                d.rect(LANH, 356, y2, 100, y1-y2, a=.55*e)
                d.line(VANG, 14, (250, y1), (470, y1))
                dash(d, "FFFFFF", 14, (250, y2), (470, y2))
                arr(d, LANH, 12, (520, (y1+y2)/2), (520, y2+8), e, 1, head=34)
                arr(d, LANH, 12, (520, (y1+y2)/2), (520, y1-8), e, 1, head=34)
        lab(img, "gần 900 °C", 800, (y1+y2)/2, 78, LANH, ease(u, 0, .5)*(1-ease(g, 0, .15)), black=True)
    if g > 0 and b < 1:
        ox = 1150*(1-g)
        with vector_layer(img) as d:
            if g >= 1:
                nen(d, u)
            with d.group(ox, 0):
                sao_(d, -90, 1190, 230, u)
                for i in range(5):
                    y = 1000+95*i
                    t = (u*.9+i*.37) % 1
                    d.line(VANG, 11, (170+90*t, y), (230+90*t, y), a=.9*sin(pi*t))
                k = ease(u, boc, boc+1.2)
                am = ease(u, gio+.5, chia+1.)
                hanh(d, 620, 1190, 250, u, k, am)
                e = ease(u, gio-.2, gio+.5)
                if e > 0:
                    for sg in (-1, 1):
                        for L in range(3):
                            R = 272+22*L
                            for j in range(4):
                                t = (u*.22+j/4+L*.13) % 1
                                P = [(620+R*cos(w), 1190+sg*R*sin(w)) for w in [pi-.35-(pi-.7)*min(1, t+q*.035) for q in range(6)]]
                                d.line(blend("FFB040", "E06A50", t), 13, *P, a=e*min(1, 5*t)*min(1, 5*(1-t)))
                    for sg in (-1, 1):
                        w = .5
                        arr(d, "FFD0A0", 14, (620+320*cos(1.0), 1190+sg*320*sin(1.0)), (620+320*cos(.55), 1190+sg*320*sin(.55)), 1, e, head=44)
    if b > 0:
        with vector_layer(img) as d:
            d.rect("4A2A34/7A4038", 0, 0, 1080, 1920, a=b)
            d.rect("3A1E22", 0, 1560, 1080, 400, a=b)
            # bếp góc trái
            rrect(d, "12060A", 40, 1290, 340, 280, 16, a=b)
            rrect(d, "C8B8A8", 50, 1300, 320, 270, 10, a=b)
            rrect(d, "3A2A2C", 90, 1370, 240, 150, 12, a=b)
            for i in range(5):
                x = 130+40*i
                h = 60+18*sin(u*9+i*2)
                d.shape("FF9A3A", (x-20, 1298), (x-14, 1298-h*.6, x, 1298-h), (x+14, 1298-h*.6, x+20, 1298), a=b)
            rrect(d, "12060A", 90, 1130, 240, 110, 16, a=b)
            rrect(d, "8A9AA8", 98, 1138, 224, 94, 12, a=b)
            # quạt
            X, Y = 470, 1240
            d.line("12060A", 26, (X, Y), (X, 1560), a=b)
            rrect(d, "12060A", X-70, 1530, 140, 34, 12, a=b)
            d.oval("12060A", X, Y, 40, 124, a=b)
            d.oval("B8D8E0", X, Y, 30, 112, a=b)
            for i in range(3):
                w = u*14+i*tau/3
                d.line("4A8AA0", 24, (X, Y), (X+22*cos(w), Y+92*sin(w)), a=b)
            for i in range(9):
                t = (u*.42+i/9) % 1
                y0 = 980+75*(i % 7)
                x = 530+620*t
                P = [(x+q, mix(1220, y0, min(1, t*1.3))+14*sin(q*.04+u*4+i)) for q in range(0, 120, 12)]
                d.line(blend("FFB040", "E88A6A", t), 13, *P, a=b*min(1, 6*t)*min(1, 4*(1-t)))
