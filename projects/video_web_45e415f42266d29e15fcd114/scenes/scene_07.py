from ..chung import *


def khung7(img, add, u, D):
    ep, tot, khoa, chiu, td, can_, va, gio_ = at(7, "và ép"), at(7, "Mẫu tốt"), at(7, "có phần khóa"), at(7, "chịu được áp"), at(7, "tương đương"), at(7, "Bạn vẫn"), at(7, "cú va"), at(7, "gió lớn")
    g = ease(u, can_-.2, can_+.6)
    with vector_layer(img) as d:
        san(d, u, 1450)
        if g < 1:
            with d.group(-1150*g, 0):
                f = ease(u, ep-.5, ep+.1)
                k2 = ease(u, chiu-.3, chiu+.4)
                for x, bt in ((mix(540, 290, k2), 0), (mix(1300, 790, k2), 1)):
                    w = 205
                    y0 = 1450
                    for q in (-w, w-24):
                        d.rect("22262C", x+q-3, 790, 30, y0-790)
                        d.rect("7A8590", x+q, 790, 24, y0-790)
                    rrect(d, "22262C", x-w-20, 740, 2*w+40, 74, 12)
                    rrect(d, "95A0AC/6A7480", x-w-14, 746, 2*w+28, 62, 10)
                    top = 1200
                    yy = mix(940, top-56, f)+4*sin(u*30)*win(u, ep, ep+.5, .1)
                    d.rect("5A646E", x-30, 808, 60, yy-808)
                    rrect(d, "22262C", x-176, yy, 352, 44, 8)
                    rrect(d, "B4BEC8", x-170, yy+4, 340, 34, 6)
                    if bt:
                        d.rect("3A3A3E", x-140, 1192, 280, y0-1192)
                        d.rect("A8A8A4/7E7E7A", x-133, 1199, 266, y0-1206)
                        for i in range(26):
                            d.oval("5E5E5A", x-120+240*rnd(i), 1212+218*rnd(i, 1), 5+7*rnd(i, 2), a=.6)
                    else:
                        m = ease(u, khoa-.3, khoa+.6)
                        gach(d, x, y0-34, 0, 76, 158, KINH, 1, 9, chot=False)
                        dy = 170*(1-m)*(1 if u > tot-.3 else 0)
                        if u < tot-.3:
                            gach(d, x, y0-34-158, 0, 76, 26, KINH, 1, 2)
                        else:
                            gach(d, x+mix(260, 0, m), y0-34-158, 0, 76, 26, CAM, min(1, 2*m+.001), 2, sang=win(u, khoa, chiu, .3))
                    e = f*(.7+.3*sin(u*4))
                    for i in range(3):
                        arr(d, "FFE6B8", 15, (x-90+90*i, yy-112), (x-90+90*i, yy-10), a=e)
                # hai cột mức nén
                h = ease(u, td-.4, td+.4)
                if h > 0:
                    y = 1640
                    for x, c in ((290, CAM), (790, "C8C8C4")):
                        rrect(d, "2A1A14", x-160, y-26, 320, 52, 26, a=.7*h)
                        rrect(d, c, x-152, y-18, 304*h, 36, 18, a=h)
                    d.line("FFFFFF", 14, (500, y-14), (580, y-14), a=h)
                    d.line("FFFFFF", 14, (500, y+14), (580, y+14), a=h)
        if g > 0:
            with d.group(1150*(1-g), 0):
                s, h = 58, 50
                lac_ = 6*sin(u*18)*win(u, va+.1, va+.8, .15)
                for j in range(9):
                    for i in range(4):
                        gach(d, 190+i*4*s+(2*s if j % 2 else 0)+lac_*j/8, 1540-j*h, 0, s, h, CAM if (i, j) == (2, 8) else KINH, 1, 4)
                f = ease(u, va-.2, va+.3)
                arr(d, "FF7A5A", 34, (-60, 1330), (mix(-40, 120, f), 1330), a=f)
                w = ease(u, gio_-.2, gio_+.4)
                for i in range(5):
                    t = ((u-gio_)*.9+i*.2) % 1
                    P = [(1080-900*t+22*j, 1080+88*i+12*sin(j*.6+i+u*5)) for j in range(9)]
                    d.line("FFFFFF", 9, *P, a=.65*w*sin(pi*t))
                k = pop(u, at(7, "đến đâu")-.1)
                if k > 0:
                    with d.group(540, 1660, 0, 1.2*k):
                        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
                        d.line("2A1A14", 28, *P, a=.6)
                        d.line("FFFFFF", 17, *P)
                        d.oval("FFFFFF", 0, 56, 12)
