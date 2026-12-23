from ..chung import *


def khung4(img, add, u, D):
    ho_, nhung, khac, nut, xo, tiep, quet = at(4, "Hồ nằm"), at(4, "Nhưng lần"), at(4, "nhóm nghiên cứu lại"), at(4, "giờ nứt"), at(4, "những khối"), at(4, "Tiếp ngay"), at(4, "có dấu nước")
    if u < nhung-.2:
        f = ease(u, ho_, nhung-.4)
        with vector_layer(img) as d:
            troi_(d, u)
            cat_bang(d, u, 1-.88*f, f)
            arr(d, HO, 20, (SX, 800), (SX, 920+60*f), a=win(u, ho_+.6, nhung, .3))
        return
    if xo-.1 <= u < tiep-.2:
        anh(img, "g3.jpg", u, xo-1.1, tiep+.8, ZEN, focus=(.55, .5), zoom=(1.0, 1.08))
        with vector_layer(img) as d:
            mo_tren(d, 720, .74, "0E2238")
        return
    A, V_ = (270, 1500), (560, 1080)
    with vector_layer(img) as d:
        d.rect("5A88A8/BFDDEA/E4F2F8", 0, 0, 1080, 1920)
        mo_tren(d, 940, 0.68, "14283E")
        for i in range(24):
            x, y = 1080*rnd(i), 720+1180*rnd(i, 1)
            d.line("FFFFFF", 9, (x, y), (x+90, y+20), a=.7)
        e = ease(u, nhung-.2, nhung+.4)
        for k in range(4):
            d.oval(("9AC4DA", "7AB0CC", "5A9ABC", "3E82A8")[k], *A, (190-42*k)*e, (150-34*k)*e)
        ring(d, HO, 11, *A, 200*e, 160*e)
        P = smooth([(400, 1410), (450, 1300), (480, 1220), (540, 1150)], 8)
        dashp(d, "1A78B8", 15, P, 1, f=ease(u, nhung+.3, khac+.3))
        n = ease(u, nut-.2, nut+.5) if u < tiep else 1
        ring(d, HO, 11, *V_, 150, 118, a=ease(u, khac, khac+.5))
        for i in range(11):
            q = tau*i/11+.3*rnd(i)
            L = (60+80*rnd(i, 1))*n
            x, y = V_[0]+20*cos(q), V_[1]+16*sin(q)
            Q = [(x, y), (x+L*.5*cos(q+.2), y+L*.4*sin(q+.2)), (x+L*cos(q-.1), y+L*.8*sin(q-.1))]
            d.line("1A5A80", 11*n+.1, *Q, a=n)
        for i in range(7):
            q = tau*i/7
            x, y = V_[0]+64*cos(q), V_[1]+48*sin(q)
            s = 26*n
            d.shape("1A5A80", (x-s, y+s*.6), (x-s*.4, y-s), (x+s, y-s*.5), (x+s*.7, y+s*.8), a=n)
            d.shape("FFFFFF", (x-s*.8, y+s*.4), (x-s*.3, y-s*.8), (x+s*.8, y-s*.4), (x+s*.5, y+s*.6), a=n)
        f = ease(u, tiep+.2, quet+.8)
        if f > 0:
            for k in range(9):
                off = (k-4)*25
                Q = smooth([(650+off*.3, 1030+off*.7), (780+off*.5, 960+off*.5), (880+off*.8, 900+off*.6), (960+off, 780+off*.9)], 8)
                d.line(HO if k in (0, 8) else ("2FA8D8" if k % 2 else "7CD0EC"), 25, *part(Q, f), a=.95)
    lab(img, "≈ 6 km²", 880, 1130, 66, "14283E", ease(u, quet+.5, quet+.9), black=True)
