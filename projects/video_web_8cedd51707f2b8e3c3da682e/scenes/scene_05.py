from ..chung import *


def khung5(img, add, u, D):
    ban, nhom, kieng_, ghep, chan, giu = at(5, "một bản lề"), at(5, "Nhóm kỹ"), at(5, "từng phần"), at(5, "ghép hai"), at(5, "để mặt này"), at(5, "giữ nguyên")
    g = ease(u, nhom-.2, nhom+.6)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                q = .55+.42*sin(u*2.2)
                X, Y, L = 540, 1240, 360
                for s in (-1, 1):
                    P = [(X, Y-230), (X+s*L*cos(q), Y-230-L*.62*sin(q)+80), (X+s*L*cos(q), Y+230-L*.62*sin(q)+80), (X, Y+230)]
                    d.shape(("F6EFE4" if s < 0 else "CFC4B8"), *P)
                    d.line("2A141C", 7, *P, P[0], a=.7)
                d.line(KHOA, 16, (X, Y-230), (X, Y+230), a=.5+.5*ease(u, ban-.2, ban+.3))
                carr(d, "FFFFFF", 12, X, Y+20, 250, -2.4, -.75, a=ease(u, ban, ban+.4), ry=130)
        if g > 0:
            with d.group(1150*(1-g), 0):
                f = ease(u, ghep-.2, ghep+1.0)
                dong = 1-ease(u, chan+.2, chan+1.6)
                m = 1+.36*sin(u*2.6)*dong
                m2 = 1+.36*sin(u*2.6+2)*dong
                x = .3+.10*sin(u*.5)
                y1 = mix(1180, 1130, f)
                if f > 0:
                    kieng(d, 540, mix(1900, y1+66, f), 330, m2, x+.5, True, tone(NHOM, -.12))
                kieng(d, 540, y1, 330, m, x, khoa=ease(u, chan, giu))
                e = win(u, kieng_, ghep, .3)
                for i in range(3):
                    p = chieu3((1.05*cos(tau*i/3), -.40, 1.05*sin(tau*i/3)), x)
                    ring(d, KHOA, 9, 540+330*p[0], y1+330*p[1], 48, a=e)
                w = ease(u, giu-.1, giu+.4)
                if w > 0:
                    glow(d, KHOA, 540, 1160, 460, .22*w)
