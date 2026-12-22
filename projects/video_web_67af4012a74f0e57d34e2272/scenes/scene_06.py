from ..chung import *


def khung6(img, add, u, D):
    ho, gio, xanh, tren, xung, toc, sau_ = at(6, "Họ đặt"), at(6, "Giờ mình"), at(6, "một người giữ nhịp cho khớp xanh"), at(6, "Trên con"), at(6, "gửi những"), at(6, "nhờ vậy"), at(6, "trong khi")
    g = ease(u, gio-.3, gio+.5)
    p = u*.33
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(0, 1200*g):
                n = 1+int(53*ease(u, ho-.1, ho+1.7))
                z = ease(u, ho-.4, ho+.6)
                for i in range(n):
                    r, c = i//18, i % 18
                    x, y = 64+56*c, 1030+240*r
                    s = .40
                    if i == 0:
                        x, y, s = mix(520, x, z), mix(1500, y, z), mix(1.4, s, z)
                    a, b = gap(u*.9-c*.06)
                    cheo(d, x, y, s, a, b, 1)
        if g > 0:
            with d.group(0, -1300*(1-g)):
                for x, c, t0, ph in ((230, VANG, gio, 0), (850, XANH, xanh, -.25)):
                    k = pop(u, t0-.1)
                    if k <= 0:
                        continue
                    with d.group(x, 900, 0, k):
                        rrect(d, "0C0A20", -160, -120, 320, 240, 34)
                        rrect(d, "4A4690", -148, -108, 296, 216, 26)
                        for i in range(4):
                            for sg in (-1, 1):
                                rrect(d, "D8DCF4", sg*160-16, -88+48*i, 32, 26, 6)
                        w = max(0, cos(tau*(p+ph)))**6
                        glow(d, c, 0, 0, 190, .8*w)
                        d.oval("0C0A20", 0, 0, 66)
                        d.oval(blend(tone(c, -.45), c, .35+.65*w), 0, 0, 56)
                e = ease(u, tren, tren+.4)
                for sg, c, yy in ((1, VANG, 870), (-1, XANH, 930)):
                    d.line(c, 11, (406, yy), (674, yy), a=.45*e)
                    if u > xung-.2:
                        for i in range(2):
                            t = (u*.9+i/2) % 1
                            x = mix(412, 668, t if sg > 0 else 1-t)
                            rrect(d, c, x-18, yy-17, 36, 34, 8, a=ease(u, xung-.2, xung+.2))
                vong_nhip(d, 540, 1360, 236, p, ease(u, toc-.3, toc+.4), ease(u, sau_-.1, sau_+.5))
    lab(img, "54", 540, 1690, 110, CHAM, ease(u, ho+1.4, ho+1.8)*(1-g), black=True)
