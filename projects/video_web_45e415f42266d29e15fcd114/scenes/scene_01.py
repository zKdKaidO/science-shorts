from ..chung import *


def khung1(img, add, u, D):
    pha, giu, minh = at(1, "phá một"), at(1, "bao nhiêu"), at(1, "Mình có")
    g = ease(u, minh-.2, minh+.6)
    with vector_layer(img) as d:
        san(d, u, 1340)
        if g < 1:
            with d.group(-1150*g, 0):
                W, H = 150, 66
                va = pha+.45
                n = 0
                for j in range(10):
                    for i in range(-1, 8):
                        x = i*W+(W/2 if j % 2 else 0)-30
                        y = 760+j*H
                        n += 1
                        r = hypot(x+W/2-560, (y+H/2-1070)*1.2)
                        if 370 < x+W/2 < 0:
                            continue
                        c = ("C2543A", "B04A34", "CE6446", "A8442E")[int(4*rnd(n))]
                        if r > 330:
                            rrect(d, "5E2A20", x, y, W, H, 5)
                            rrect(d, c, x+4, y+4, W-8, H-8, 5)
                            continue
                        t = max(0, u-va-r/1500)
                        if t <= 0:
                            rrect(d, "5E2A20", x, y, W, H, 5)
                            rrect(d, c, x+4, y+4, W-8, H-8, 5)
                            continue
                        nguyen = n % 9 == 0
                        for p in range(1 if nguyen else 3):
                            vx = (x+W/2-560)*.9+(rnd(n, p)-.5)*260
                            vy = -300*rnd(n, p+3)
                            dat = 1480+230*rnd(n, p+6)
                            yy = y+H/2+vy*t+1500*t*t
                            tt = t
                            if yy > dat:
                                tt = (-vy+sqrt(vy*vy+6000*max(1, dat-y-H/2)))/3000
                                yy = dat
                            X = x+W/2+vx*min(t, tt)+(p-1)*(0 if nguyen else 40)
                            rr = (rnd(n, p+8)-.5)*6*min(t, tt)
                            with d.group(X, yy, rr*(.2 if nguyen else 1)):
                                if nguyen:
                                    k = ease(u, giu, giu+.4)
                                    rrect(d, blend("5E2A20", "FFE0A0", k), -W/2-6*k, -H/2-6*k, W+12*k, H+12*k, 8)
                                    rrect(d, c, -W/2+4, -H/2+4, W-8, H-8, 5)
                                else:
                                    d.shape("5E2A20", (-34, -28), (24, -33), (36, 8), (6, 34), (-32, 24))
                                    d.shape(c, (-29, -23), (20, -28), (30, 7), (5, 28), (-27, 19))
                # búa
                f = ease(u, pha-.4, va)
                b = ease(u, va, va+.9)
                if b < 1:
                    q = mix(-1.0, .25, f**3)-1.4*b
                    with d.group(1010+300*b, 1560, q-.55):
                        d.line("3A2418", 40, (0, 0), (-0, -560))
                        d.line("B8824E", 28, (0, 0), (0, -560))
                        rrect(d, "22262C", -130, -640, 240, 118, 14)
                        rrect(d, "8A95A2/5A646E", -122, -632, 224, 102, 10)
                t = u-va
                if 0 < t < .8:
                    for i in range(14):
                        q = i*tau/14
                        d.oval("E8C8A8", 560+(80+420*t)*cos(q), 1070+(60+300*t)*sin(q), 46*(1+t), a=.5*(1-t/.8), k=2)
        if g > 0:
            with d.group(1150*(1-g), 0):
                s, h = 76, 66
                for j in range(8):
                    for i in range(-1, 5):
                        gach(d, -20+i*4*s+(2*s if j % 2 else 0), 1480-j*h, 0, s, h, CAM if (i, j) == (1, 7) else KINH, 1, 5)
                f = (u-minh)*.7-.2
                if 0 < f < 1.2:
                    x = -200+1500*f
                    d.shape("FFFFFF", (x, 880), (x+110, 880), (x-90, 1530), (x-200, 1530), a=.20)
