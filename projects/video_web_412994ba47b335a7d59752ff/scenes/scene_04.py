from ..chung import *


def lan_duong(u, x):
    """Độ sâu của đường lặn theo hoành độ thế giới."""
    t = (x/420.) % 1
    return ease(t, .04, .40)-ease(t, .62, .97)


def khung4(img, add, u, D):
    an, chuyen, so, chu = at(4, "Chúng cần"), at(4, "Trong một"), at(4, "bảy mươi lăm"), at(4, "Bạn để ý")
    g = ease(u, chu-.3, chu+.4)
    h = ease(u, chuyen-.4, chuyen+.3)
    with vector_layer(img) as d:
        sau(d, u, .7)
        if g < 1:
            a = 1-g
            y0, L = 730, mix(640, 420, h)
            d.line("BFF0E8", 7, (0, y0), (1080, y0), a=.8*a)
            v = 170+120*h
            X = u*v
            P = [(x, y0+L*lan_duong(u, X+x-540)) for x in range(-10, 541, 10)]
            d.line(MO, 11, *P, a=.9*a)
            for k in range(-4, 1):
                # mỗi đáy lặn có mồi
                xb = (floor((X)/420)+k)*420+210-X+540
                if xb < 1100:
                    for j in range(3):
                        ca(d, xb-40+40*j, y0+L+56+16*(j % 2), .55, u, "E8F0D0", a)
            for k in (1, 2):
                xb = (floor(X/420)+k)*420+210-X+540
                for j in range(3):
                    ca(d, xb-40+40*j, y0+L+56+16*(j % 2), .55, u, "E8F0D0", a)
            y = y0+L*lan_duong(u, X)
            dy = L*(lan_duong(u, X+12)-lan_duong(u, X-12))/24
            day = ease(lan_duong(u, X), .92, 1)
            hai_cau(d, 540, y, .46, atan2(dy, 1)*.55, .35, u, 1, a, trai=False, ha=day*(.5+.5*sin(u*14)))
        if h > 0 and g < 1:
            a = h*(1-g)
            f = ease(u, chuyen, so+.9)
            for i in range(7):
                k = ease(f*7, i, i+1)
                x = 120+120*i
                rrect(d, "061A26", x-4, 1286, 108, 100, 18, a=a)
                rrect(d, "1E5A66", x+2, 1292, 96, 88, 14, a=a)
                if k > 0:
                    rrect(d, MO, x+2, 1292, 96*k, 88, 14, a=a)
        if g > 0:
            f = ease(u, chu+.3, chu+1.0)
            hai_cau(d, 690-70*f, 1150, 1.15, .02*sin(u*3), .4, u, .6, g, ha=1-ease(u, chu+.8, chu+1.1))
            ca(d, mix(236, -160, ease(u, chu+.6, chu+1.7)), 1140-130*ease(u, chu+.6, chu+1.7), 1.7, u*1.8, "E8F0D0", g)
    if 0 < h and g < 1:
        n = int(75000*ease(u, so-.2, so+1.6))
        lab(img, "7 tháng", 540, 1450, 58, "FFFFFF", h*(1-g), black=True)
        lab(img, (f"{n:,}".replace(",", ".") if n else ""), 540, 1580, 118, MO, h*(1-g), black=True)
        lab(img, "lần cố bắt mồi", 540, 1690, 56, "FFFFFF", ease(u, so+.4, so+.9)*(1-g), black=True)
