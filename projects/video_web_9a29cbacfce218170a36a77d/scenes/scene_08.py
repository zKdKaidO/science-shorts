from ..chung import *


def khung8(img, add, u, D):
    hon, chi_, hiem, muon, con, ke, la = at(8, "hơn một trăm"), at(8, "Chi tiết"), at(8, "hiếm hơn"), at(8, "Muốn biết"), at(8, "Còn trong"), at(8, "có một kẻ"), at(8, "Là mình")
    g = ease(u, con-.4, con+.3)
    with vector_layer(img) as d:
        b = ease(u, la-.05, la+.15)
        bien(d, u, .12+.24*b)
        if g < 1:
            a = 1-g
            n = 0
            mo = ease(u, chi_, hiem+.3)
            for j in range(11):
                for i in range(14):
                    if n >= 152:
                        break
                    n += 1
                    x, y = 70+72.5*i, 760+84*j
                    t0 = .2+(hon+1.0)*n/152
                    k = ease(u, t0, t0+.25)
                    if k <= 0:
                        continue
                    chon = (i, j) == (8, 5)
                    c = "FFC0A8"
                    aa = a*k*(1 if chon else mix(.85, .20, mo))
                    with d.group(x, y+3*sin(u*1.5+n), -.15, 1.25+(.0 if not chon else .9*mo)):
                        d.shape(c, (-4, -5), (8, -14), (17, -15), (17, 15), (8, 14), (-4, 5), a=.75*aa)
                        d.oval("FF6A4A", -5, 0, 7, 4, a=aa)
                        d.shape(c, (-8, -3), (-22, -11), (-22, 11), (-8, 3), a=.75*aa)
                    if chon and mo > 0:
                        sang(d, x-62, y+16, 13*mo, a*mo)
                        ring(d, XANH, 7, x-10, y, 100, a=a*mo)
            e = win(u, muon, con, .4)
            hoi(d, 900, 1660, 1.1*pop(u, muon+.8)*(1-g), 1, "FFE6A0")
        if g > 0:
            m = np.interp(u, [con, ke, la-.1, la+.2, D], [1.3, .95, .55, 1.0, 1.05])
            r = np.interp(u, [con, ke, la-.1], [18, 30, 66])
            sen(d, 800, 965, -.5, .62, u, .8, b*g, uon=.7, thieu=4)
            if b > 0:
                ngon(d, 540-90, 1180+30, -.32, 2.6, b, 0)
            sang(d, 540, 1180, mix(r, 34, b)*(1+.06*sin(u*4)), g)
            ham_ca(d, m, u, g)
