from ..chung import *


def khung5(img, add, u, D):
    cat = at(5, "Gió thổi")-.12
    chua, hinh, qua = at(5, "nên chỉ"), at(5, "Hình dạng"), at(5, "đưa qua")
    if u < cat:
        anh(img, "xe.jpg", u, -1, cat+1, XE, focus=(.56, .5), zoom=(1.02, 1.12))
        return
    with vector_layer(img) as d:
        d.rect("5A3022/8A4C30/3A1C14", 0, 0, 1080, 1920)
        glow(d, "FFCE9A", 540, 740, 760, .35)
        g = ease(u, hinh-.3, hinh+.6)
        q = ease(u, chua, chua+.5)*(1-g)
        # dải trên: gió, gợn lệch
        with d.group(0, 0):
            y = 960
            d.rect("D9A16C/E9C79C", 0, 690, 1080, 290, a=1)
            day_cat(d, y, 190, 58, lech=.62, cao=170, pha=-(u-cat)*9)
            gio(d, u, 850, 1-.7*g, 5, "FFFFFF")
            arr(d, "FFFFFF", 14, (90, 740), (330, 740), f=ease(u, cat+.4, cat+1.2), a=1-.6*g)
            for i in range(20):
                f = (u*.8+rnd(i)) % 1
                d.oval("FFE2B8", -50+1200*f, y-60-46*abs(sin(f*18+i)), 4, a=.8*(1-g))
        d.rect("3A1C14", 0, 680, 1080, 460, a=.5*g)
        if q > 0:
            for i in range(5):
                x = 190*i+120
                d.line("FFFFFF", 6, (x, 1010), (x+120, 1010), a=.6*q)
        # dải dưới: sóng, gợn đối xứng
        if g > 0:
            y = 1560+260*(1-g)
            d.rect("7FC3BE/3C8086", 0, y-330, 1080, 345, a=g)
            P = [(x, y-330+mat_nuoc(u, x, 8)) for x in range(-20, 1120, 14)]
            d.line("F2FFFA", 6, *P, a=g)
            s = cos(u*2.6)
            for i in range(22):
                x = rnd(i)*1080+46*sin(u*2.6)
                d.oval("FFE2B8", x, y-62-26*rnd(i, 1)*abs(s), 5, a=.9*g)
            day_cat(d, y, 190, 62, a=g, cao=500)
            k = ease(u, qua-1, qua)
            dd = 1 if s > 0 else -1
            for x in (250, 540, 830):
                arr(d, "FFFFFF", 13, (x-dd*78*abs(s), y-170), (x+dd*78*abs(s), y-170), f=1, a=mix(.55, 1, k)*g*min(1, abs(s)*1.5))
            for i in range(7):
                glow(d, NUOC, 190*i, y-56, 70, .5*k)
