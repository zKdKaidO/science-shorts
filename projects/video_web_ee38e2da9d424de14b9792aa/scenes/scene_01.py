from ..chung import *


def khung1(img, add, u, D):
    dung, khe, vet = at(1, "Mình dừng"), at(1, "Có một khe"), at(1, "vệt sáng")
    if u < dung-.9:
        anh(img, "b1.jpg", u, -1, dung+1, BOU, focus=(.62, .36), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 700, .7, "0E2A20")
        return
    f = ease(u, dung-.9, dung+.1)
    with vector_layer(img) as d:
        vuon(d, u)
        hoa(d, HX, HY, 1, u if f < 1 else dung)
        g = ease(u, khe-.2, khe+.5)
        glow(d, "FFFFFF", 500, 1245, 260, .75*g)
        d.rect("FFFFFF", 300, 1222, 420, 26, a=.55*g*(.8+.2*sin(u*5)))
        buom(d, mix(1000, BX, f), mix(720, BY, f), 1.12, sin(u*24)*(1-f)+.75*f)
        e = ease(u, vet-.1, vet+.4)
        ring(d, "FFFFFF", 12, 500, 1238, 230, 92, a=e)
        k = win(u, dung, dung+1.6, .15)
        for g2 in (0, 1):
            rrect(d, "FFFFFF", 890+52*g2, 760, 32, 110, 9, a=.95*k)
