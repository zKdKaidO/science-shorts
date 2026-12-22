from ..chung import *


def khung4(img, add, u, D):
    phan, tro, ve, tu, don, gan = at(4, "phần lớn"), at(4, "rồi phản xạ"), at(4, "Còn vệ tinh"), at(4, "Nó tự gửi"), at(4, "rồi đón"), at(4, "Người ta gán")
    g = ease(u, ve-.3, ve+.6)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            d.rect("7AB4E8/BFE0F0/F4E4C0", 0, 0, 1080, 1920, a=1-g)
            mo_tren(d, 900, .55*(1-g), "1A2A5A")
        Y = 1640
        d.rect("3A3468/1C1840", 0, Y, 1080, 1920-Y)
        for i, (x, w, h) in enumerate(((60, 150, 260), (230, 120, 360), (370, 170, 220), (560, 130, 300), (710, 110, 230))):
            nha(d, x, Y, w, h, ("E8DCC0", "D8A890", "C8C0E0")[i % 3], g > .5)
        if g < 1:
            with d.group(0, -700*g):
                glow(d, "FFE08A", 180, 820, 260, .8*(1-g))
                d.oval("FFD24A", 180, 820, 84, a=1-g)
            a = 1-g
            H = (290, Y-370)
            f = ease(u, phan, tro)
            arr(d, "FFF0A0", 16, (220, 900), (285, Y-380), f, a)
            Q = (880, 1250)
            arr(d, "FFFFFF", 14, (310, Y-390), (Q[0]-80, Q[1]-10), ease(u, tro, tro+.8), a)
            with d.group(*Q, -.10):
                rrect(d, "0A0820", -70, -130, 140, 270, 26, a=a)
                rrect(d, "BFE0F0", -58, -112, 116, 226, 14, a=a)
                for i in range(3):
                    d.rect("8A6A9C", -50+38*i, 20-26*(i % 2), 30, 80+26*(i % 2), a=a)
                d.oval("0A0820", -46, -120, 9, a=a)
        if g > 0:
            x = mix(1300, 860, g)+20*sin(u*.5)
            y = 860
            dash(d, "9C8AE0", 6, (0, y), (1080, y), a=.4*g, off=-u*30)
            e = ease(u, tu, tu+.5)
            if e > 0:
                d.shape("C0A8FF", (x-40, y+60), (60, Y-60), (560, Y-60), a=.16*e)
                for i in range(4):
                    t = (u*.55+i/4) % 1
                    M = mix2((x-40, y+60), (310, Y-120), t)
                    w = 40+190*t
                    r = atan2(Y-120-y-60, 310-x+40)
                    d.line("FFFFFF", 11, *[(M[0]+w*sin(-r)*q+18*(1-q*q)*cos(r), M[1]+w*cos(r)*q+18*(1-q*q)*sin(r)) for q in [-1+j/5 for j in range(11)]], a=e*(1-.5*t))
            e = ease(u, don-.1, don+.3)
            if e > 0:
                for i in range(3):
                    t = (u*.6+i/3) % 1
                    M = mix2((400, Y-280), (x-20, y+70), t)
                    d.line(HONG, 13, *arc(M[0]-40, M[1]+40, 60+30*t, -1.35, -.15), a=e*(1-.3*t))
            with d.group(x, y, .10, .95):
                ve_tinh(d)
            for i, c in enumerate(("F060F0", "6AE05A", "5A6AFF")):
                k = pop(u, gan+.25*i)
                if k > 0:
                    with d.group(150+160*i, 1000, 0, k):
                        rrect(d, "0A0820", -68, -68, 136, 136, 26)
                        rrect(d, c, -58, -58, 116, 116, 20)
                        d.line("FFFFFF", 8, *[(-44+88*j/20, 20*sin(j*(.5+.25*i)+u*5)) for j in range(21)])
