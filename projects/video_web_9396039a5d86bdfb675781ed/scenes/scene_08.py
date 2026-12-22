from ..chung import *


from core.khong_gian import Cam3


def khung8(img, add, u, D):
    mat, ve, gio_ = at(8, "Trong bức"), at(8, "quay về"), at(8, "Một cơn gió")
    if u < ve+1.2:
        cam = Cam3((0, .02, .9), -.15+.03*u*.4, mix(.24, .16, ease(u, 0, ve)), mix(3.0, 3.5, ease(u, 0, ve)), 34, sy=200)
        nen3(img, "8A4A30", "D08A58", "5A2A1C", u*.2)
        tang_da(img, cam)
        with vector_layer(img) as d:
            mat_truoc(d, cam)
            k = ease(u, .15, 1.3)
            with d.group(200-420*k, 1240-260*k, -.5*k):
                rrect(d, "FFF0C4/E8C670", -50, -190, 100, 380, 10, a=1-ease(u, .9, 1.3))
                for i in range(18):
                    d.line("4A3518", 4, (50, -176+i*20), (50-(44 if i % 5 == 0 else 26), -176+i*20), a=1-ease(u, .9, 1.3))
            b = win(u, mat, ve, .5)
            for i in range(26):
                f = (u*.12+rnd(i)) % 1
                d.oval("FFDDB0", 1160*f-40, 700+900*rnd(i, 1)+20*sin(u+i), 3+3*rnd(i, 2), a=.5*b)
            # nước dâng phủ lên đá
            w = ease(u, ve-.1, ve+1.1)
            if w > 0:
                y = mix(1950, -60, w)
                P = [(x, y+mat_nuoc(u, x, 16)) for x in range(-20, 1120, 14)]
                d.shape("7FC3BE/3C8086/1D4A56", *P, (1100, 1930), (-20, 1930), a=.96)
                d.line("F2FFFA", 9, *P)
        return
    a = ease(u, ve+1.2, ve+1.9)
    g = ease(u, gio_-.3, gio_+1)
    with vector_layer(img) as d:
        d.rect("7FC3BE/3C8086/1D4A56", 0, 0, 1080, 1920)
        # mặt hồ nhìn từ dưới: các dải sáng phối cảnh
        for j in range(15):
            t = j/14
            y = 40+760*t**1.5
            for i in range(9):
                n = sin(i*1.7+j*2.1+u*(1.2+1.8*g))
                w = (150-90*t)*(1+.3*n)
                x = 540+(i-4)*(230-130*t)+40*sin(j+u*.8)+18*g*sin(u*5+i+j)
                h = (15-9*t)*(.6+.4*n)*(.55+.45*g)
                d.shape("F6FFFA", (x-w/2, y), (x, y-h*2, x+w/2, y+h*g), (x, y+h*2, x-w/2, y), a=a*(.55-.3*t)*(.55+.45*n))
        glow(d, "FFF6D8", 660, 120, 560, .55*a)
        for i in range(6):
            x = 220+150*i
            d.shape("F2FFE8", (x, 0), (x+80, 0), (x+190-50*i, 1600), (x-90-20*i, 1600), a=a*(.06+.03*sin(u*1.1+i*2)))
        day_cat(d, 1540, 190, 66, mau="B98A66/7A5242/33292C")
        for i in range(18):
            x = rnd(i)*1080+34*sin(u*2.4)
            d.oval("FFE2B8", x, 1466-60*rnd(i, 1), 4, a=.8*a)
