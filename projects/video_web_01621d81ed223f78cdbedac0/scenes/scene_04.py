from ..chung import *


def khung4(img, add, u, D):
    mo, do, van = at(4, "đặc biệt"), at(4, "đè vào"), at(4, "vặn cành")
    o = ease(u, mo-.5, mo+.7)
    B = (540, 820)
    with vector_layer(img) as d:
        d.rect("22333A/14242C/070D12", 0, 0, 1080, 1920)
        glow(d, "FFC56B", 540, 700, 720, .22)
        for i in range(12):
            d.line("6FA8A8", 2, (0, 1240+i*i*7), (1080, 1240+i*i*7), a=.10)
        # giá đo
        k = ease(u, mo-.7, mo+.5)
        yy = mix(1100, 0, k)
        with d.group(0, yy):
            shade(d, 540, 1176, 330, 34, .7)
            rrect(d, "8FA6AC/4C626A/26363D", 505, 870, 70, 270, 10)
            rrect(d, "A9BDC2/5C727A/2B3B42", 330, 1126, 420, 44, 14)
            for i in range(4):
                d.oval("1A262C", 372+112*i, 1148, 9)
        canh(d, B[0], B[1], 92, 480, -120)
        # ruột cảm biến
        if o > 0:
            d.oval("1B2A31", B[0], B[1], 78*o)
            d.oval("C8D8DC/7F969E/3C5058", B[0], B[1], 70*o)
            for i in range(4):
                q = i*pi/2+pi/4
                on_ = .4+.6*max(win(u, do, do+2.6), win(u, van, D+1))*(.6+.4*sin(u*7+i))
                with d.group(B[0]+48*o*cos(q), B[1]+48*o*sin(q), q):
                    rrect(d, "0F2A2A", -13*o, -19*o, 26*o, 38*o, 5)
                    rrect(d, XOAY, -7*o, -13*o, 14*o, 26*o, 3, a=on_)
            d.oval("26363D", B[0], B[1], 18*o)
        # con sóc đáp lên cành
        s0 = at(4, "Nhóm nghiên")
        g = ease(u, do-1.6, do-.3)
        a = max(1-ease(u, s0-.3, s0+.3), ease(u, do-1.6, do-1.1))
        t = max(g, 1-ease(u, s0-.5, s0+.2))
        q = .62+.30*ease(u, do, D)
        sx, sy = B[0]+185*cos(pi+q-.4)-190*(1-t), B[1]-98+185*sin(pi+q-.4)-110*(1-t)
        soc(d, sx, sy, q, (B[0]-4, B[1]-96), None, .98, duoi=.7, a=a)
        f = ease(u, do, do+.7)
        arr(d, LUC, 22, (B[0]+6, B[1]-70), (B[0]+6+40*f, B[1]+200*f-70), f=f, a=.96)
        w = ease(u, van, van+1.1)
        carr(d, XOAY, 20, B[0], B[1], 150, -.9, 1.2+.15*sin(u*2), f=w)
        carr(d, XOAY, 20, B[0], B[1], 150, pi-.9, pi+1.2+.15*sin(u*2), f=w)
    if u > do:
        lab(img, "lực đè", 335, 1040, 44, LUC, ease(u, do+.3, do+.7))
    if u > van:
        lab(img, "lực vặn", 810, 990, 44, XOAY, ease(u, van+.3, van+.7))
