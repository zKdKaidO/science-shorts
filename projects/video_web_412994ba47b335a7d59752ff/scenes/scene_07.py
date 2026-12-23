from ..chung import *


def khung7(img, add, u, D):
    con14, tb, cong_, lap, kem, ba1, ba2, ba3 = at(7, "mười bốn"), at(7, "bảy mươi lăm"), at(7, "Cộng lại"), at(7, "Lặp việc"), at(7, "nếu nhiều"), at(7, "Có thể mồi"), at(7, "cũng có thể"), at(7, "hoặc gặp")
    g = ease(u, lap-.3, lap+.5)
    with vector_layer(img) as d:
        sau(d, u, .8)
        if g < 1:
            for i in range(14):
                k = pop(u, con14-.4+.06*i)
                if k > 0:
                    hai_cau(d, 175+243*(i % 4) if i < 12 else 418+243*(i-12), 790+165*(i//4)-1300*g*0, .25*k, .05*sin(u*2+i), .4, u+i, 1, 1-g)
        if g > 0:
            X0, Y0 = 130, 1130
            V = (.72, .80, .66, .75, .70, .42, .36, .40)
            rrect(d, "061A26", 60, 720, 960, 470, 36, a=.6*g)
            d.line("FFFFFF", 8, (X0-20, 760), (X0-20, Y0), (980, Y0), a=.8*g)
            f = ease(u, lap, kem+.6)*8
            for i, v in enumerate(V):
                k = ease(f, i, i+1)
                c = "FF6A4A" if i > 4 and u > kem else MO
                if k > 0:
                    rrect(d, c, X0+20+104*i, Y0-340*v*k, 74, 340*v*k, 10, a=g)
            for i, t in enumerate((ba1, ba2, ba3)):
                k = pop(u, t-.1)
                if k <= 0:
                    continue
                with d.group(200+340*i, 1430, 0, k):
                    rrect(d, "061A26", -156, -170, 312, 340, 40)
                    rrect(d, "1E6A74", -146, -160, 292, 320, 32)
                    if i == 0:
                        ca(d, 40, 60, 1.1, u, "E8F0D0")
                        hoi(d, -40, -40, .8, 1)
                    elif i == 1:
                        dashp(d, "FFFFFF", 9, smooth([(-116, 90), (-50, -20), (40, 40), (110, -90)], 8), 1)
                        hai_cau(d, -20, 0, .26, -.3, .3, u, 1)
                    else:
                        ca(d, 0, -40, 1.9, u, "8FA8A8")
                        rrect(d, "061A26", -90, 60, 180, 46, 14)
                        rrect(d, MO, -84, 66, 46, 34, 10)
    lab(img, "14 × 75.000", 540, 1450, 92, "FFFFFF", ease(u, tb, tb+.4)*(1-g), black=True)
    lab(img, "≈ 1.050.000 lần cố", 540, 1590, 84, MO, ease(u, cong_, cong_+.4)*(1-g), black=True)
