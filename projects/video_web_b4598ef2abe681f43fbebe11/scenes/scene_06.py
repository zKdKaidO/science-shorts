from ..chung import *


def khung6(img, add, u, D):
    manh, vo, troi_, dat_, muon, nhip = at(6, "Có tín hiệu"), at(6, "có phần do đá"), at(6, "có cả những"), at(6, "Mình thử"), at(6, "Muốn nghe"), at(6, "đúng nhịp")
    g = ease(u, dat_-.3, dat_+.6)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                cx, cy = 540, 2060
                for r, c in ((800, "6A8AD0"), (770, "8A5A4A"), (720, "B86A44"), (430, "FFB040"), (180, "FFF0B0")):
                    d.oval(c, cx, cy, r)
                S = (540, 850)
                for t0, c, x0, y0, w, n in ((manh, "FFB040", 540, 1640, 20, 1.), (vo, "E8A08A", 860, 1330, 12, .6)):
                    e = ease(u, t0-.1, t0+.4)
                    for i in range(4):
                        t = (u*.45+i/4) % 1
                        p = mix2((x0, y0), (S[0], S[1]+70), t)
                        r = atan2(S[1]-y0, S[0]-x0)
                        d.line(c, w, *arc(p[0]-90*cos(r), p[1]-90*sin(r), (70+70*t)*n+40, r-.6, r+.6), a=e*min(1, 5*t)*(1-.4*t))
                e = ease(u, troi_-.1, troi_+.4)
                if e > 0:
                    glow(d, VANG, 120, 760, 230, .8*e)
                    d.oval(VANG, 110, 760, 84, a=e)
                    for i in range(4):
                        t = (u*.6+i/4) % 1
                        x = mix(200, 430, t)
                        d.line(VANG, 11, *[(x+12*sin(j*.9+u*6), 760+80*t-50+14*j) for j in range(9)], a=e*(1-.6*t))
                with d.group(*S, .02*sin(u*30), .8):
                    vt(d)
        if g > 0:
            with d.group(1150*(1-g), 0):
                q = ease(u, muon, muon+.6)
                for i in (3, 4, 5, 0, 1, 2, 6, 7, 8):
                    x = 110+108*i
                    y = 1290+60*(i % 3)
                    if 3 <= i <= 5:
                        y -= 180
                    c = ("5A6AC8", "C86A8A", "4A9A9A")[i % 3]
                    b = 1-.5*q
                    rrect(d, "0A0C28", x-74, y+44, 148, 1572-y-44, 58)
                    rrect(d, c, x-66, y+52, 132, 1560-y-52, 52)
                    d.oval("0A0C28", x, y, 60)
                    d.oval("F0C0A0", x, y, 52)
                    d.shape("3A2A4A", *arc(x, y-6, 54, pi, tau, 48))
                    k = max(0, sin(u*(2.2+rnd(i))+i*2))
                    with d.group(x+10, y-120, 0, .5+.5*k):
                        rrect(d, "FFFFFF", -58, -40, 116, 74, 26, a=.85*b)
                        d.shape("FFFFFF", (-20, 26), (12, 26), (-22, 58), a=.85*b)
                        for j in range(3):
                            d.line("6A6A9A", 8, (-36, -20+17*j), (36-14*j, -20+17*j), a=b)
                d.rect("4A3A6A/2A1E4A", 0, 1560, 1080, 400)
                d.line("8A7AC0", 8, (0, 1560), (1080, 1560))
                # đồng hồ bé xíu trên sàn giữa phòng
                x, y = 540, 1640
                glow(d, TIM, x, y, 120, .6+.3*q)
                d.oval("0A0C28", x, y, 52)
                d.oval("F6F0E0", x, y, 44)
                r = .5*sin(u*pi*2)
                d.line("FF6A5A", 8, (x, y), (x+34*sin(r*3), y-34*cos(r*3)))
                for i in range(2):
                    t = (u+i/2) % 1
                    ring(d, TIM, 8, x, y, 60+(60+150*q)*t, a=1-t)
                e = ease(u, nhip-.4, nhip+.2)
                for i in range(9):
                    X = 140+100*i
                    on_ = (i+int(u*2)) % 2 == 0
                    d.line(TIM, 13, (X, 1790-(34 if on_ else 14)), (X, 1790+(34 if on_ else 14)), a=e)
