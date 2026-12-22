from ..chung import *


def khung7(img, add, u, D):
    chieu, mm, he, dua, muc, chenh, lon, kho = at(7, "đúng chiều"), at(7, "cỡ một milimét"), at(7, "Còn mùa hè"), at(7, "đưa cả"), at(7, "Mục tiêu"), at(7, "hơn hai nghìn năm"), at(7, "Khoảng cao lớn"), at(7, "nhưng giữ")
    if he-.1 <= u < muc-.1:
        if u < dua:
            anh(img, "n1.jpg", u, he-1.1, dua+1, RB, focus=(.45, .5), zoom=(1.0, 1.08))
        else:
            anh(img, "n2.jpg", u, dua-1, muc+1, RB, focus=(.38, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 740, .78, "1C1838")
        return
    with vector_layer(img) as d:
        nen(d, ban=False)
        if u < he:
            d.rect("141230", 0, 0, 1080, 1920, a=.45)
            for sg, c, v in ((-1, VANG, 1.12), (1, HONG, 1.)):
                y = 1160+sg*110
                glow(d, c, 300, y, 130, .5)
                for i in range(16):
                    d.oval(c, 300+120*(rnd(i, sg+2)-.5)*1.8, y+44*(rnd(i, sg+5)-.5)*1.6+4*sin(u*3+i), 11)
                L = 330*ease(u, .2, chieu+.6)
                vach(d, 470, y, L, (40*ease(u, chieu-.3, chieu+.5) if sg < 0 else 0), sang=(ease(u, chieu, chieu+.5) if sg < 0 else 0))
            e = ease(u, mm-.2, mm+.3)
            for y in (1050, 1270):
                d.line("FFFFFF", 8, (90, y), (150, y), a=e)
            d.line("FFFFFF", 8, (120, 1050), (120, 1270), a=e)
        else:
            nui(d, 1)
            r = 5*sin(u*26)*ease(u, kho, kho+.4)
            A, B = (590, 900), (180, 1610)
            Q = smooth([A, (380, 1010), (170, 1290), B], 14)
            f = ease(u, muc, muc+1.2)
            d.line(XANH, 9, *part(Q, f), a=.8)
            for i in range(6):
                t = (u*.35+i/6) % 1
                if t < f:
                    d.oval("FFFFFF", *on(Q, t), 12)
            for (x, y), rr in ((A, r), (B, 0)):
                rrect(d, "1C1630", x-74+rr, y-66, 148, 132, 24)
                rrect(d, "D8DCF0", x-62+rr, y-54, 124, 108, 16)
                b = ease(sin(u*6), -.2, .2)
                d.oval(blend("5A6488", XANH, b), x+rr, y, 30)
            e = ease(u, chenh-.2, chenh+.4)
            for y in (900, 1610):
                d.line("FFFFFF", 8, (850, y), (930, y), a=e)
            d.line("FFFFFF", 8, (890, 900), (890, mix(900, 1610, ease(u, chenh-.2, chenh+.8))), a=e)
            q = win(u, lon, kho+.2, .3)
            if q > 0:
                vach(d, 300, 1770, 420, 110*ease(u, lon, lon+.8), a=q, sang=q)
            q = ease(u, kho, kho+.4)
            for i in range(4):
                yy = 800+60*i
                d.line("FFFFFF", 9, *[(40+(u*300+i*90) % 260+x, yy+12*sin(x*.04+u*6)) for x in range(0, 200, 12)], a=.7*q)
    if u < he:
        lab(img, "≈ 1 mm", 230, 1420, 72, "FFFFFF", ease(u, mm, mm+.4), black=True)
    else:
        lab(img, "> 2.500 m", 640, 1255, 72, VANG, ease(u, chenh, chenh+.4), box=None, black=True)
