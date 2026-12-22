from ..chung import *


def khung7(img, add, u, D):
    tam8, phu, bv, xuoc, loi, chi_ = at(7, "tám tiếng"), at(7, "Nhóm còn"), at(7, "Tấm được"), at(7, "có đường"), at(7, "cho nước muối"), at(7, "chỉ một vết")
    with vector_layer(img) as d:
        if u < phu-.1:
            phong(d, u)
            giay(d, 130, 700, 820, 800)
            coc(d, 540, 760, 640, 780, u)
            tam(d, 540, 1190, 330, 360, u, 1-ease(u, .3, tam8+1.2))
        else:
            d.rect("2E4C7C/22386A/161F45", 0, 0, 1080, 1920)
            glow(d, "7FB8E8", 540, 900, 700, .22)
            T = 1130
            mo = ease(u, xuoc-.1, xuoc+.4)
            lan = ease(u, loi, D-.4)
            # thân tấm nhìn cắt ngang, tô dày bằng mạng phân tử
            d.rect("6B5A7A/4A3E62", 0, T, 1080, 470)
            d.rect("161F45", 0, T+470, 1080, 400)
            M = [(60+120*i+(60 if j % 2 else 0), T+66+92*j, (i+j) % 2) for j in range(5) for i in range(10)]
            RR = 60+400*lan
            if lan > 0:
                d.shape("3A5C92", *[(540+RR*cos(q)*(1+.06*sin(5*q+u)), T+RR*.86*sin(q)*(1+.05*sin(7*q))) for q in [pi*i/40 for i in range(41)]], a=.95)
            for i, (x, y, c) in enumerate(M):
                r = hypot(x-540, (y-T)/.86)
                f = ease(RR-r, 0, 130)*lan if lan > 0 else 0
                f = min(1, max(0, f*2))
                soi(d, x+26*f*sin(u*1.3+i), y+26*f*cos(u*1.1+i), (0 if c else pi/2)*.9+f*3*(rnd(i)-.5), .56, HONG if c else BAC, u*(.2+f), i, 1-.25*f, dau=False)
                if f < .4:
                    noi(d, x+58, y+8, 1-2.5*f, .6)
            # lớp cản nước
            k = ease(u, phu, bv-.2)
            g = 26*mo
            c = "FFC46B"
            if k > 0:
                if mo <= 0:
                    d.rect("8A5A20", 0, T-36, 1080*k, 44)
                    d.rect(c, 0, T-32, 1080*k, 34)
                else:
                    d.shape(c, (0, T-32), (540-g-10, T-32), (540-g+8, T-12), (540-g, T+4), (0, T+4))
                    d.shape(c, (1080, T-32), (540+g+10, T-32), (540+g-8, T-12), (540+g, T+4), (1080, T+4))
                    d.line("FFF6D0", 5, (0, T-29), (540-g-12, T-29))
                    d.line("FFF6D0", 5, (540+g+12, T-29), (1080, T-29))
            for i in range(22):
                cc = DUONG if i % 2 else AM
                x = 60+960*rnd(i)+18*sin(u*1.3+i)
                t = (u*.42+rnd(i, 1)) % 1
                y = mix(690, T-62, abs(1-2*t))
                ion(d, x, y, cc, .9, .95)
            if u > loi-.3:
                for i in range(18):
                    t = (u-loi+.3)*.42-i*.10
                    if t <= 0:
                        continue
                    t = t % 1.9 if t < 1.9 else 1.9*rnd(i)+.0
                    f = min(1, t)
                    q = pi*(.12+.76*rnd(i, 3))
                    R = RR*.85*ease(t, .35, 1.3)*(.35+.65*rnd(i, 4))
                    if t < .35:
                        X, Y = mix(540+(rnd(i, 5)-.5)*300, 540, t/.35), mix(960, T, t/.35)
                    else:
                        X, Y = 540+R*cos(q), T+20+R*.8*sin(q)
                    ion(d, X+6*sin(u*2+i), Y, DUONG if i % 2 else AM, .8)
            e = ease(u, chi_, chi_+.4)
            ring(d, "FFFFFF", 12, 540, T-14, 84+8*sin(u*5), a=e)
    lab(img, "8,5 giờ", 540, 1590, 72, "FFC46B", ease(u, tam8, tam8+.4)*(1-ease(u, phu-.4, phu-.1)), black=True)
