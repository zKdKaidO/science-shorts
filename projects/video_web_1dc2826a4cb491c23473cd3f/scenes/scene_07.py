from ..chung import *


def khung7(img, add, u, D):
    mang, tren, nhung, dong_, mot = at(7, "Ta mang mẫu"), at(7, "Trên hành trình"), at(7, "nhóm khảo sát"), at(7, "đồng thời"), at(7, "Một vài điểm")
    if u >= tren-.1:
        a, b = the(img, "bd.jpg", u, tren-.4, D+1, "Bản đồ: NASA/Kyle Turner", y=1245, w=1080, zoom=(1., 1.))
        with vector_layer(img) as d:
            mo_tren(d, 640, .5, "04182C")
            x, y, w, h = b
            Q = [(x+w*(p-.045)/.955, y+h*(q-.17)/.785) for p, q in ((.29, .271), (.28, .317), (.257, .367), (.268, .395), (.289, .425), (.321, .457), (.355, .485), (.40, .50), (.45, .511), (.497, .52), (.538, .53), (.568, .552), (.597, .579), (.622, .61), (.646, .636), (.654, .676), (.662, .713), (.697, .741), (.71, .816), (.749, .851))][::-1]
            f = ease(u, nhung, dong_+1)
            e = 1-.6*ease(u, mot-.2, mot+.3)
            if f > 0:
                d.line("FFFFFF", 7, *part(Q, f), a=.8*e)
                d.oval("FFFFFF", *on(Q, f), 15, a=e)
            q = pop(u, mot)
            if q > 0:
                px, py = Q[8]
                ring(d, NGOC, 13, px, py, 60*q, a=1)
                for i in range(3):
                    t = (u*.35+i/3) % 1
                    ring(d, "FFFFFF", 6, px, py, 60+420*t, a=(1-t)*.5)
        return
    with vector_layer(img) as d:
        bg(d, "0C3A5C/0E5C78/073048", [(NGOC, 540, 1150, 620, .16)])
        shade(d, 540, 1600, 230, 32, .4)
        with d.group(540, 1210, .02*sin(u), 2.0*pop(u, -.2)):
            chai(d, .84, "3FC8A0")
        k = pop(u, mang)
        if k > 0:
            x, y = mix(470, 610, .5+.5*sin(u*.9)), 1290+40*sin(u*1.3)
            R = 230*k
            d.line("06283E", 56, (x+R*.7, y+R*.7), (x+R*.7+170, y+R*.7+170))
            d.line("C88A4A", 38, (x+R*.7, y+R*.7), (x+R*.7+166, y+R*.7+166))
            d.oval("06283E", x, y, R+22)
            d.oval("E8F4F4", x, y, R+10)
            d.oval("1E7A78", x, y, R)
            for i in range(9):
                b, q = tau_*rnd(i)+u*.15, .75*R*sqrt(rnd(i, 1))
                with d.group(x+q*cos(b), y+q*sin(b), i+u*.3, .62*k):
                    if i % 3 == 2:
                        d.oval("B08850", 0, 0, 34, 28)
                    else:
                        te_bao(d, i)
