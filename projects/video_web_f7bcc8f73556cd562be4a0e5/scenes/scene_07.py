from ..chung import *


def khung7(img, add, u, D):
    hap, may, phan, so, chenh, loai = at(7, "Có những khí"), at(7, "Mây sáng"), at(7, "phản xạ"), at(7, "Vì thế"), at(7, "Chênh lệch"), at(7, "loại mây nào")
    g = ease(u, so-.3, so+.5)
    h = ease(u, chenh-.3, chenh+.5)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                for i in range(50):
                    d.rect("FFB890", 0, 960+12*i, 1080, 1580-960-12*i, a=.0095)
                d.shape("FF9A3A/8A2418", *[(x, 1580+16*sin(x*.008)) for x in range(0, 1100, 20)], (1080, 1920), (0, 1920))
                d.line("FFE0A0", 12, *[(x, 1580+16*sin(x*.008)) for x in range(0, 1100, 20)])
                e = ease(u, hap, hap+.8)
                for i in range(8):
                    x = 110+122*i
                    c = blend("FFB040", "C8283C", i/7)
                    an = i in (2, 5)
                    y1 = mix(720, 1190, e) if an else 720
                    for j in range(11):
                        t = (j/11+u*.12) % 1
                        y = 1560-(1560-720)*t
                        a = 1 if y > y1 else .10
                        d.line(c, 15, *[(x+13*sin(q*.8+u*2), y-q*7) for q in range(8)], a=a*min(1, 6*t)*min(1, 6*(1-t)))
                    if an and e > 0:
                        for q in range(6):
                            hx, hy = x+42*cos(q*1.05+u), 1150+38*sin(q*1.05+u)
                            d.oval(LANH, hx, hy, 15, a=e)
                k = pop(u, may-.1)
                if k > 0:
                    with d.group(690, 1010, 0, k):
                        for px, py, r in ((-190, 26, 66), (-100, -14, 88), (10, -34, 104), (120, -10, 86), (200, 28, 62)):
                            d.oval("FFF0E4", px, py, r)
                        rrect(d, "FFF0E4", -240, 10, 490, 84, 42)
                    f = ease(u, phan-.4, phan+.2)
                    for i in range(3):
                        x = 610+90*i
                        d.line(VANG, 14, (x-130, 680), mix2((x-130, 680), (x, 900), min(1, f*2)))
                        if f > .5:
                            arr(d, VANG, 14, (x+8, 896), (x+110, 690), (f-.5)*2)
        if g > 0 and h < 1:
            with d.group(1150*(1-g)-1150*h, 0):
                rrect(d, "12060A", 50, 800, 980, 700, 34, a=.9)
                for i in range(1, 6):
                    d.line("6A3A3C", 4, (90, 800+116*i), (990, 800+116*i), a=.6)
                for n, (c, F) in enumerate((("E8E4E0", lambda t: .78+.12*t), ("D07AE8", lambda t: .56+.12*t+.12*max(0, sin(t*31))**6), (VANG, lambda t: .26+.20*t+.05*sin(t*19)))):
                    e = ease(u, so+.35*n, so+1.+.35*n)
                    d.line(c, 11, *part([(100+880*i/90, 1440-600*F(i/90)) for i in range(91)], e))
                for i, (t, v) in enumerate(((.07, .29), (.2, .31), (.33, .35), (.5, .30), (.64, .46), (.78, .42), (.92, .44))):
                    k = pop(u, so+1.+.1*i)
                    x, y = 100+880*t, 1440-600*v
                    d.line("FFFFFF", 6, (x, y-54*k), (x, y+54*k), a=.8)
                    d.oval("FFFFFF", x, y, 17*k)
        if h > 0:
            with d.group(1150*(1-h), 0):
                hanh(d, 540, 1190, 280, u, 1., .7)
                e = ease(u, loai-.7, loai)
                for i, (x, y) in enumerate(((330, 1080), (520, 1290), (690, 1120))):
                    with d.group(x+14*sin(u*.8+i), y, 0, .5*max(.01, pop(u, loai-.7+.2*i))):
                        for px, py, r in ((-110, 20, 56), (-20, -22, 84), (90, 8, 64)):
                            d.oval("FFF0E4", px, py, r, a=.8)
                        rrect(d, "FFF0E4", -160, 10, 310, 66, 33, a=.8)
                        P = arc(-8, -20, 26, -pi, .62, n=20)+[(0, 18), (-6, 34)]
                        d.line("5A1C1A", 16, *P)
                        d.oval("5A1C1A", -6, 58, 10)
