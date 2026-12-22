from ..chung import *


def khung7(img, add, u, D):
    yeu, sau_, dua, kc, nong = at(7, "yếu đi"), at(7, "Nếu nước"), at(7, "Đưa chiều"), at(7, "bốn đến"), at(7, "nông chưa")
    M = 680
    # đáy bắt đầu rất sâu, rồi nâng lên tới chỗ còn cảm được sóng
    Y = np.interp(u, [0, sau_-.4, sau_+1.2, dua-.6, dua+.8, D], [1990, 1990, 1720, 1720, 1330, 1330])
    with vector_layer(img) as d:
        troi(d, u, 720)
        nuoc(d, u, M, 1930, bien=12, mau="8FD3CC/2F707A/0D2C38")
        for j in range(8):
            y = M+88+j*118
            r = 62*exp(-j*.46)
            a = ease(u, .2+.22*j, .7+.22*j)
            if y > Y-40:
                continue
            for i in range(5):
                x = 330+i*170
                q = u*3.4-i*.9
                ring(d, "DFFBF4", 4, x, y, max(2, r), a=.4*a)
                d.oval("FFFFFF", x+r*cos(q), y+r*sin(q), max(4, 10*exp(-j*.18)), a=.95*a)
                d.line("FFFFFF", 5, *[(x+r*cos(q-k*.16), y+r*sin(q-k*.16)) for k in range(6)], a=.5*a)
        e = ease(u, yeu, yeu+1)
        arr(d, CAM, 16, (236, M+70), (236, min(Y-60, M+760)), f=e, a=e*(1-ease(u, dua-.3, dua+.3)))
        gon_ = ease(u, dua, dua+1.6)
        day_cat(d, Y, 150, mix(3, 50, gon_), pha=0)
        k = ease(u, dua+.7, dua+1.3)
        n = ease(u, nong-.5, nong+.3)
        if k > 0:
            yb = Y+70
            for x in (450, 600):
                d.line("FFFFFF", 6, (x, yb-22), (x, yb+22), a=ease(u, kc-.3, kc+.2))
            d.line("FFFFFF", 6, (450, yb), (600, yb), a=ease(u, kc-.3, kc+.2))
            d.line("FFFFFF", 6, (795, Y-2), (850, Y-2), a=k)
            d.line("FFFFFF", 6, (750, Y-50), (850, Y-50), a=k)
            d.line("FFFFFF", 6, (832, Y-2), (832, Y-50), a=k)
        if n > 0:
            yb = mix(M, Y-6, n)
            d.line(NUOC, 12, (150, M), (150, yb))
            d.line(NUOC, 12, (112, M), (188, M))
            d.line(NUOC, 12, (112, yb), (188, yb))
    lab(img, "6 mm", 930, Y-28, 46, a=k if u > dua else 0, black=True)
    lab(img, "4–5 cm", 525, Y+130, 46, a=ease(u, kc-.1, kc+.3), black=True)
    lab(img, "< 2 m", 290, 1010, 66, NUOC, ease(u, nong, nong+.4), black=True)
