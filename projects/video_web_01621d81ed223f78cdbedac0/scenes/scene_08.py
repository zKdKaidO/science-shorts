from ..chung import *


def khung8(img, add, u, D):
    cat = at(8, "Chỉ trong")-.1
    cham, dat, thang, quay, tay, be = at(8, "chạm vào"), at(8, "đặt xuống"), at(8, "đà lao tới"), at(8, "đà quay"), at(8, "cái tay nắm"), at(8, "nhánh cây")
    if u < cat+.3:
        anh(img, "soc2.jpg", u, -1, cat+.3, ANH2, focus=(.70, .5), zoom=(1.02, 1.22), pan=(-20, -20))
    if u < cat:
        return
    B = (560, 1330)
    hien = ease(u, cat, cat+.3)
    with vector_layer(img) as d:
        rung(d, u, 420)
        z = 1+.22*ease(u, tay, D)
        with d.group(560, 1330, 0, z, anchor=(560, 1330)):
            canh(d, B[0], B[1]+50, 50, 520, -110)
            tt = [(.35, 0.), (.8, .25), (1.2, .5), (1.05, .75), (.35, 1.)]
            f = ease(u, cham-.5, dat+.15)
            def dang(f):
                q = np.interp(f, [0, .3, .55, .8, 1], [.35, .85, 1.12, .75, -.12])
                r = np.interp(f, [0, .3, 1], [225, 165, 150])
                g = np.interp(f, [0, .55, .8, 1], [pi+.05, pi+.85, pi+1.0, pi+1.5])
                return B[0]+r*cos(g), B[1]+r*sin(g), float(q)
            for i in range(3):
                k = i*.3
                if f > k+.08:
                    x, y, q = dang(k)
                    soc(d, x, y, q, (B[0]-4, B[1]), None, .95, duoi=.8, a=.22*(1-.8*ease(u, tay-.3, tay+.4)), toi=.1)
            x, y, q = dang(f)
            h = ease(f, .8, 1)
            hs = (x-250*.95*cos(q)-95*sin(q), y-250*.95*sin(q)+95*cos(q))
            soc(d, x, y, q, (B[0]+20*h, B[1]), mix2(hs, (B[0]-48, B[1]+8), h), .95, duoi=.8*(1-h))
            a = win(u, thang, tay, .3)
            arr(d, LUC, 18, (190, 1130), (420, 1130), f=ease(u, thang, thang+.5), a=a)
            carr(d, XOAY, 18, B[0], B[1]+50, 125, -.6, 1.7, f=ease(u, quay, quay+.6), a=win(u, quay, tay+.4, .3))
            e = ease(u, be-.2, be+.5)
            glow(d, NANG, B[0], B[1]+50, 230, .55*e)
            ring(d, NANG, 9, B[0], B[1]+50, 72, a=e, f=e)
