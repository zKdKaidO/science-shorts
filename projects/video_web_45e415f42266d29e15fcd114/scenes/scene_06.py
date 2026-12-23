from ..chung import *


def khung6(img, add, u, D):
    tuc, go, ep, dat, che, lay, dan, cong_ = at(6, "tì trực tiếp"), at(6, "một chỗ gồ"), at(6, "bị ép"), at(6, "Người ta"), at(6, "hạn chế"), at(6, "Lớp ngăn"), at(6, "Nếu dán"), at(6, "hôm sau")
    with vector_layer(img) as d:
        d.rect("5A3438/3E2830/241A22", 0, 0, 1080, 1920)
        glow(d, "F0A070", 540, 1180, 640, .22)
        dem = ease(u, dat, dat+.9)*(1-ease(u, lay+.6, lay+1.7))
        nen_ = ease(u, tuc-.3, tuc+.4)*(1-ease(u, dat-.4, dat+.1))
        tach = mix(150, 26, max(nen_, 0)) if u < dat-.4 else mix(26, 120, ease(u, dat-.4, dat)) if u < dat+.7 else np.interp(u, [dat+.7, dat+1.3, lay+.2, lay+.7], [120, 58, 58, 190])
        if u > dan-.1:
            k = ease(u, dan-.1, dan+.5)
            t2 = ease(u, cong_, cong_+.6)
            tach = mix(190, 40, k)
        T, B = 1180-tach/2, 1180+tach/2
        def mat(y, s):
            P = [(-20, y-s*300)]+[(1100, y-s*300)]
            Q = [(x, y+s*(7*sin(x*.021)+5*sin(x*.047+1)+(24*exp(-((x-560)/52)**2) if s > 0 else 0))) for x in range(1100, -40, -20)]
            return P+Q
        for y, s, c in ((T, 1, KINH), (B, -1, KINH)):
            P = mat(y, s)
            d.shape(tone(c, -.45)+"/"+tone(c, -.1) if s > 0 else tone(c, -.1)+"/"+tone(c, -.45), *P, a=.92)
            d.line("FFFFFF", 8, *P[2:], a=.9)
            for i in range(4):
                yy = y-s*(70+62*i)
                d.line(tone(c, -.5), 5, *[(x, yy+4*sin(x*.013+i)) for x in range(-20, 1110, 40)], a=.5)
        # lớp đệm
        x0 = mix(-1200, 0, dem) if u < lay+.5 else mix(1200, 0, dem)
        if dem > 0:
            rrect(d, "2A1A14", x0-20, 1180-25, 1120, 50, 10)
            rrect(d, "F2C27A/D89A50", x0-20, 1180-21, 1120, 42, 10)
            for i in range(28):
                d.line("B87A3A", 5, (x0+10+40*i, 1163), (x0+26+40*i, 1197), a=.6)
        e = win(u, ep-.4, dat-.3, .3)
        if e > 0:
            glow(d, "FF5A3A", 560, 1180, 170+16*sin(u*8), .85*e)
            for i in range(5):
                x = 200+170*i+20
                arr(d, "FF7A5A", 16, (x, 890), (mix(x, 560, .72), 1120), a=e)
            k = ease(u, ep, ep+.8)
            for i, r in enumerate((1.9, 1.35, 1.0, 2.3)):
                L = (190, 150, 105, 120)[i]
                Q = [(560+L*t*cos(r)+12*sin(t*9+i)*t, 1196+L*t*sin(r)) for t in [j/6 for j in range(7)]]
                d.line("2A1018", 13, *part(Q, k), a=e)
                d.line("FFFFFF", 6, *part(Q, k), a=e)
        e = win(u, che-.4, lay, .3)
        for i in range(7):
            x = 90+150*i
            arr(d, "FFE6B8", 13, (x, 960), (x, 1110), a=e)
        k = ease(u, dan, dan+.6)
        if k > 0:
            # keo dán chết hai mặt
            d.rect("4A4450", 0, T, 1080*k, B-T)
            d.rect("7A7484", 0, T+4, 1080*k, 8)
            for i in range(int(18*k)):
                d.oval("9A94A4", 40+60*i, 1180+6*sin(i*2.2), 9, a=.8)
            t2 = ease(u, cong_, cong_+.4)
            j = 7*sin(u*30)*win(u, cong_, cong_+1.3, .2)
            arr(d, "FFFFFF", 26, (540+j, 1010), (540+j, 800), f=t2)
            d.line("FF5A3A", 26, (470+j, 1110), (610+j, 1250), a=t2)
            d.line("FF5A3A", 26, (610+j, 1110), (470+j, 1250), a=t2)
