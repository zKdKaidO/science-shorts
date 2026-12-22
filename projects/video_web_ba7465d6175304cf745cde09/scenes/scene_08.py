from ..chung import *


def khung8(img, add, u, D):
    dat, thup, kia, nhin, mat = at(8, "Trở lại"), at(8, "tiếng thụp"), at(8, "Còn trên kia"), at(8, "Nhìn về"), at(8, "mắt của")
    truoc = at(8, "ngay trước mắt")
    if kia-.1 <= u < truoc-.1:
        anh(img, "b2.jpg", u, kia-1.1, truoc+1, "Ảnh: NASA/Jim Ross", focus=(.5, .5), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 700, .6, "101A2C")
        return
    with vector_layer(img) as d:
        if u < kia:
            troi(d, u, 1620)
            x = mix(1400, 260, ease(u, 0, kia+.5))
            f = ease(u, thup-1.2, thup+.2)
            X0 = [x+.8*q for q in (-440, -310, -180, -50, 90, 230, 380)]
            song_xien(d, X0, 850, 1620, [q+300 for q in X0], u, .7*f, "FFFFFF", 7, xong=f)
            with d.group(x, 835, 0, .8):
                x59(d)
            with d.group(300, 1720):
                nguoi(d)
            v = .22*sin((u-thup)*9)*exp(-max(0, u-thup)*.8) if u > thup else .02*sin(u*4)
            may_do(d, 700, 1440, 1.25, v)
        else:
            q = ease(u, mat-.7, mat+.3)
            with d.group(540, 930+125*q, 0, 1+.25*q, anchor=(540, 930)):
                buong(d, u, 0, 0, 1)
            if q > 0:
                # vòng ống kính ôm quanh màn hình
                R = mix(900, 440, q)
                for r, w, c in ((R+330, 560, "05080E"), (R+46, 26, "3A4A64"), (R+14, 14, "6FC8FF")):
                    for a0 in (-pi/2, pi/2):
                        ring(d, c, w, 540, 1135, r, a=min(1, q*1.6), a0=a0)
                d.line("FFFFFF", 16, *arc(540, 1135, R-40, -2.6, -2.0), a=.6*q)
