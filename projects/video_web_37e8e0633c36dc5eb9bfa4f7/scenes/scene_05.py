from ..chung import *


def khung5(img, add, u, D):
    lay, noi, vong, mo_, con, thap, luc = at(5, "Mình lấy"), at(5, "nối một"), at(5, "cho ống"), at(5, "Mở ống"), at(5, "nước vẫn có"), at(5, "chừng nào"), at(5, "và lực")
    g = ease(u, lay-.4, lay+.3)
    if g < .5:
        with vector_layer(img) as d:
            troi_(d, u)
            cat_bang(d, u, .15, 1)
            vo_bang(d, u, 1)
            P = duong_nuoc()
            dashp(d, HO, 17, P, 1, f=ease(u, .3, lay-.6))
            hoi(d, 890, 1230, 1.5*pop(u, lay-1.4), 1)
            d.rect("B8D8E8", 0, 0, 1080, 1920, a=2*g)
        return
    muc = 800+34*ease(u, mo_+.6, D)
    with vector_layer(img) as d:
        troi_(d, u)
        d.rect("7A8EA0/4A5E72", 0, 1640, 1080, 280)
        d.rect("D8E8F0", 0, 1640, 1080, 9)
        # giá và bình
        for x in (120, 430):
            d.rect("5A4234", x, 1180, 34, 464)
        rrect(d, "3A2A22", 90, 1150, 404, 44, 8)
        rrect(d, "A87A54", 96, 1154, 392, 32, 6)
        d.shape("3E9AD0", (142, muc), (442, muc), (442, 1138), (142, 1138), a=.95)
        d.shape("8CDCF8", (142, muc), (442, muc), (442, muc+16), (142, muc+16))
        d.line("F4FBFF", 14, (134, 740), (134, 1146), (450, 1146), (450, 740))
        f = ease(u, noi-.2, vong+1.2)
        P = tuple(smooth([(450, 1110), (540, 1120), (610, 1240), (660, 1450), (760, 1540), (860, 1450), (884, 1250), (888, 1060)], 10))
        Q = part(P, max(.01, f)) if f < 1 else P
        if f > 0:
            d.line("14283E", 58, *Q)
            d.line("E8F4F8", 44, *Q)
            w = ease(u, mo_, mo_+.9)
            if w > 0:
                R = part(P, w)
                d.line("2FA8D8", 32, *R)
                for i in range(12):
                    t = (u*.55+i/12) % 1
                    if t < w:
                        d.oval("DFF8FF", *on(P, t), 7)
            k = on(P, .10)
            q = pi/2*ease(u, mo_-.3, mo_)
            with d.group(505, 1108, q):
                rrect(d, "14283E", -14, -62, 28, 90, 12)
                rrect(d, "E8583A", -9, -57, 18, 80, 9)
            e = ease(u, mo_+.8, mo_+1.2)
            if e > 0:
                for i in range(20):
                    t = (u*1.3+i/20) % 1
                    sg = 1 if i % 2 else -1
                    d.oval("5AD0F4", 888+sg*(20+80*rnd(i))*t, 1060-150*t*(.7+.3*rnd(i, 1))*2+430*t*t, 13*(1-.5*t), a=e*(1-t*t))
        e = win(u, con-.1, D+1, .4)
        dash(d, HO, 10, (120, muc), (1000, muc), a=ease(u, thap-.1, thap+.4))
        e = ease(u, thap+.3, thap+.8)
        arr(d, HO, 13, (985, (muc+1060)/2), (985, muc+8), a=e, head=34)
        arr(d, HO, 13, (985, (muc+1060)/2), (985, 1056), a=e, head=34)
        arr(d, "FFFFFF", 22, (292, muc+60), (292, 1090), a=ease(u, luc-.1, luc+.3))
