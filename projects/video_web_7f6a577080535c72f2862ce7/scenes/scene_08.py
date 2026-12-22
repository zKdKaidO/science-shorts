from ..chung import *


def khung8(img, add, u, D):
    nhac_, vat, sau, hai_, tam_, di = at(8, "nhấc cốc"), at(8, "Vật chất"), at(8, "Để biết"), at(8, "Có hai"), at(8, "Tấm đã"), at(8, "và vật chất")
    with vector_layer(img) as d:
        phong(d, u)
        g = ease(u, hai_-.2, hai_+.7)
        giay(d, 130, 700, 820, 800, 1-g)
        h = win(u, nhac_-.1, vat+.2, .7)
        s = mix(1, 1.0, g)
        if g < 1:
            with d.group(540, 1540-60*h, .03*h, s, anchor=(540, 1540)):
                coc(d, 540, 760, 640, 780, u, 1-g)
        v = ease(u, vat-.1, vat+1.2)
        # hai vòng câu hỏi
        L, R = (290, 1180), (790, 1180)
        for (x, y), t in ((L, tam_), (R, di)):
            if g > 0:
                e = ease(u, t, t+.4)
                d.oval("22264E", x, y, 222*g, a=.95*g)
                ring(d, blend("8A86C8", "FFC46B", e), 12+6*e, x, y, 222*g, a=g)
        if g > 0:
            P = [(290+120*sx*(abs(sx)**0), 1180+130*sy) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
            for p, q in zip(P, P[1:]):
                dash(d, "FFF2C8", 8, p, q, a=.9*g, off=u*20)
        n = 14
        for i in range(n):
            x0, y0 = 540+230*(rnd(i, 1)*2-1), 930+520*rnd(i, 2)
            q, r = i*2.39996, 160*sqrt((i+.5)/n)
            x = mix(x0+22*sin(u*.9+i), R[0]+r*cos(q)+7*sin(u*1.3+i), g)
            y = mix(y0+20*cos(u*.8+i)-60*h, R[1]+r*sin(q)+7*cos(u*1.1+i), g)
            soi(d, x, y, i*1.1+.3*sin(u*.7+i), mix(.62, .42, g), HONG if i % 2 else BAC, u, i, v, dau=False)
        k = win(u, sau-.2, hai_-.1, .4)
        if k > 0:
            x, y = 540+130*sin((u-sau)*1.1), 1180+90*sin((u-sau)*.8)
            lup(d, x, y, 175, k)
