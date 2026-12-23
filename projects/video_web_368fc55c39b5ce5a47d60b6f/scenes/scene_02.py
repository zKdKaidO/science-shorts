from ..chung import *


def khung2(img, add, u, D):
    pin, lan, quay, vua = at(2, "chẳng có"), at(2, "lần theo"), at(2, "chúng ta lại"), at(2, "vừa đỡ")
    with vector_layer(img) as d:
        xuong(d, u)
        v = ease(u, quay+.3, quay+1)
        vom(d, vien=v*(.75+.25*sin(u*5)))
        day_dien(d, f=ease(u, lan, quay+.4))
        den(d, 1, u)
        w = win(u, -.5, lan-.2, .4)
        for i, x in enumerate((205, 875)):
            r = 118+8*sin(u*3+i)
            ring(d, "FFFFFF", 10, x, 1420, r, a=w)
            # ô pin trống
            k = ease(u, pin-.2, pin+.3)*w
            y = 1650
            rrect(d, "0E0C0C", x-62, y-36, 124, 72, 12, a=.6*k)
            dash(d, "FFFFFF", 6, (x-62, y-36), (x+62, y-36), a=k)
            dash(d, "FFFFFF", 6, (x-62, y+36), (x+62, y+36), a=k)
            dash(d, "FFFFFF", 6, (x-62, y-36), (x-62, y+36), a=k)
            dash(d, "FFFFFF", 6, (x+62, y-36), (x+62, y+36), a=k)
            d.line("E0604A", 12, (x-24, y-20), (x+24, y+20), a=k)
            d.line("E0604A", 12, (x+24, y-20), (x-24, y+20), a=k)
        for i in range(5):
            x, y = cho_can(i)
            f = ease(u, vua-.5+.12*i, vua-.1+.12*i)
            if f > 0:
                can(d, x, y-260*(1-f)**2, .92, f)
        tam_ke(d, ease(u, vua-.6, vua-.3))
