from ..chung import *


def khung4(img, add, u, D):
    biet, can, bu, nhip, bm, chinh = at(4, "biết nó"), at(4, "Ta còn"), at(4, "bù lại"), at(4, "Nhiều loài"), at(4, "Bình minh"), at(4, "chỉnh lại")
    # Mặt Trời đi hết cung, đêm xuống, rồi bình minh lại ló
    p = np.interp(u, [0, can, bu+1.6, nhip+1.2, bm-.4, bm+1.0, D], [.10, .22, .72, 1.12, 1.25, 2.03, 2.10])
    q = p if p < 1.25 else p-2.0
    dem = ease(u, nhip+.3, nhip+1.6)*(1-ease(u, bm-.3, bm+1.2))
    rang = ease(u, bm-.3, bm+.8)
    C, R = (540, 1330), 470
    ang = pi+pi*q
    sx, sy = C[0]+R*cos(ang), C[1]+R*1.05*sin(ang)
    with vector_layer(img) as d:
        d.rect(blend(blend("3E93B4", "0E1A3A", dem), "5A6FA0", rang*.7)+"/"+blend(blend("8FCBD2", "1B2C54", dem), "F0A878", rang)+"/"+blend("1F5F7C", "0B2038", dem), 0, 0, 1080, 1920)
        for i in range(60):
            d.oval("FFFFFF", rnd(i)*1080, rnd(i, 1)*1100, 2+2*rnd(i, 2), a=dem*(.5+.4*sin(u*2+i)))
        dashp(d, "FFFFFF", 5, arc(*C, R, pi, tau, R*1.05, 60), a=.4)
        if -.1 < q < 1.1:
            mat_troi(d, sx, sy, 58, min(1, (q+.1)*8, (1.1-q)*8), u)
        d.rect(blend("2F7E97", "10304A", dem)+"/"+blend("123F5C", "081A2C", dem), 0, C[1], 1080, 600)
        d.line("DFF6F4", 6, (0, C[1]), (1080, C[1]), a=.6)
        for i in range(30):
            x = (rnd(i)*1200+u*12) % 1200-60
            d.line("CFF0F0", 4, (x, C[1]+30+rnd(i, 1)*500), (x+22, C[1]+22+rnd(i, 1)*500, x+44, C[1]+30+rnd(i, 1)*500), a=.3)
        dao(d, 930, C[1]-10, .7, to=False)
        X, Y = 440, 1180
        # hướng về tổ không đổi, góc với Mặt Trời thì đổi
        th = atan2(C[1]-20-Y, 930-X)
        a = 1-dem
        if q > .02 and q < .98:
            ts = atan2(sy-Y, sx-X)
            dash(d, NANG, 7, (X, Y), (mix(X, sx, .8), mix(Y, sy, .8)), a=.9*a)
            v = ease(u, biet, biet+.6)*a
            if th-ts > .1:
                d.shape(NANG, (X, Y), *arc(X, Y, 185, ts, th), a=.25*v)
                d.line(NANG, 8, *arc(X, Y, 185, ts, th), a=v)
        arr(d, CHI, 16, (X+110, Y+110*tan(th)), (850, Y+(850-X)*tan(th)), a=.95)
        chim(d, X, Y, th, 1.02, u, vo=.6)
        k = pop(u, can)
        if k > 0:
            gio = 6+12*q if q > 0 else 6
            if bm-.3 < u < chinh:
                gio = 7.4
            elif u >= chinh:
                gio = mix(7.4, 6+12*max(0, q), ease(u, chinh, chinh+.6))
            dong_ho(d, 215, 1560, 125*k, gio)
            d.line("FFE9B0", 6, (300, 1470), (396, 1236), a=.8*min(1, k))
            glow(d, NANG, 215, 1560, 230, .5*win(u, chinh, chinh+2, .3))
