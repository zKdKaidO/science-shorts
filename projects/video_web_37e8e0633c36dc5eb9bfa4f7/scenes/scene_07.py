from ..chung import *


def khung7(img, add, u, D):
    ep, ghep, pha, tran, xuong, vet, kh = at(7, "nó có thể ép"), at(7, "Ghép các"), at(7, "đã phá đường"), at(7, "tràn trên"), at(7, "rồi trở"), at(7, "Vết xói"), at(7, "Khoảnh khắc")
    if u < ghep-.1:
        w = mix(16, 150, ease(u, ep-.2, ghep-.2))
        l = ease(u, .2, ep)
        with vector_layer(img) as d:
            d.rect("DFF4FC/9CCDE4/5A9CC0", 0, 0, 1080, 1920)
            mo_tren(d, 940, 0.57, "14283E")
            for i in range(9):
                y = 800+130*i
                for sg in (-1, 1):
                    d.line("FFFFFF", 7, (540+sg*(110+w/2), y), (540+sg*540, y+26*sin(i)), a=.55)
            top = 780
            n = 24
            Lx, Rx = [], []
            for i in range(n+1):
                t = i/n
                y = mix(1940, mix(1500, top, ease(u, .2, ghep-.4)), t)
                ww = w*(1-t)**.6
                z = 20*sin(i*1.9)+14*sin(i*.8)
                Lx.append((540+z-ww/2-3, y))
                Rx.append((540+z+ww/2+3, y))
            d.shape("1A4A6A", *[(x-13, y) for x, y in Lx], *[(x+13, y) for x, y in Rx[::-1]])
            d.shape("3CB4E4/1A78B8", *Lx, *Rx[::-1])
            for i in range(14):
                t = (u*.6+i/14) % 1
                y = mix(1900, Lx[-1][1]+60, t)
                d.oval("DFF8FF", 540+18*sin(i*2+u*3), y, 7, a=.8)
            e = ease(u, ep-.1, ep+.4)
            for y in (1300, 1500, 1700):
                j = 12*sin(u*6)
                for sg in (-1, 1):
                    arr(d, HO, 24, (540+sg*(w/2+20), y), (540+sg*(w/2+190+j), y), a=e, head=60)
        return
    P = duong_nuoc()
    with vector_layer(img) as d:
        troi_(d, u)
        f0 = ease(u, ghep+.2, pha+.6)
        cat_bang(d, u, 1-.88*ease(u, ghep+.3, xuong), .9*ease(u, ghep+.5, xuong))
        q = 1-ease(u, kh-.1, kh+.6)
        chay(d, u, P, f0, a=mix(.35, 1, q))
        f1 = ease(u, tran-.1, xuong)
        if f1 > 0:
            chay(d, u, TREN, f1, 30, mix(.35, 1, q))
        f2 = ease(u, xuong, vet-.2)
        chay(d, u, XUONG, f2, 26, mix(.35, 1, q))
        vo_bang(d, u, ease(u, pha, tran+.2), s=.9)
        e = ease(u, vet, vet+.4)*q
        d.line(HO, 13, (VX+20, MAT-60), (960, MAT-60), a=e)
        d.line(HO, 13, (960, MAT-90), (960, MAT-30), a=e)
        e = ease(u, kh, kh+.5)
        ring(d, "FFFFFF", 12, 682, 1400, 104+6*sin(u*5), a=e)
        hoi(d, 850, 1370, 1.4*pop(u, kh+.4), 1, HO)
