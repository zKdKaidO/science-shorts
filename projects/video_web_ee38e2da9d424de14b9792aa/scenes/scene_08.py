from ..chung import *


def khung8(img, add, u, D):
    chang, nhung, minh, quang, chinh, cham = at(8, "vẫn còn một"), at(8, "Nhưng câu"), at(8, "Mình có thể"), at(8, "Trong quãng"), at(8, "chính hạt"), at(8, "chạm vào vị")
    g = ease(u, nhung-.3, nhung+.4)
    with vector_layer(img) as d:
        vuon(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                hoa(d, 190, 1480, .52, u)
                hoa(d, 850, 1420, .62, u+2, phan=False)
                f = ease(u, .3, nhung)
                P = smooth([(250, 1300), (380, 1010), (620, 960), (800, 1180)], 12)
                dashp(d, "FFFFFF", 9, P, .9)
                x, y = on(P, f*.9)
                buom(d, x, y, .58, sin(u*15))
                hat(d, x-30, y+34, 16)
                e = ease(u, chang, chang+.4)
                d.line("4AA060", 24, (850, 1620), (850, 1385), a=e)
                d.oval("B8F0A0", 850, 1376, 42, 24, a=e)
                ring(d, "FFFFFF", 10, 850, 1376, 74+5*sin(u*5), 54, a=e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                z = mix(1, 1.24, ease(u, quang-.3, chinh))
                with d.group(500, 1230+80*(z-1)/.24, 0, z, anchor=(500, 1230)):
                    f = ease(u, chinh-.1, cham+.3)
                    hoa(d, HX, HY, 1, 0, bo=1)
                    glow(d, "FFFFFF", 500, 1245, 250, .6)
                    buom(d, BX, BY+8*ease(u, minh, D), 1.12, .75+.05*sin(u*2))
                    y0, y1 = HY+14, 1092
                    x = mix(HX-9, 508, f)
                    y = mix(y0, y1, f)
                    for i in range(6):
                        t = f*i/6
                        d.oval(PHAN, mix(HX-9, 508, t), mix(y0, y1, t), 5, a=.7*(f > .02))
                    hat(d, x, y, 18, 1, u*.6)
                    e = ease(u, cham+.1, cham+.4)
                    if e > 0:
                        glow(d, PHAN, 508, y1, 130, .8*e)
                        ring(d, "FFFFFF", 8, 508, y1, 40+22*ease(u, cham+.1, cham+.9), a=1-.5*ease(u, cham+.1, cham+.9))
