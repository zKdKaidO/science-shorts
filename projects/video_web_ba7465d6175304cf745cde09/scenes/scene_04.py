from ..chung import *


def khung4(img, add, u, D):
    nhanh, nhay, xa, duoi, nhap, the_, vai = at(4, "nhanh hơn âm thanh"), at(4, "nhảy vọt"), at(4, "Chúng đi ra"), at(4, "Trên đường xuống"), at(4, "nhập lại"), at(4, "Thế là"), at(4, "vài cú")
    with vector_layer(img) as d:
        troi(d, u, 1640)
        x = mix(1250, 330, ease(u, 0, nhanh+.2))
        y = 830
        f = mix(.0, .34, ease(u, nhanh, nhanh+1.0))
        f = mix(f, .5, ease(u, xa, xa+1.2))
        f = mix(f, 1, ease(u, duoi, nhap+.6))
        X0 = [x-330*.8, x-190*.8, x-130*.8, x-60*.8, x+30*.8, x+190*.8, x+320*.8]
        dich = [560, 566, 574, 582, 900, 908, 918]
        dich = [v+(x-330) for v in dich]
        if f > .01:
            song_xien(d, X0, y+16, 1640, dich, u, .92, "FFFFFF", 8, xong=f)
        e = win(u, nhay-.2, xa+.3)
        if e > 0:
            for q in (0, 3, 6):
                P = (mix(X0[q], dich[q], .15), y+130)
                ring(d, DO, 9, P[0], P[1], 40+10*sin(u*8), a=e)
        with d.group(x, y, 0, .8):
            cu(d)
        # hai cú lớn dưới đất
        for i, X in enumerate((571, 909)):
            t = vai-.4+.35*i if i else vai-.7
            e = ease(u, nhap+.4, nhap+1)
            glow(d, DO, X, 1640, 150, .7*e)
            k = pop(u, the_+1.2+.5*i if the_+1.2+.5*i < vai else vai)
            for w, c in ((66, "0C1830"), (46, DO)):
                d.line(c, w, (X, 1800), (X, 1800-150*k), a=1 if k > 0 else 0)
        with d.group(230, 1790, 0, .9):
            nguoi(d)
