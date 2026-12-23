from ..chung import *


def khung3(img, add, u, D):
    nang, tu, tang, ca_, tau, nho = at(3, "Nắng còn"), at(3, "Từ khoảng"), at(3, "thường được"), at(3, "Ở đó có"), at(3, "Nhưng nếu"), at(3, "một phần nhỏ")
    g = ease(u, tau-.3, tau+1.0)
    # sâu: 0 m ở y0, 1000 m ở y0+L
    cam = mix(0, 1, ease(u, tu-.5, ca_))
    y0 = mix(mix(860, 330, cam), 690, g)
    L = mix(mix(4200, 1330, cam), 1130, g)
    with vector_layer(img) as d:
        d.rect("0A2E3C", 0, 0, 1080, 1920)
        ys = (0, .1, .2, .45, 1, 1.4)
        cs = ("6FD8D0", "3AA8AE", "1E7078", "0F4452", "071E2C", "040F18")
        for i in range(5):
            a_, b_ = y0+L*ys[i], y0+L*ys[i+1]
            d.rect(cs[i]+"/"+cs[i+1], 0, a_, 1080, b_-a_+1)
        d.rect("040F18", 0, y0+L*1.4, 1080, max(0, 1920-y0-L*1.4))
        if y0 > 0:
            d.rect("1A5060/4A9AA0", 0, 0, 1080, y0)
            P = [(54*i, y0+7*sin(i*.8+u*2)) for i in range(21)]
            d.line("FFFFFF", 10, *P, a=.9)
        for i in range(5):
            x = 100+230*i
            d.shape("D8FFF4", (x, y0), (x+80, y0), (x+80+L*.10, y0+L*.22), (x-40+L*.05, y0+L*.22), a=.13*(1-.5*g))
        n = 90
        for i in range(n):
            dep = .22+.72*rnd(i, 1)
            x = (1200*rnd(i)-u*26*(1+rnd(i, 3))) % 1200-60
            y = y0+L*dep
            a = ease(u, ca_-.6, ca_+.3)
            if 600 < y < 1900 or g > 0:
                ca(d, x, y, mix(.85, .36, g)*(.7+.5*rnd(i, 2)), u, ("BFE8E0", "8FC8D0", "E8F0D0")[i % 3], a*(.5+.5*rnd(i, 4)))
        f = ease(u, .2, tang)
        hs = mix(mix(.72, .50, cam), .16, g)
        hx, hy = mix(760, 420, ease(u, 0, tang))+60*sin(u*.6), y0+L*mix(.03, .42, f)
        if g < 1:
            hai_cau(d, hx, max(hy, 740), hs, -.45*(1-ease(u, tang, ca_)), .4, u, 1, 1-g)
        e = ease(u, tu-.2, tu+.5)
        for dep in (.2, 1.):
            dash(d, "FFFFFF", 6, (40, y0+L*dep), (1040, y0+L*dep), a=.75*e)
        if g > 0:
            x = 560-46*(u-tau)
            with d.group(x, y0-12, 0, .55*g):
                d.shape("2E2A28", (-130, -44), (130, -44), (96, 16), (-104, 16))
                d.shape("E8583A", (-120, -36), (120, -36), (90, 10), (-98, 10))
                rrect(d, "FFF4E0", -30, -100, 84, 64, 8)
            nx, ny = x+190, y0+L*.36
            d.line("FFF4E0", 5, (x+50, y0), (nx-34, ny), a=.9*g)
            P = [(nx-36, ny-26), (nx+36, ny), (nx-36, ny+26)]
            d.shape(MO, *P, a=.75*g)
            d.line("FFF4E0", 5, *P, P[0], a=g)
            e = ease(u, nho-.2, nho+.3)
            ring(d, "FFFFFF", 9, nx, ny, 84+6*sin(u*5), a=e)
    if g < 1 or True:
        e = ease(u, tu-.1, tu+.4)
        lab(img, "200 m", 150, y0+L*.2-38, 48, "FFFFFF", e, black=True)
        lab(img, "1.000 m", 170, y0+L-38, 48, "FFFFFF", e, black=True)
