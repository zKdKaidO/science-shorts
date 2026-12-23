from ..chung import *


def khung3(img, add, u, D):
    chi, sut, sau_, thu, rut, nhin, mat = at(3, "chỉ trong"), at(3, "trên mặt băng xuất"), at(3, "Chỗ sâu"), at(3, "Hãy thử"), at(3, "rồi rút"), at(3, "Nhìn chỗ"), at(3, "thứ vừa mất")
    if u < sut-.1:
        anh(img, "g1.jpg", u, -1, sut+1, NASA, focus=(.5, .5), zoom=(1.0, 1.12))
        with vector_layer(img) as d:
            mo_tren(d, 720, .70, "0E2238")
    elif u < thu-.1:
        f = ease(u, sut, sau_)
        with vector_layer(img) as d:
            troi_(d, u)
            cat_bang(d, u, 1-.88*f, f)
            e = ease(u, sut+.7, sut+1.2)
            d.line(HO, 10, (SX-150, MAT-46), (SX+150, MAT-46), a=e)
            for x in (SX-150, SX+150):
                d.line(HO, 10, (x, MAT-68), (x, MAT-24), a=e)
            e = ease(u, sau_, sau_+.4)
            arr(d, HO, 13, (SX+190, MAT), (SX+190, MAT+110), a=e)
        lab(img, "10 ngày", 760, 860, 64, "FFFFFF", ease(u, sut-.1, sut+.3), black=True)
        lab(img, "≈ 2 km²", SX, MAT-110, 58, HO, ease(u, sut+.8, sut+1.2), black=True)
        lab(img, "tới 85 m", SX+330, MAT+100, 62, "14506E", ease(u, sau_+.1, sau_+.5), black=True)
    else:
        f = ease(u, rut-.1, nhin+.2)
        with vector_layer(img) as d:
            troi_(d, u)
            d.rect("7A8EA0/4A5E72", 0, 1540, 1080, 380)
            d.rect("D8E8F0", 0, 1540, 1080, 9)
            v = mix(210, 34, f)
            P = smooth([(270, 1536), (290, 1536-v*.6), (400, 1536-v), (540, 1536-v*1.04), (680, 1536-v), (790, 1536-v*.6), (810, 1536)], 8)
            d.shape("12385A", *[(540+(x-540)*1.02, y-6) for x, y in P])
            d.shape("5AD0F4/2A88C0", *P)
            d.line("E8FBFF", 10, *part(P[8:22], 1), a=.7)
            # ống rút nước
            d.line("14283E", 40, (800, 1520), (900, 1520), (960, 1600), (960, 1930))
            d.line("8AD8F4" if 0 < f < 1 else "C8D8E0", 26, (800, 1520), (900, 1520), (960, 1600), (960, 1930))
            if 0 < f < 1:
                for i in range(5):
                    t = (u*1.4+i/5) % 1
                    d.oval("FFFFFF", *on(((800, 1520), (900, 1520), (960, 1600), (960, 1930)), t), 9)
            k = ease(u, thu, thu+.6)
            T, B = [], []
            for i in range(41):
                x = 110+860*i/40
                w = exp(-((x-540)/215)**4)
                yb = 1536-210-8+(210-v)*w
                T.append((x, yb-150-420*(1-k)+0))
                B.append((x, yb-420*(1-k)))
            d.shape("14283E", *[(x, y-7) for x, y in T], *[(x, y+7) for x, y in B[::-1]])
            d.shape("FFFFFF/E4E0F4", *T, *B[::-1])
            for i in range(4, 40, 4):
                d.line("B8B0D8", 6, T[i], B[i], a=.7)
            for x in (150, 930):
                rrect(d, "4A5E72", x-40, 1328+(-420*(1-k)), 80, 212+420*(1-k), 8)
            e = ease(u, mat-.3, mat+.3)
            ring(d, HO, 13, 540, 1490, 330, 80, a=e*(.7+.3*sin(u*5)))
            arr(d, HO, 20, (540, 1060), (540, 1240), a=ease(u, nhin, nhin+.4)*(1-e))
