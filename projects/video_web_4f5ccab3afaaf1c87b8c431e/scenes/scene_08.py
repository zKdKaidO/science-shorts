from ..chung import *


def khung8(img, add, u, D):
    tro, coc, luong, day_, nhan_ = at(8, "Trở lại"), at(8, "Cùng một")-.1, at(8, "lượng nước"), at(8, "Còn ở đây")-.1, at(8, "nhận được")
    with vector_layer(img) as d:
        if u < coc:
            nen_mua(d, u)
            k = ease(u, tro-.3, tro+.6)
            khay(d, 60, 960, 460, 400, u, .72, .5, [1, .8, 1, .9, .7, 1, .85], seed=0)
            khay(d, 560, 960, 460, 400, u, .72, .02, [.3*(i % 2)+.1*k for i in range(7)], seed=1)
            hoi(d, 540, 800, 1.2, .9*(1-k), MAM)
            return
        if u < day_:
            nen_mua(d, u)
            for i in range(40):
                f = (u*.95+rnd(i)) % 1
                x = rnd(i, 1)*1080
                giot(d, x, mix(560, 1950, f), 8+6*rnd(i, 2), a=.8*min(1, f*6)*(0 if 330 < x < 750 and f > .30 else 1))
            f = ease(u, coc+.2, luong+1.6)
            x0, x1, y0, y1 = 340, 740, 940, 1500
            yy = mix(y1-10, 1050, f)
            q = lambda y: 34*(y-y0)/(y1-y0)
            P = [(mix(x0+q(yy), x1-q(yy), i/20), yy+7*sin(i*1.2-u*8)) for i in range(21)]
            d.shape("8FD8EE/3E94B8/1F5F80", *P, (x1-34, y1), (x0+34, y1), a=.92)
            d.line("FFFFFF", 6, *P)
            for i in range(7):
                g = (u*1.3+i/7) % 1
                giot(d, 390+50*i, mix(560, yy, g*g), 13, a=min(1, g*5))
            d.line("E8FBFF", 13, (x0, y0), (x0+34, y1), (x1-34, y1), (x1, y0), a=.8)
            for i in range(6):
                y = 1430-72*i
                d.line("FFFFFF", 6, (x1-q(y)-10, y), (x1-q(y)-(64 if i % 2 else 38), y), a=.9)
            return
        g = ease(u, day_, day_+.5)
        d.rect("5FB4CE/2A6C8A/0E2A3E", 0, 0, 1080, 1920)
        P = [(x, 640+12*sin(x*.012+u*2.2)+6*sin(x*.03-u*3)) for x in range(-20, 1110, 20)]
        d.shape("16303F", (-20, -10), *P, (1100, -10))
        d.line("FFFFFF", 9, *P)
        for i in range(8):
            f = (u*.7+rnd(i)) % 1
            x = 80+130*i
            giot(d, x, mix(480, 640, min(1, f*2.4)**2), 13, a=1 if f < .4 else 0)
            if f > .42:
                h = (f-.42)/.58
                ring(d, "FFFFFF", 5, x, 646, 90*h, 13*h, a=1-h)
        for k in range(4):
            f = (u*.55+k/4) % 1
            d.line(SONG, 12, *arc(540, 640, 140+760*f, .5, pi-.5), a=(1-f)*.6)
        v = ease(u, nhan_-.2, nhan_+.4)
        w = .4+.6*v
        c = (540, 1240)
        glow(d, MAM, *c, 380, .30*v)
        hat(d, c[0]+9*w*sin(u*30), c[1]+4*w*sin(u*23), -.2+.035*w*sin(u*27), mix(2.2, 2.7, ease(u, day_, D)), .15+.75*ease(u, nhan_-1.5, D-.3))
        for z in (0, pi):
            for j in range(2):
                d.line(MAM, 12-3*j, *arc(*c, 300+48*j+7*sin(u*9), z-.3, z+.3), a=v)
