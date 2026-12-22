from ..chung import *


def khung5(img, add, u, D):
    tram, hop, va, thg, lan_ = at(5, "hơn một trăm"), at(5, "Có cảnh các"), at(5, "Có cảnh chúng"), at(5, "Có cả"), at(5, "Lần này")

    def canh(d, k, w, t):
        """Nội dung một khung phim, gốc ở tâm, bề rộng w."""
        s = w/800
        with d.group(0, 0, 0, s):
            rrect(d, "14162E", -412, -312, 824, 624, 34)
            c = ("5A70C0/3A4A90", "8A5AA8/5A3A78", "3A8A90/245E68")[k % 3]
            rrect(d, c, -396, -296, 792, 592, 24)
            if k % 3 == 0:
                q = .28*sin(t*1.7)
                with d.group(0, 10, q):
                    if (k//3) % 2 == 0:
                        for i, (c2, r) in enumerate(((BONG, 74), ("7FE0C8", 60), ("FFFFFF", 50))):
                            x = max(-190, min(190, (-60+80*i)+190*sin(t*1.7-.6-i*.3)))
                            ball(d, c2, x, 178-r, r)
                    else:
                        P = [(-262+524*i/20, 30+90*sin(t*1.7-.7)*(i/10-1)+12*sin(i*.8+t*5)) for i in range(21)]
                        d.shape(CAT, *P, (262, 180), (-262, 180), a=.92)
                        d.line("FFFFFF", 8, *P, a=.8)
                    d.line("FFFFFF", 14, (-270, -190), (-270, 188), (270, 188), (270, -190), (-270, -190), a=.9)
            elif k % 3 == 1:
                f = (t*.75) % 1
                rrect(d, "FFFFFF", -70, 40, 140, 200, 14, a=.85)
                if (k//3) % 2 == 0:
                    if f < .5:
                        x, y = 0, mix(-300, -30, (f/.5)**2)
                    else:
                        g = (f-.5)/.5
                        x, y = 270*g, -30-4*110*g*(1-g)+220*g
                    ball(d, BONG, x, y, 68)
                else:
                    for i in range(110):
                        ff = (t*.9+rnd(i)) % 1
                        if ff < .45:
                            x, y = 60*(rnd(i, 1)-.5), mix(-290, 36, (ff/.45)**1.6)
                        else:
                            g = (ff-.45)/.55
                            sg = 1 if rnd(i, 2) > .5 else -1
                            x, y = sg*(70+120*g*(.6+rnd(i, 3))), 36+200*g*g
                        hat_cat(d, x, y, 13, i)
            else:
                for i in range(4):
                    d.rect("8FE0D0", -396+198*i, -110+100*i, 198, 14)
                    d.rect("1E4A54", -396+198*i, -96+100*i, 198, 392-100*i-14)
                if (k//3) % 2 == 0:
                    tt = (t*.8) % 2.2/.55
                    i = floor(tt)
                    f = tt-i
                    ball(d, BONG, -396+198*(i+.5+f)*1.0, -110+100*(i+f)-52-4*70*f*(1-f), 48)
                else:
                    for i in range(120):
                        f = (t*.42+rnd(i)) % 1
                        x = -380+760*f
                        d_ = floor((x+396)/198)
                        hat_cat(d, x, -110+100*d_-12-22*abs(sin(f*40+i))*rnd(i, 3), 12, i)

    with vector_layer(img) as d:
        nen(d, u, "3E3A6E/2C2A58/1A1838")
        if u < hop-.1:
            z = ease(u, tram-1.2, tram+1.0)
            w = mix(860, 176, z)
            n = 0
            cot = 6
            for j in range(-6, 12):
                for i in range(-3, 9):
                    x, y = 540+(i-2.5+.5*(1-z)*0)*w*1.05+(0 if z >= 1 else (1-z)*w*.525), 1190+(j-2)*w*.82
                    if x < -w or x > 1080+w or y < 640-w*.1 or y > 1960:
                        continue
                    k = (i*7+j*5+60) % 6
                    a = 1
                    with d.group(x, y):
                        canh(d, k, w, u+.37*((i*3+j*5) % 7))
            mo_tren(d, 760, 1.0, "2C2A58")
        else:
            i = 0 if u < va-.1 else 1 if u < thg-.1 else 2
            t0 = (hop, va, thg)[i]-.1
            k = i+(3 if ((u-t0) > (((va, thg, lan_)[i]-t0)*.5)) else 0)
            f = pop(u, t0, .4)
            e = ease(u, lan_-.2, lan_+.6)
            with d.group(540, mix(1190, 1060, e), 0, mix(.8, 1, f)):
                canh(d, k if u < lan_ else 2+3*(int((u-lan_)/1.6) % 2), 960, u)
            if e > 0:
                for x, r in ((250, .10), (830, -.10)):
                    tay(d, x, mix(2100, 1650, e), .95, .55, r)
