from ..chung import *


def khung7(img, add, u, D):
    kc, dua, nam, voi, khi, chi, dien = at(7, "Khoảng cách"), at(7, "Đưa chiếc"), at(7, "tờ giấy"), at(7, "Với hạt"), at(7, "luồng khí"), at(7, "Chỉ nhìn"), at(7, "riêng lực")
    g1 = ease(u, dua-.5, dua+.1)
    g2 = ease(u, voi-.3, voi+.4)
    ban = 1520
    with vector_layer(img) as d:
        vuon(d, u, ban if .5 < g1 and g2 < .5 else 0)
        if g1 < 1:
            a = 1-g1
            with d.group(-1150*g1, 0):
                hoa(d, HX, HY, 1, u)
                glow(d, "FFFFFF", 500, 1245, 260, .7)
                buom(d, BX, BY, 1.12, .75)
                e = ease(u, kc-.1, kc+.4)
                arr(d, "FFFFFF", 13, (740, 1250), (740, 1172), a=e, head=30)
                arr(d, "FFFFFF", 13, (740, 1250), (740, 1326), a=e, head=30)
        elif g2 < 1:
            with d.group(-1150*g2, 0):
                f = ease(u, dua+.3, nam)
                Y = mix(1240, 830, f)
                thuoc(d, 540, Y, 0, 1, 1, 1)
                for i in range(11):
                    du = 1-ease(u, dua+.5+.1*rnd(i), nam+.3+.1*rnd(i))
                    q = (-1.1 if i % 2 else 1.1)*du+.08*sin(u*7+i)*du
                    vun(d, 160+76*i, ban-14-22*du, q, 1.15, i)
                e = ease(u, nam-.6, nam)
                arr(d, "FFFFFF", 12, (970, 1180), (970, Y+18), a=e, head=30)
                arr(d, "FFFFFF", 12, (970, 1180), (970, ban-16), a=e, head=30)
        if g2 > 0:
            with d.group(1150*(1-g2), 0):
                d.line("F4E8A0", 90, (520, 1960), (520, 1560))
                d.oval("8A6010", 520, 1530, 330, 150)
                d.oval("E8B428", 520, 1520, 312, 134)
                for i in range(5):
                    hat(d, 270+125*i, 1430+18*abs(i-2), 44, .55)
                j = 9*sin(u*18)*ease(u, voi+.6, voi+1)
                X, Y = 520+j, 1270
                for q in (-.5, 0, .5):
                    d.line("C89A20", 15, (X+90*q, Y+80), (520+130*q, 1400), a=.9)
                hat(d, X, Y, 118, 1, .1*sin(u*3))
                e = ease(u, khi-.1, khi+.5)
                for i, y in enumerate((1160, 1260, 1360)):
                    P = [(mix(20, 340, t/14), y+16*sin(t*.8-u*6+i)) for t in range(15)]
                    d.line("FFFFFF", 14, *part(P, e), a=.9*e)
                arr(d, "FFFFFF", 24, (330, 1260), (385, 1260), a=e, head=60)
                e = ease(u, chi, chi+.5)
                w = .75+.25*sin(u*6) if u > dien else 1
                arr(d, DUONG, 26, (X, 1130), (X, 900), a=e*w, head=60)
                hoi(d, X+130, 960, 1.1*pop(u, dien), 1)
                dau_(d, 520, 800, 40, True, e)
                dau_(d, 420, 800, 40, True, e)
                dau_(d, 620, 800, 40, True, e)
