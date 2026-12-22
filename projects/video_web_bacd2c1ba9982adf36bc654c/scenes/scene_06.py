from ..chung import *


def khung6(img, add, u, D):
    tren, duoi_, mong, day_, hai, bo = at(6, "Trên cùng"), at(6, "phía dưới"), at(6, "nếu lớp"), at(6, "Nếu lớp này" if False else "Nếu lớp", 2) if False else at(6, "rất dày"), at(6, "Hai mô hình"), at(6, "những bộ")
    Y = 830
    k0 = ease(u, .1, .9)
    h1 = mix(120, 250, ease(u, mong-.3, mong+.8)) if u > mong-.3 else 120*k0
    h2 = mix(120, 740, ease(u, day_-.9, day_+.8)) if u > day_-.9 else 120*k0
    with vector_layer(img) as d:
        d.rect("0F1A3A/0B1328/060A16", 0, 0, 1080, 1920)
        for i in range(30):
            d.oval("FFFFFF", rnd(i)*1080, rnd(i, 1)*620, 2+2*rnd(i, 2), a=.4)
        for X, h, tt, td in ((110, h1, mong, 0), (580, h2, day_, 1)):
            W = 390
            m = ease(u, duoi_-.2, duoi_+.6)
            # nước hoặc vùng dưới đáy
            if u > mong-.3:
                f = ease(u, tt-.2, tt+.8)
                d.rect("1E7FA8/0B2E52", X, Y+h, W, 1920-Y-h, a=.75*f)
            bang(d, X, Y, W, h, u, am=0, nut=False)
            n = 24
            for i in range(n):
                q = (i+.5)/n
                d.rect(blend("BFEAFF", "FF7A3C", q), X, Y+h*i/n, W, h/n+1, a=.80*m*(.25+.75*q))
            for i in range(4):
                d.line("FFFFFF", 4, *[(X+60+90*i+9*sin(j*1.7+i), Y+h*j/8) for j in range(9)], a=.25)
            d.rect("FFFFFF", X, Y, W, 11)
            glow(d, LANH, X+W/2, Y, 170, .55*win(u, tren, duoi_+.4))
            # đường nhiệt cùng hai đầu
            e = ease(u, tt+.4, tt+1.6)
            if e > 0:
                P = [(X+60, Y+16), (X+W-60, Y+h-14)]
                d.line("0B1328", 18, P[0], mix2(*P, e), a=.5)
                d.line("FFFFFF", 10, P[0], mix2(*P, e))
                d.oval("FFFFFF", *mix2(*P, e), 15)
                d.line(AM, 8, (X-22, Y), (X-22, Y+h*e))
            # dãy tín hiệu khác nhau
            b = ease(u, bo-.6, bo+.6)
            V = (.86, .92, .96, .98, 1., 1.) if not td else (.30, .40, .52, .64, .78, .92)
            for i in range(6):
                H = 128*V[i]*b
                rrect(d, "FFE3A8/FF9A5C", X+24+60*i, Y-22-H, 42, H, 8, a=b)
            if hai < u < bo+.5:
                for i in range(3):
                    q = (u*.7+i/3) % 1
                    song_am(d, u, X+90+105*i, mix(Y+h*.6, Y-90, q), mix(Y+h*.6, Y-90, q)-56, 11, 50, sin(pi*q)*win(u, hai, bo+.5), 7, "FFF0D8")
