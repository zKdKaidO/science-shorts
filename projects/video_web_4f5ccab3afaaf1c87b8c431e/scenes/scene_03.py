from ..chung import *


def khung3(img, add, u, D):
    roi, thu, mic, nghe = at(3, "Mình cho"), at(3, "Thứ từ"), at(3, "Giờ mình"), at(3, "Bạn thử")
    M = 940
    H = (820, 1330)
    with vector_layer(img) as d:
        nen_mua(d, u)
        chu = 1.55
        t = (u-roi) % chu if u > roi else 9.
        lan = u-t if u > roi else 9.
        P = []
        for i in range(56):
            x = i*20-10
            r = abs(x-190)
            am = 16*exp(-r/240)*exp(-max(0, t-.4)*1.8)*(t > .4)
            P.append((x, M+am*sin(r*.06-(t-.4)*15)+3*sin(x*.02+u*2)))
        d.shape("4FA3BE/2A6C8A/12344A", *P, (1110, 1930), (-20, 1930))
        d.line("E8FBFF", 7, *P)
        d.shape("7A5630/4A3420", (-20, 1500), (260, 1480, 700, 1530, 1100, 1490), (1100, 1930), (-20, 1930))
        for i in range(40):
            d.oval("B98A52", rnd(i)*1080, 1540+rnd(i, 1)*340, 5+5*rnd(i, 2), a=.5)
        if u > roi and t < .4:
            giot(d, 190, mix(640, M, (t/.4)**2), 24)
        # xung áp suất đi qua nước
        for k in range(5):
            r = (t-.4)*900-60*k
            if t > .4 and 0 < r < 1000:
                d.line(SONG, 10-1.5*k, *arc(190, M+10, r, .02, pi-.02), a=max(0, .9-r/1100)*(1-.15*k))
        # khoảng cách giọt và hạt
        a = win(u, roi+.5, thu+.2, .4)
        d.line("FFFFFF", 7, (190, 1190), (820, 1190), a=a)
        for x in (190, 820):
            d.line("FFFFFF", 7, (x, 1166), (x, 1214), a=a)
        va = max(0, 1-abs((t-.4)*900-740)/260) if t > .4 else 0
        hat(d, H[0]+9*va*sin(u*60), H[1]+4*va*sin(u*47), -.2+.06*va*sin(u*50), 1.35)
        d.oval("4A3420", H[0], H[1]+52, 90, 14, a=.5)
        k = ease(u, mic, mic+1.2)
        if k > 0:
            x, y = 560, mix(600, 1310, k)
            d.line("0B1720", 14, (x, 560), (x, y-90))
            d.line("6E8A98", 7, (x, 560), (x, y-90))
            rrect(d, "0B1720", x-40, y-96, 80, 180, 38)
            rrect(d, "C7D6DC/7E95A0/40535E", x-33, y-89, 66, 166, 32)
            rrect(d, "22313A", x-33, y-10, 66, 86, 30)
            for i in range(5):
                d.line("9FB6C0", 4, (x-24, y+4+13*i), (x+24, y+4+13*i))
            va2 = max(0, 1-abs((t-.4)*900-500)/240) if t > .4 else 0
            glow(d, SONG, x, y+30, 130, .7*va2)
        g = ease(u, nghe-.4, nghe+.2)
        if g > 0:
            rrect(d, "06121C", 90, 1590, 900, 190, 34, a=.8*g)
            Q = []
            for i in range(181):
                tt = u-(180-i)*.026
                s = (tt-roi) % chu-.95
                v = exp(-max(0, s)*7)*sin(s*95) if 0 < s and tt > mic else 0
                Q.append((118+i*4.7, 1685+64*v+3*sin(i*1.7+u*20)))
            d.line(MAM, 6, *Q, a=g)
