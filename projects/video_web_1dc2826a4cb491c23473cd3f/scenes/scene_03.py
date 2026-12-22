from ..chung import *


def khung3(img, add, u, D):
    neu, ba, hai, con, trai = at(3, "Nếu chụp"), at(3, "ba nhóm"), at(3, "hơn hai trăm"), at(3, "còn đi cả"), at(3, "Mình sẽ trải")
    m = ease(u, hai-.3, hai+1.3)
    r = ease(u, trai-.1, trai+1.3)
    with vector_layer(img) as d:
        bg(d, "050E28/0C2C54/1C6A8C")
        for i in range(40):
            d.oval("FFFFFF", 1080*rnd(i), 620+500*rnd(i, 1), 2+3*rnd(i, 2), a=.7*(.5+.5*sin(u*2+i)))
        g = ease(u, neu-.3, neu+.6)
        if g < 1:
            song_bien(d, u, 1560+500*g)
        with d.group(mix(500, 540, g), mix(1060, 830, g)+10*sin(u*1.2), -.05, mix(1.5, .74, g)):
            vt(d)
        rrect(d, "04101E", 60, 1090, 960, 520, 40, a=.7*g)
        e = win(u, neu+.2, ba-.1, .3)
        if e > 0:
            with d.group(540, 1360, 0, 1.15):
                rrect(d, "E8F0F4", -170, -90, 340, 210, 28, a=e)
                rrect(d, "E8F0F4", -70, -130, 140, 60, 14, a=e)
                d.oval("0C2C54", 0, 14, 82, a=e)
                d.oval("8CE8FF", 0, 14, 54, a=e)
                d.oval("FFFFFF", -18, -6, 14, a=e)
                d.oval(CAM, 128, -54, 15, a=e)
        for i, (c, t0) in ((2, ("FF5A5A", ba)), (1, ("5AE07A", at(3, "lục"))), (0, ("5A8AFF", at(3, "và lam")))):
            k = pop(u, t0-.1)*(1-m)
            if k > 0:
                with d.group(260+280*i, 1350, 0, k):
                    rrect(d, "04101E", -112, -150, 224, 300, 34)
                    rrect(d, c, -100, -138, 200, 276, 26)
        if m > 0:
            F = lambda t: .62+.10*sin(t*38-u*3.2)+.18*r*sin(t*11+u*1.4)
            phim_(d, 90, 1570, 900, 440, F, a=1, mo_=mix(.12, .72 if u < con else 1., m) if u < con else mix(.72, 1., ease(u, con, con+1.)))
            e = win(u, con+.3, trai+.4, .4)
            for x0, x1 in ((90, 180), (828, 990)):
                d.line("FFFFFF", 9, (x0+4, 1130), (x0+4, 1108), (x1-4, 1108), (x1-4, 1130), a=e)
            for x in (135, 909):
                # mắt nhắm: vùng mắt không thấy
                d.line("FFFFFF", 9, *arc(x, 1036, 42, .25, pi-.25, 26), a=e)
                for q in (-.55, 0, .55):
                    b = pi/2+q
                    d.line("FFFFFF", 7, (x+42*cos(b), 1036+26*sin(b)), (x+58*cos(b), 1036+44*sin(b)), a=e)
