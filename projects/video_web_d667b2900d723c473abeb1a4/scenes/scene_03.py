from ..chung import *


def khung3(img, add, u, D):
    chon, gan, tich, du_, ngay, mat, kim = at(3, "bạn đã đoán"), at(3, "Gần mặt đất"), at(3, "tích lũy thêm"), at(3, "một chút thời gian"), at(3, "Nhưng bạn"), at(3, "mắt mình"), at(3, "hai chiếc kim giây")
    g = ease(u, gan-.3, gan+.5)
    q = ease(u, ngay-.2, ngay+.6)
    with vector_layer(img) as d:
        nen(d, ban=False)
        d.rect("5C3A34/2E1C22", 0, 1560, 1080, 400)
        d.line("B4806A", 8, (0, 1560), (1080, 1560))
        # ngày trôi: mặt trời và trăng đi qua sau lưng
        if q > 0:
            for i in range(2):
                r = pi*(1-((u-ngay)*.42+i*.5) % 1)
                k = max(0, sin(r))
                ball(d, ("FFD070", "E8ECFF")[i], 540+680*cos(r), 1360-600*k, 54, a=.9*q)
        yA, yB = mix(1560-14, 1190, g), 1560
        s = mix(1.12, .92, g)
        xA, xB = mix(290, 240, g), mix(790, 240, g)
        xA, xB = mix(xA, 290, q), mix(xB, 790, q)
        yA = mix(yA, 1420, q)
        if g > 0:
            h = 1560-yA
            rrect(d, "1C1630", xA-170, yA, 340, h+4, 10, a=g)
            rrect(d, "7A5448/4A2E30", xA-160, yA, 320, h, 6, a=g)
        else:
            bia(d, 290, 1560)
        t = T0+22+u+(3600*9*ease(u, ngay+.1, mat+.4))
        dong(d, xA, yA, s, t)
        # đồng hồ dưới đứng lệch phải khi ở kệ thấp
        dong(d, 790, yB, s, t)
        e = win(u, .3, gan, .3)
        ring(d, XANH, 14, 290, 1560-14-240*1.12, 262, a=e, f=ease(u, .3, 1.1))
        if chon < u < gan+.3:
            k = pop(u, chon)*(1-ease(u, gan-.2, gan+.2))
            d.line("1C1630", 40, (220, 890), (270, 940), (370, 820), a=1 if k > .3 else 0)
            d.line(XANH, 24, (220, 890), (270, 940), (370, 820), a=1 if k > .3 else 0)
        # vạch thời gian
        e = win(u, gan+.4, ngay+.2, .4)
        if e > 0:
            L = 470*ease(u, gan+.5, tich+.6)
            vach(d, 470, 800, L, 66*ease(u, tich, du_+.3), a=e, sang=win(u, tich, ngay, .4))
            vach(d, 470, 900, L, 0, a=e)
            dash(d, "FFFFFF", 6, (470+L, 770), (470+L, 940), a=e*ease(u, tich, tich+.4))
            dash(d, VANG, 7, (330, 820), (450, 800), a=e)
            dash(d, VANG, 7, (780, 1080), (780, 930), a=e)
        e = ease(u, kim-.1, kim+.4)
        if e > 0:
            for x, y in ((290, 1420), (790, 1560)):
                ring(d, HONG, 12, x, y-240*.92, 190+5*sin(u*6), a=e)
