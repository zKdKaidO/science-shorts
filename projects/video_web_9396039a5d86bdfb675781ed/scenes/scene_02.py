from ..chung import *


def khung2(img, add, u, D):
    ty, ho, bang = at(2, "một chuyện"), at(2, "Mặt hồ"), at(2, "bị phủ")
    with vector_layer(img) as d:
        troi(d, u, 1000)
        Y = 1500
        m = mix(Y+40, 960, ease(u, ho-.6, ho+.9))
        d.rect("A8663F", 0, 985, 1080, 540)
        for i in range(5):
            d.line("8A4E30", 4, (0, 1040+90*i), (400, 1025+90*i, 700, 1062+90*i, 1080, 1040+90*i), a=.5)
        if m < Y:
            nuoc(d, u, m, Y+30, x0=-20, x1=1100, bien=mix(8, 11, ease(u, ho, bang)))
            g = ease(u, bang-.5, bang+.9)
            # nửa trái đóng băng
            if g > 0:
                X = 540*g
                d.shape("F4FBFA/BFDDE0/8FB9C2", (-10, m-26), (X, m-26), (X-10, m+58), (X-60, m+74), (-10, m+66), a=.97)
                d.line("FFFFFF", 7, (-10, m-24), (X, m-24))
                for i in range(7):
                    if 80*i+30 < X:
                        d.line("8DB4BE", 4, (80*i+30, m-20), (80*i+52, m+18), (80*i+36, m+60), a=.7)
            gio(d, u, m-70, ease(u, ho+.6, ho+1.4))
            e = ease(u, bang+.3, bang+1)
            dash(d, "FFFFFF", 5, (540, 700), (540, 1690), a=.55*e)
            for i in range(24):
                k = 555+rnd(i)*520
                q = 26*sin(u*2.6+k*.01)
                if e > 0:
                    d.oval("FFD9AE", k+q, Y-8-10*abs(cos(u*2.6)), 4, a=.8*e)
        day_cat(d, Y, 96, 30)
        b = win(u, .4, ho-.2, .4)
        for i in range(11):
            glow(d, NUOC, 96*i+48+24, Y-26, 40, .45*b*ease(u, .4+.12*i, .8+.12*i))
