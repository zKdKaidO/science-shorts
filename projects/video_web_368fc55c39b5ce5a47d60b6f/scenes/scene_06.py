from ..chung import *


def khung6(img, add, u, D):
    nap, nhan_, dg, kia, lop, ghep, st = at(6, "Khi nạp"), at(6, "nhận thêm"), at(6, "Các ion dương"), at(6, "Ở điện cực"), at(6, "những lớp"), at(6, "vào một khối"), at(6, "gọi là siêu")
    co = ease(u, ghep-.2, ghep+1)
    with vector_layer(img) as d:
        xuong(d, u, 0)
        d.rect("2A2422/16120F", 0, 0, 1080, 1920)
        glow(d, "3A8AC0", 540, 1200, 700, .30)
        with d.group(540, 1210, 0, mix(1, .74, co), anchor=(540, 1210)):
            if co > 0:
                rrect(d, "0E0C0C", 40, 716, 1000, 988, 40, a=co)
                rrect(d, "A9A299/8E8880", 50, 726, 980, 968, 34, a=co)
            rrect(d, "2F86BE/1F5E90", 74, 750, 932, 920, 20)
            # mỗi điện cực là một xương sống có răng
            rang = [(y, 262) for y in (830, 990, 1150, 1310, 1470, 1610)]
            for g, x0 in ((1, 74), (-1, 1006)):
                d.rect("6A4A08", x0 if g > 0 else x0-76, 750, 76, 920)
                d.rect(VANG if g > 0 else "D9A23A", x0 if g > 0 else x0-68, 750, 68, 920)
                for y, L in rang:
                    P = [(x0+g*(60+L*i/8), y+9*sin(i*1.1+y)) for i in range(9)]
                    d.line("6A4A08", 54, *P)
                    d.line(VANG if g > 0 else "D9A23A", 42, *P)
            d.rect("0E0C0C", 520, 750, 40, 920, a=.8)
            for i in range(24):
                d.line("F4F0E8", 9, (528, 762+38*i), (552, 780+38*i))
            f = ease(u, nap, nhan_+1.0)
            f2 = ease(u, kia-.2, kia+1.0)
            # điện tích trên bề mặt: bên trái âm, bên phải dương
            n = 0
            for y, L in rang:
                for i in range(6):
                    for s in (-1, 1):
                        n += 1
                        x = 150+30+42*i
                        k = ease(f, .6*rnd(n), .6*rnd(n)+.4)
                        e_(d, mix(108, x, k), mix(750+920*rnd(n, 1), y+s*8, k), .72, min(1, 4*k))
                        k2 = ease(f2, .6*rnd(n), .6*rnd(n)+.4)
                        X = 1080-x
                        d.oval("6A4A08", X, y+s*8, 14, a=k2)
                        d.oval("FFFFFF", X, y+s*8, 11, a=k2)
                        d.line("6A4A08", 4, (X-6, y+s*8), (X+6, y+s*8), a=k2)
                        d.line("6A4A08", 4, (X, y+s*8-6), (X, y+s*8+6), a=k2)
            # ion trong dung dịch áp sát hai bên
            a1, a2 = ease(u, dg-.2, dg+1.4), ease(u, kia+.1, kia+1.7)
            n = 0
            for y, L in rang:
                for i in range(5):
                    for s in (-1, 1):
                        n += 1
                        for trai, a, c in ((1, a1, "FF9A5A"), (0, a2, "BFE8FF")):
                            hx0 = 395+110*rnd(n, 2) if (trai and n % 3) or (not trai and n % 3 == 0) else 585+100*rnd(n, 2)
                            if trai:
                                hx0 = 390+115*rnd(n, 2)
                                tx = 180+44*i
                            else:
                                hx0 = 575+115*rnd(n, 2)
                                tx = 1080-(180+44*i)
                            hy = 780+860*rnd(n, 3+trai)
                            k = ease(a, .5*rnd(n, 6), .5*rnd(n, 6)+.5)
                            X = mix(hx0+9*sin(u*2+n), tx, k)
                            Y = mix(hy+9*cos(u*1.7+n), y+s*41, k)
                            d.oval("123A5A", X, Y, 18)
                            d.oval(c, X, Y, 15)
                            d.line("123A5A", 4, (X-7, Y), (X+7, Y))
                            if trai:
                                d.line("123A5A", 4, (X, Y-7), (X, Y+7))
            e = win(u, lop, ghep-.1, .3)
            if e > 0:
                ring(d, "FFFFFF", 11, 250, 1150, 118+6*sin(u*4), 84+4*sin(u*4), a=e)
                ring(d, "FFFFFF", 11, 830, 1150, 118+6*sin(u*4), 84+4*sin(u*4), a=e)
        k = ease(u, st-.2, st+.4)
        ring(d, DEN, 13, 540, 1210, 520, 500, a=0)
        if k > 0:
            s = .74
            a, b, w, h = 540-500*s-22, 1210-494*s-22, 1000*s+44, 988*s+44
            d.line(DEN, 16, (a+30, b), (a+w-30, b), (a+w, b+30), (a+w, b+h-30), (a+w-30, b+h), (a+30, b+h), (a, b+h-30), (a, b+30), (a+30, b), a=k)
