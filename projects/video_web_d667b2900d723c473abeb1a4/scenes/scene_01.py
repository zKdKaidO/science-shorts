from ..chung import *


def khung1(img, add, u, D):
    cung, lot, day, duoi = at(1, "chỉnh cho"), at(1, "Mình lót"), at(1, "đúng một"), at(1, "dưới chân")
    f = ease(u, lot, lot+1.1)
    h = 14*ease(u, lot+.7, lot+1.2)
    with vector_layer(img) as d:
        nen(d)
        for x, t0 in ((290, -.2), (790, .1)):
            k = ease(u, t0, t0+.5)
            y = BAN-300*(1-k)
            shade(d, x, BAN+8, 170*k, 20, .45)
            yy = y-(h if x < 500 else 0)
            dong(d, x, yy, 1.12, T0+u-(40*(1-ease(u, .4, cung+.5)) if x > 500 else 0), k)
        if u > lot:
            bia(d, mix(-240, 290, f), BAN)
        e = ease(u, day-.1, day+.4)
        if e > 0:
            # vòng phóng mép bìa
            cx, cy, R = 300, 1640, 165*pop(u, day-.1)
            d.line("FFFFFF", 8, (150, BAN-4), (cx-70, cy-R*.86), a=.8*e)
            d.oval("FFFFFF", cx, cy, R+12)
            d.oval("6A4C8C", cx, cy, R)
            q = R/165
            d.shape("5C3A34", *arc(cx, cy, R, .28, pi-.28))
            d.rect("F0DDB0/C8A878", cx-150*q, cy-46*q, 300*q, 92*q)
            d.shape("D09A4C", *arc(cx, cy, R, pi+.29, 2*pi-.29))
            for yy in (-46, 46):
                d.line("FFFFFF", 7, (cx+R+20, cy+yy*q), (cx+R+80, cy+yy*q), a=e)
            d.line("FFFFFF", 7, (cx+R+50, cy-46*q), (cx+R+50, cy+46*q), a=e)
    lab(img, "1 mm", 640, 1640, 84, VANG, ease(u, day+.2, day+.6), black=True)
