from ..chung import *


def khung4(img, add, u, D):
    vua, ba, nam_, nhin, nhom, ngoi, nao_ = at(4, "Vừa qua"), at(4, "đã đi ba"), at(4, "Nắm cát"), at(4, "Nhìn cả"), at(4, "Một nhóm"), at(4, "liệu lúc"), at(4, "não ta")
    t1 = 1.5
    if u < t1:
        anh(img, "cat1.jpg", u, -1, t1+1, STJ, focus=(.5, .5), zoom=(1.25, 1.45))
        with vector_layer(img) as d:
            mo_tren(d, 700, .72, "1A1430")
        return
    g = ease(u, nhom-.3, nhom+.6)
    m = ease(u, nhin-.3, nhin+.5)
    with vector_layer(img) as d:
        nen(d, u)
        if m < 1:
            with d.group(-1150*m, 0):
                thang(d)
                dong_cat(d, .9+(u-t1)*.62, v=250, keo=1.8, r=10)
                # hạt đỏ và ba hàng xóm
                t = ease(u, t1, ba+1.2)
                S0 = (330, bac(330)-40)
                E = ((760, bac(760)-26), (560, bac(560)-150), (900, bac(900)-30), (430, bac(430)-22))
                for j, (ex, ey) in enumerate(E):
                    c = (DO, "FFFFFF", "9FE8FF", "D8A8FF")[j]
                    P = []
                    for i in range(25):
                        f = i/24
                        x = mix(S0[0]+(0, 24, -22, 4)[j], ex, f)
                        yb = bac(x)
                        P.append((x, min(mix(S0[1]+(0, -14, -10, 24)[j], ey, f)-(90, 200, 150, 60)[j]*sin(pi*f)*abs(cos(f*6)), yb-22)))
                    if t > .02:
                        dashp(d, c, 8, P, a=.95, on=1, off=1, f=t)
                    x, y = on(P, t)
                    d.oval("14162E", x, y, 27)
                    hat_cat(d, x, y, 20, j+4, c)
        if m > 0 and g < 1:
            with d.group(1150*(1-m)-1150*g, 0):
                for k, x0 in enumerate((290, 790)):
                    rrect(d, "14162E", x0-215, 760, 430, 860, 46, a=.55)
                    c = (CAT, "5FC8F0")[k]
                    # dòng chảy cùng dáng
                    F = lambda y: x0+34*sin(y*.008-u*2.6)
                    L = [(F(y)-mix(46, 120, ((y-800)/760)**2), y) for y in range(800, 1561, 20)]
                    R = [(F(y)+mix(46, 120, ((y-800)/760)**2), y) for y in range(800, 1561, 20)]
                    d.shape(tone(c, -.12)+"/"+tone(c, -.35), *L, *R[::-1])
                    if k:
                        for j in range(5):
                            dashp(d, "E8FBFF", 7, [(F(y)+(j-2)*mix(18, 46, ((y-800)/760)**2), y) for y in range(800, 1561, 20)], a=.7, on=3, off=3)
                    else:
                        for i in range(260):
                            y = 800+((u*330*(.8+.4*rnd(i))+rnd(i, 1)*760) % 760)
                            w = mix(44, 116, ((y-800)/760)**2)
                            hat_cat(d, F(y)+w*(2*rnd(i, 2)-1), y, 10, i)
        if g > 0:
            with d.group(1150*(1-g), 0):
                # người ngồi yên nhìn màn hình
                rrect(d, "14162E", 610, 880, 400, 300, 28)
                rrect(d, "8FA8F0/5A70C0", 624, 894, 372, 272, 18)
                t = (u % 2.4)
                if int(u/2.4) % 2 == 0:
                    f = (t*1.1) % 1
                    qua_bong(d, 680+110*t, 1140-4*120*f*(1-f), 38, 0, t*4, False)
                else:
                    for i in range(70):
                        f = (t*.6+rnd(i)) % 1
                        hat_cat(d, 660+290*f+20*rnd(i, 1), 930+200*f*f+24*rnd(i, 2), 8, i)
                d.shape("14162E", (110, 1720), (120, 1480, 200, 1400, 300, 1390), (400, 1400, 480, 1480, 490, 1720))
                d.shape("7A6AD0/4A3E98", (122, 1720), (132, 1488, 208, 1412, 300, 1402), (392, 1412, 468, 1488, 478, 1720))
                d.oval("14162E", 300, 1180, 212, 226)
                d.oval("F2B48C", 300, 1180, 200, 214)
                d.shape("3A2430", (96, 1190), (80, 960, 220, 930, 320, 940), (420, 950, 500, 1010, 490, 1080), (400, 1040, 300, 1060, 200, 1060), (150, 1080, 130, 1130, 96, 1190))
                for x in (380, 460):
                    d.oval("FFFFFF", x, 1170, 24, 28)
                    d.oval("14162E", x+8, 1168, 13, 16)
                d.line("A85A40", 9, (400, 1286), (430, 1296, 460, 1284))
                k = ease(u, nao_, nao_+.5)
                if k > 0:
                    glow(d, BONG, 240, 1040, 130, .95*k*(.6+.4*sin(u*3)))
                    glow(d, CAT, 350, 1020, 130, .95*k*(.6-.4*sin(u*3)))
                    hoi(d, 540, 960, 1.0*pop(u, nao_+.5), 1, "FFFFFF")
