from ..chung import *


def khung8(img, add, u, D):
    dat, theo, do, coc_, tim, ran, tay_ = at(8, "đặt riêng"), at(8, "theo nó"), at(8, "Mình đổ"), at(8, "lấy cái cốc"), at(8, "Chúng ta"), at(8, "chữ rắn"), at(8, "đoán bàn tay")
    with vector_layer(img) as d:
        nen(d, u)
        thang(d)
        if u > do:
            dong_cat(d, (u-do)*.75, n=330, v=300, keo=4.5, xmax=960)
        T = .85
        t = max(0, u-theo-.1)
        if u < do+1.5:
            if t <= 0:
                x, y = 50, bac(50)
                y -= 260*(1-ease(u, dat-.5, dat+.2))**2
                b = 0
                P = []
            else:
                t = min(t, 6.5*T)
                x, y, b = bong_vi_tri(t, T)
                P = []
                for i in range(22):
                    tt = t-.055*i
                    if tt > 0:
                        P.append(bong_vi_tri(tt, T)[:2])
            for i, (px, py) in enumerate(P[1:]):
                d.oval("FFFFFF", px, py-50, 6, a=.7*(1-i/22))
            if x < 1150:
                d.oval("0A1420", x, y+4, 44, 10, a=.35, k=1)
                with d.group(x, y-50, t*2.4):
                    hat_cat(d, 0, 0, 52, 7, "A8742A")
                    hat_cat(d, 0, 0, 46, 7, CAT)
                    d.shape("FFF0C0", (-22, -24), (8, -34), (2, -8), (-26, -4), a=.8)
        c = win(u, coc_-.3, ran-.4, .5)
        if c > 0:
            x, y = 905, mix(2050, 1400, c)
            f = ease(u, coc_, ran-.6)
            yy = mix(y+270, y+70, f)
            q = lambda Y: 26*(Y-y)/290
            d.shape(CAT, (x-112+q(yy), yy), (x, yy-34*f, x+112-q(yy), yy), (x+112-26, y+286), (x-112+26, y+286), a=.95)
            d.line("FFFFFF", 14, (x-118, y), (x-92, y+290), (x+92, y+290), (x+118, y), a=.9)
        k = ease(u, ran-.5, ran+.3)
        if k > 0:
            o = .5+.5*cos(max(0, u-ran)*3.4)
            o = mix(o, 0, ease(u, tay_+.3, D-.2))
            tay(d, 905, mix(2100, 1560, k), 1.12, o, -.14)
            hoi(d, 640, 1640, 1.2*pop(u, tay_-.2), 1, "FFFFFF")
