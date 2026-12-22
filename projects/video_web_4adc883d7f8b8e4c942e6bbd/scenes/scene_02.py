from ..chung import *


def khung2(img, add, u, D):
    chum, bong_, hat_, sao_, nuoc = at(2, "chụm lòng"), at(2, "Cả quả"), at(2, "từng hạt"), at(2, "Sao lần"), at(2, "như hứng nước")
    with vector_layer(img) as d:
        nen(d, u)
        glow(d, "FFE2B0", 540, 1240, 560, .20)
        k = ease(u, .1, chum+.5)
        w = ease(u, nuoc-.2, nuoc+.5)
        for g in (-1, 1):
            with d.group(540, 1240):
                c = "F2B48C"
                o = tone(c, -.55)
                for lan in (0, 1):
                    col, e = (o, 0) if lan == 0 else (c, -13)
                    than(d, col, [(g*430, 560), (g*330, 330), (g*mix(260, 215, k), 160)], (190+e, 180+e, 190+e), 1, 5)
                    for i in range(4):
                        q = -pi/2-g*mix(.55, .32, k)+g*(1.5-i)*mix(.26, .115, k)
                        bx, by = g*(mix(250, 205, k)-(i-1.5)*46), 40+10*i
                        L = (190, 225, 235, 200)[i]
                        than(d, col, [(bx, by), (bx+L*.55*cos(q), by+L*.55*sin(q)), (bx+L*cos(q-g*.18*k), by+L*sin(q-g*.18*k))], (78+e, 72+e, 58+e), 1, 5)
                    d.oval(col, g*mix(235, 190, k), 120, 185+e/2, 175+e/2)
        # lòng bát
        with d.group(540, 1330):
            d.oval("B87850", 0, 0, 260*k+40, 190*k+30, a=.75*k)
            d.oval("9A5E3C", 0, 14, 215*k+30, 150*k+24, a=.7*k)
            f = ease(u, hat_-.2, sao_+.5)
            if f > 0:
                R = 215*f**.5
                bl = blend("E8B040", "4FB8E8", w)
                P = [(R*(1+.07*sin(3*q+u*2)+.05*sin(5*q-u*3))*cos(q), 6+.70*R*(1+.07*sin(3*q+u*2)+.05*sin(5*q-u*3))*sin(q)) for q in [tau*i/60 for i in range(60)]]
                d.shape(tone(bl, .1)+"/"+tone(bl, -.2), *P)
                for i in range(150):
                    q, r = rnd(i)*tau, R*.92*sqrt(rnd(i, 1))
                    hat_cat(d, r*cos(q), 6+.68*r*sin(q), 9, i, a=1-w)
                d.line("FFFFFF", 9, *P, P[0], a=.95)
                if w > 0:
                    for i in range(3):
                        ring(d, "FFFFFF", 5, -20, 0, 60+48*i+20*sin(u*2), (60+48*i+20*sin(u*2))*.6, a=.45*w)
            for i in range(24):
                t = ((u-hat_)*1.7+rnd(i)) % 1
                a = win(u, hat_-.2, sao_+.2, .2)
                hat_cat(d, 20*(rnd(i, 1)-.5), mix(-560, 0, t*t), 9, i, a=a)
        # bóng nằm gọn trong tay trước khi cát tới
        a = win(u, bong_-.3, hat_+.1, .3)
        if a > 0:
            qua_bong(d, 540, 1420-300*(1-ease(u, bong_-.3, bong_+.2))**2, 135, 0, .4, True, a)
