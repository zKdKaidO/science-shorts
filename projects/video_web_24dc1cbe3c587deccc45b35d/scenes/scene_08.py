from ..chung import *


def khung8(img, add, u, D):
    ghe_, neu, not_, hat, bu, con, tinh, im = at(8, "chiếc ghế"), at(8, "Nếu chỉ"), at(8, "nốt đàn ấy"), at(8, "hát cùng"), at(8, "đúng lúc"), at(8, "Còn khi"), at(8, "có lúc"), at(8, "giúp cả")
    with vector_layer(img) as d:
        phong(d, u)
        yen = ease(u, con+.6, tinh+.6)
        keu = 1 if u > not_-.3 or u < .01 else ease(u, not_-.6, not_-.3)
        nh = (.5+.5*sin(u*9))*keu
        dan(d, 200, 1400, .88, nh)
        song(d, 220, 1290, u, not_-.3, 430, chu=.698, qmo=.72, R=1500, toi=310)
        h = ease(u, hat-.2, hat+.5)
        b = 50*max(h, .35*ease(u, not_, not_+.4))*(1-yen)
        rem(d, u, b, 560, w=46, soi_=True)
        gx, gy = 850, 1430
        ghe(d, gx, gy, 1.0)
        micro(d, mix(1250, gx-10, ease(u, .1, ghe_)), 1230, .82)
        # bên phải: hai sóng bù nhau tại ghế
        g = ease(u, bu, bu+.8)
        a = (1-yen)*ease(u, not_, not_+.5)
        for q in range(4):
            r = ((u*430) % 300)+q*300
            if r < 460:
                d.line(SONG, 11, *arc(430, 1200, 190+r, -.50, .50), a=.7*a*(1-r/480)*(1-.0*g))
                d.line(LUA, 11, *arc(430, 1200, 190+(r+150) % 450, -.50, .50), a=.8*a*h*(1-r/480))
        if g*(1-yen) > 0:
            d.oval("1C302B", gx-10, 1220, 150, 170, a=.92*g*(1-yen))
            ring(d, "FFFFFF", 11, gx-10, 1220, 150, 170, a=g*(1-yen))
            micro(d, gx-10, 1230, .82, g*(1-yen))
        if yen > 0:
            for q in range(3):
                r = ((u*430) % 300)+q*300
                if r < 330:
                    d.line("FFE8C0", 11, *arc(660, 1200, 160+r, pi-.5, pi+.5), a=.8*yen*(1-r/360))
        e = ease(u, im-.2, im+.4)
        if e > 0:
            d.line("FFFFFF", 10, (500, 720), (500, 1590), a=.7*e)
            d.line("FFFFFF", 10, (620, 720), (620, 1590), a=.7*e)
