from ..chung import *


def khung4(img, add, u, D):
    moi, trong, su, lay, dat, lo = at(4, "Mỗi phím"), at(4, "Trong nước có"), at(4, "sử dụng"), at(4, "Các sắc tố"), at(4, "Đặt hai mẫu"), at(4, "hàng phím vẫn")
    g = ease(u, dat-.3, dat+.6)
    with vector_layer(img) as d:
        bg(d, "0C3A5C/0E5C78/073048", [(NGOC, 540, 960, 600, .14)])
        if g < 1:
            with d.group(-1150*g, 0):
                q = ease(u, lay, lay+1.4)
                F = lambda t: mix(pho(t), pho(t, 1), q)*ease(u, .1+t*.5, .7+t*.5)
                rrect(d, "04141E", 60, 1240, 960, 470, 40, a=.6)
                phim_(d, 90, 1680, 900, 420, F)
                e = win(u, .8, trong, .4)
                for t, c in ((.30, "FFFFFF"), (.86, "FFFFFF")):
                    x = 90+900*t
                    y = 1680-420*F(t)
                    arr(d, c, 13, (x, y-130), (x, y-24), a=e)
                n = 7
                for i in range(n):
                    k = pop(u, trong+.15*i)
                    if k <= 0:
                        continue
                    x, y = 150+130*i+20*sin(u+i), 860+150*rnd(i)+18*sin(u*1.3+i*2)
                    with d.group(x, y, u*.2+i, k*(.8+.4*rnd(i, 3))):
                        te_bao(d, i)
                e = ease(u, su-.1, su+.4)
                for i in range(26):
                    t = (u*.6+rnd(i)) % 1
                    w = .12+.7*rnd(i, 2)
                    x = 90+900*rnd(i, 5)
                    an = (.18 < w < .34 or .66 < w < .75)
                    y = mix(640, 1230, t)
                    if an and t > .42:
                        continue
                    d.line(mau_song(w), 11, (x, y), (x, y+42), a=e*min(1, 5*t)*min(1, 5*(1-t)))
        if g > 0:
            with d.group(1150*(1-g), 0):
                for x, k, c in ((285, 1, "3FC8A0"), (795, 2, "44C8A6")):
                    with d.group(x, 900, 0, .95):
                        chai(d, .8, c)
                    rrect(d, "04141E", x-240, 1160, 480, 440, 34, a=.65)
                    phim_(d, x-216, 1570, 432, 390, lambda t: pho(t, k)*ease(u, dat+.5+t*.4, dat+1.1+t*.4), n=105)
                e = ease(u, lo+.2, lo+.7)
                for x in (285, 795):
                    for t in (.40, .62):
                        ring(d, "FFFFFF", 9, x-216+432*t, 1570-390*pho(t, 1)-6, 44+4*sin(u*6), 62, a=e)
