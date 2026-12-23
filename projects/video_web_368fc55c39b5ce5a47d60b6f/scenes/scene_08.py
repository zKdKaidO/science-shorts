from ..chung import *


def khung8(img, add, u, D):
    khoan, ai, chong, dien, gui, dat = at(8, "Khoan"), at(8, "ai đã nạp"), at(8, "Chồng quả"), at(8, "Điện thắp"), at(8, "đã gửi"), at(8, "trước khi")
    g = ease(u, ai+.7, chong)
    with vector_layer(img) as d:
        xuong(d, u, 1480)
        if g < 1:
            a = 1-g
            d.rect("27405A/3E6482/7FA0B0", 0, 0, 1080, 1480, a=a)
            d.rect("2F6E92/1C4A68", 0, 1440, 1080, 480, a=a)
            for i in range(14):
                x = (rnd(i)*1200+u*24) % 1200-60
                d.line("A8D8EC", 6, (x, 1500+30*i), (x+70, 1500+30*i), a=.35*a)
        with d.group(540, 1400, 0, mix(1.24, 1, g), anchor=(540, 1400)):
            vom(d, day=.9*ease(u, gui-.3, gui+.5))
            if g < 1:
                a = 1-g
                for i in range(9):
                    x = 100+110*i
                    h = sqrt(max(0, RO*RO-(x-CX)**2)) if abs(x-CX) < RO else 0
                    d.line("8E8880", 20, (x, 985), (x, CY-h), a=a)
                d.rect("26221F", -200, 958, 1480, 48, a=a)
                d.rect("C2BBB0/8E8880", -200, 962, 1480, 38, a=a)
                x = 200+min(u, khoan)*(330/khoan)
                nghieng = .06*win(u, khoan-.1, khoan+.5, .2)
                with d.group(x, 958, nghieng):
                    d.shape("0E0C0C", (-128, -26), (-122, -66), (-70, -74), (-44, -124), (44, -124), (76, -74), (126, -62), (130, -26), a=a)
                    d.shape("FF7A5A/D8503A", (-121, -30), (-116, -62), (-66, -69), (-40, -117), (40, -117), (72, -69), (120, -57), (123, -30), a=a)
                    d.shape("BFE8FF", (-54, -70), (-34, -108), (-4, -108), (-4, -70), a=a)
                    d.shape("BFE8FF", (8, -70), (8, -108), (36, -108), (58, -70), a=a)
                    for w in (-70, 72):
                        d.oval("0E0C0C", w, -24, 26, a=a)
                        d.oval("C9C4BC", w, -24, 12, a=a)
            day_dien(d)
            den(d, (1 if u < khoan else mix(1, .25, ease(u, khoan, khoan+.3))) if u < chong else mix(.25, 1, ease(u, dien, dien+.5)), u)
        hoi(d, 540, 1640, 1.3*pop(u, ai-.1)*(1-g), 1, VANG)
        if g > 0:
            for i in range(5):
                x, y = cho_can(i)
                f = ease(u, chong+.2*i, chong+.2*i+.4)*(1-ease(u, dat+.12*(4-i), dat+.12*(4-i)+.6))
                di = u > dat
                if f > 0:
                    can(d, x, y-(500 if di else 300)*(1-f)**2, .92, f)
            tam_ke(d, ease(u, chong-.2, chong)*(1-ease(u, dat+.5, dat+.9)))
            k = win(u, at(8, "vẫn làm được"), dien, .4)
            if k > 0:
                for s in (-1, 1):
                    f = ease(u, at(8, "vẫn làm được"), at(8, "vẫn làm được")+.9)
                    q0 = -pi/2+s*.15
                    carr(d, "FF8A6A", 24, CX, CY, 335, q0, q0+s*1.36, f=f, a=k)
            k = ease(u, dien, dien+.4)
            P = list(DAY1[::-1])+list(DAY2)
            for i in range(12):
                t = (u*.22+i/12) % 1
                e_(d, *on(P, t), 1.05, k*(1 if .02 < t < .98 else 0))
