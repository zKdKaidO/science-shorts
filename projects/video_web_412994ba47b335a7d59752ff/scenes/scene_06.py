from ..chung import *


def khung6(img, add, u, D):
    vao, moi, tieu, so_, them, sau_ = at(6, "mang năng"), at(6, "Mỗi cú"), at(6, "đều tiêu"), at(6, "So khối"), at(6, "ta có thêm"), at(6, "sau khi trang")
    g = ease(u, so_-.3, so_+.5)
    with vector_layer(img) as d:
        if g < 1:
            sau(d, u, .8)
            b = mix(.05, .75, ease(u, vao, so_))
            X, Y = 560, 1150
            for i in range(3):
                x = 130-60*((u*.7+i/3) % 1)*0
                t = (u*.45+i/3) % 1
                ca(d, mix(-80, 205, t), Y-20+60*sin(i*2)*(1-t), 1.1*(1-.6*ease(t, .8, 1)), u, "E8F0D0", 1-ease(t, .9, 1), False)
            hai_cau(d, X, Y, 1.22, .02*sin(u*2.5), b, u, 1, 1, mo=ease(u, vao-.2, vao+.5), ha=.4+.4*sin(u*8))
            e = ease(u, vao-.1, vao+.4)
            for i in range(7):
                t = (u*.5+i/7) % 1
                glow(d, MO, mix(190, 560, t), Y-30+20*sin(i*2+u), 46, .9*e*sin(pi*t))
                d.oval("FFE0B0", mix(190, 560, t), Y-30+20*sin(i*2+u), 13, a=e*sin(pi*t))
            e = ease(u, moi-.1, tieu)
            for i in range(9):
                t = (u*.55+i/9) % 1
                q = -2.6+i*.34
                x, y = X+80+(170+230*t)*cos(q)*1.35, Y+(150+230*t)*sin(q)*.9
                d.oval("FFC890", x, y, 14*(1-t)+3, a=e*(1-t))
        else:
            bai(d, u)
        if 0 < g < 1:
            d.rect("F6C9A0", 0, 0, 1080, 1920, a=g)
        if g >= 1:
            k1, k2 = 1, 1
            e = ease(u, so_+.5, so_+1.2)
            f = ease(u, at(6, "lúc trở về")-.3, at(6, "lúc trở về")+.6)
            for i, (y, b, v, kk) in enumerate(((1100, .02, .34, e), (1560, .85, .66, f))):
                can(d, 540, y, u, v*kk, 640, 1)
                if kk > 0:
                    hai_cau(d, 540, y-92-26*b+(-240*(1-kk)), .76, 0, b, u, .1, min(1, 2*kk), mo=ease(u, them, them+.6) if i else 0)
                    arr(d, "FFFFFF", 17, ((230, y+90) if i == 0 else (60, y+90)), ((70, y+90) if i == 0 else (220, y+90)), a=kk, head=44)
