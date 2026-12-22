from ..chung import *


def khung3(img, add, u, D):
    dat, xa, kho, tung, mep, hut, neu = at(3, "Mình đặt"), at(3, "Ở rất xa"), at(3, "Không chỉ"), at(3, "từng chỗ thân"), at(3, "từng mép"), at(3, "cửa hút"), at(3, "Nếu có cách")
    hai = at(3, "quanh thân máy bay")
    if u > neu-.1:
        if u < hai:
            anh(img, "s1.jpg", u, neu-.4, hai+1, "Ảnh: NASA/JT Heineck", focus=(.42, .42), zoom=(1.0, 1.12))
        else:
            anh(img, "s2.jpg", u, hai-1, D+1, "Ảnh: NASA/JT Heineck", focus=(.5, .5), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 700, .72, "101418")
        return
    z = ease(u, kho-.7, kho+.3)
    with vector_layer(img) as d:
        troi(d, u)
        with d.group(0, 900*z):
            if z < 1:
                troi(d, u, 1620)
            with d.group(330, 1700, 0, 1.):
                nguoi(d)
            k = pop(u, dat+.5)
            may_do(d, 700, 1450, k, .06*sin(u*5))
            tai_cho(d, 370, 1442, u, 1-z)
        x, y, s = mix(760, 540, z), mix(820, 1120, z), mix(.34, 1.42, z)
        # không khí bị rẽ
        for i in range(9):
            y0 = (i-4)*44
            P = []
            for j in range(25):
                xx = -620+j*50
                b = 95*exp(-((xx+20)/280)**2)
                P.append((x+s*xx, y+s*(y0+(b if y0 >= 0 else -b)*(1-abs(y0)/330))))
            dashp(d, "CFE6F6", 5, P[int((u*8) % 2):], a=.5*ease(u, xa, xa+.6), on=1, off=1)
        with d.group(x, y, 0, s):
            cu(d)
            for t0, X, Y in ((kho+.1, -330, 0), (tung, -120, -88), (mep, 40, 20), (hut, -70, 70)):
                e = ease(u, t0, t0+.3)
                if e > 0:
                    glow(d, DO, X, Y, 70, .5*e)
                    r = 24+10*sin(u*6+X)
                    ring(d, DO, 8, X, Y, r, a=e)
                    for sg in (-1, 1):
                        d.line(DO, 6, (X, Y+sg*20), (X+150*e, Y+sg*(20+130*e)), a=.7*e)
