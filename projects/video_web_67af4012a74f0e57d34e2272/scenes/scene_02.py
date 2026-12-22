from ..chung import *


def khung2(img, add, u, D):
    di, that, cai, ca = at(2, "đã bắt đầu"), at(2, "Thật ra"), at(2, "cái thuyền"), at(2, "Cả hàng")
    g = ease(u, ca-.3, D-.7)
    s = mix(1, .56, g)
    with vector_layer(img) as d:
        nen(d, u, .85)
        with d.group(540, 1300, 0, s, anchor=(540, mix(1300, 1420, g))):
            if g > 0:
                rrect(d, "0C0A20", -330, 700, 1740, 1290, 60, a=g)
                rrect(d, "4A4690/2E2A60", -310, 720, 1700, 1250, 46, a=g)
                for i in range(12):
                    for yy in (726, 1900):
                        rrect(d, VANG, -250+138*i, yy, 70, 60, 8, a=g)
                for i in range(12):
                    d.line("8A86D8", 8, (-215+138*i, 786), (-215+138*i, 850+20*(i % 3)), (-150+130*i, 930), a=.7*g)
                    d.line("8A86D8", 8, (-215+138*i, 1900), (-215+138*i, 1790), (-150+130*i, 1700), a=.7*g)
            else:
                de(d)
            rrect(d, "2A2656", -240, 1552, 1560, 46, 16, a=g)
            hang(d, u, x0=-220 if g > 0 else -20, n=16 if g > 0 else 12, nguoc=True)
            x = troi(u, di-.5, 800, -62)
            cham(d, x, 1210+12*sin(u*tau*.9))
            arr(d, "FFFFFF", 16, (x-80, 1210), (x-190, 1210), a=win(u, di, that+.2, .3))
        e = win(u, that+.2, ca, .25)
        if e > 0:
            q = 1-ease(u, cai+.3, ca-.1)
            P = [(210, 1010), (870, 1010), (760, 1140), (320, 1140), (210, 1010)]
            dashp(d, "FFFFFF", 11, P, e*q)
            dash(d, "FFFFFF", 11, (540, 1010), (540, 800), e*q)
