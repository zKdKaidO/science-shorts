from ..chung import *


def khung7(img, add, u, D):
    ben, bi, rung_, gia, lay, qua = at(7, "Bên trong"), at(7, "Hãy hình"), at(7, "Rung nhẹ"), at(7, "Nhóm nghiên"), at(7, "có thể lay"), at(7, "qua đó")
    hop = win(u, bi-.2, gia, .5)
    X, Y, W, H = 210, 760, 660, 640
    r1 = win(u, rung_, gia-.1, .3)
    r2 = ease(u, lay, lay+.4)
    dx = 13*r1*sin(u*24)+8*r2*sin(u*22)
    with vector_layer(img) as d:
        nen_mua(d, u)
        z = ease(u, 0, ben+.3)
        if z < 1:
            hat(d, 540, 1080, -.2, mix(4.2, 9, z), a=1-ease(u, ben-.4, ben+.3))
        a = ease(u, ben-.4, ben+.3)
        if a > 0:
            with d.group(dx, 4*(r1+r2)*sin(u*31)):
                t = 1-hop
                # vỏ tế bào hoặc hộp, cùng một chỗ
                rrect(d, blend("8A5A2E", "2F6A3A", t), X-22, Y-22, W+44, H+44, mix(24, 120, t), a=a)
                rrect(d, blend("E8B878", "8FD67C", t)+"/"+blend("C98F4E", "4E9A54", t), X-10, Y-10, W+20, H+20, mix(18, 110, t), a=a)
                rrect(d, blend("3A2618", "D9F2C4", t)+"/"+blend("24160E", "8FC98A", t), X+16, Y+16, W-32, H-32, mix(8, 92, t), a=a)
                if t > .3:
                    d.oval("6FA86E", X+W*.34, Y+H*.36, 104, 90, a=.75*a*t)
                    d.oval("A6D89A", X+W*.33, Y+H*.34, 70, 58, a=.8*a*t)
                    d.oval("4E8450", X+W*.36, Y+H*.37, 26, a=.8*a*t)
                    for i in range(3):
                        d.line("6FA86E", 8, (X+W*.58, Y+130+80*i), (X+W*.70, Y+110+80*i, X+W*.78, Y+160+80*i, X+W*.90, Y+130+80*i), a=.5*a*t)
                # bi / hạt nặng nằm ở đáy
                for i in range(8):
                    lac_ = (r1*46+r2*40)*sin(u*(5.2+.9*rnd(i))+i*1.7)
                    x = X+110+(W-220)*i/7+lac_
                    y = Y+H-78-(26 if i % 2 else 0)-abs(lac_)*.20
                    c = ("FF8A6A", "7FC8FF", "FFD36B", "B99CFF")[i % 4]
                    ball(d, blend(c, "FFF0C8", t), x, y, mix(42, 34, t), a)
            # hướng trọng lực
            g = win(u, ben+1.6, bi, .4)
            arr(d, "FFFFFF", 16, (950, 900), (950, 1240), f=ease(u, ben+1.6, ben+2.3), a=g)
        for k in range(4):
            f = (u*.8+k/4) % 1
            d.line(SONG, 10, *arc(-80, 1080, 90+640*f, -.5, .5), a=ease(u, gia+.2, gia+1)*(1-f)*.7)
        q = ease(u, qua, qua+.8)
        if q > 0:
            P = smooth([(700, 1000), (800, 860), (900, 760), (985, 690)], 8)
            dashp(d, MAM, 11, P, a=q, on=2, off=2, f=q)
        hoi(d, 960, 1500, 1.3*max(.001, pop(u, gia+.1)), ease(u, gia+.1, gia+.4), MAM)
