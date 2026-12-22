from ..chung import *


def khung2(img, add, u, D):
    muc, dat, den_, dau, voi = at(2, "Bạn dùng"), at(2, "đặt lên"), at(2, "Đến đây"), at(2, "Đầu bút"), at(2, "cái vòi")
    g = ease(u, den_+.2, dau-.1)
    with vector_layer(img) as d:
        ban_ve(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                w = mix(40, 16, ease(u, .2, dat-.4))
                ke(d)
                j = 5*sin(u*24)*exp(-max(0, u-dat-.6)*3)*(u > dat+.5)
                with d.group(0, j):
                    cau(d, w)
                tai(d, u, dat-.1, j, y=976)
        if g > 0:
            m = ease(u, voi-.4, voi+.4)
            x = mix(1500, 640, g)
            y = 1500
            L = np.interp(u, [dau, D], [0, 520])
            c = blend("FFFFFF", VUA, m)
            P = [(-40, y+46), (x-20, y+46)]
            h = mix(34, 74, m)
            rrect(d, tone(c, -.55), -80, y+6, x+80+20, h+14, 30)
            rrect(d, c, -80, y+12, x+80+12, h, 26)
            if m > 0:
                for i in range(40):
                    d.oval("9A9082", (x-20)*rnd(i), y+20+(h-16)*rnd(i, 1), 5, a=.8*m)
                d.rect(VUA, x-19*1.35, y-20, 38*1.35, 44, a=m)
            but(d, x+10*sin(u*3)*(1-m), y+4, mix(.30, 0, m), 1.35, m, nho=1.15)
