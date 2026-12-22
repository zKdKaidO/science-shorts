from ..chung import *


def khung5(img, add, u, D):
    ngoi, bt, muon, so, khi, mm, deu = at(5, "Nếu ngồi"), at(5, "vẫn thấy"), at(5, "Muốn phát hiện"), at(5, "so nhịp"), at(5, "Và khi đưa"), at(5, "một milimét"), at(5, "mình cần")
    g = ease(u, khi-.2, khi+.5)
    with vector_layer(img) as d:
        nen(d, ban=False)
        if g < 1:
            with d.group(-1150*g, 0):
                nui(d, 1)
                d.shape("3A2E5C", (-20, 1660), (400, 1600), (1100, 1640), (1100, 1920), (-20, 1920))
                # người trên đỉnh
                rrect(d, "4A4078", 330, 1086, 420, 30, 12)
                with d.group(440, 1090, 0, .78):
                    nguoi(d, "E88A5A")
                dong(d, 640, 1088, .62, T0+u)
                a = ease(u, muon-.3, muon+.3)
                with d.group(300, 1750, 0, .78):
                    nguoi(d, "4A9AB0")
                dong(d, 510, 1748, .62, T0+u)
                e = win(u, bt-.2, muon, .3)
                if e > 0:
                    for x, y in ((640, 940), (510, 1600)):
                        b = (u % 1)
                        ring(d, XANH, 9, x, y, 130+60*b, a=e*(1-b))
                if a > 0:
                    # hai tín hiệu về một máy so
                    Q = (880, 1380)
                    for (x, y), c in (((740, 960), VANG), ((620, 1620), HONG)):
                        d.line(c, 8, (x, y), (Q[0], y), (Q[0], Q[1]), a=.45*a)
                        for i in range(5):
                            t = (u*.5+i/5) % 1
                            pt = on([(x, y), (Q[0], y), (Q[0], Q[1])], t)
                            d.oval(c, *pt, 15, a=a)
                    rrect(d, "1C1630", Q[0]-150, Q[1]-100, 300, 200, 34, a=a)
                    rrect(d, "2E4C7C", Q[0]-136, Q[1]-86, 272, 172, 26, a=a)
                    for c, dy, ph in ((VANG, -36, .8*ease(u, so, so+1)), (HONG, 36, 0)):
                        d.line(c, 8, *[(Q[0]-116+232*i/40, Q[1]+dy+26*sin(i*.62-u*5+ph)) for i in range(41)], a=a)
        if g > 0:
            with d.group(1150*(1-g), 0):
                h = mix(420, 46, ease(u, khi+.3, mm+.3))
                y0 = 1180
                for sg, c in ((-1, VANG), (1, HONG)):
                    y = y0+sg*h
                    d.line("1C1630", 30, (110, y), (970, y))
                    d.line(c, 18, (110, y), (970, y))
                    b = (u*.5) % 1
                    for i in range(6):
                        d.oval("FFFFFF", 110+860*((i/6+b/6) % 1), y, 13)
                e = ease(u, mm, mm+.4)
                d.line("FFFFFF", 8, (540, y0-h+18), (540, y0+h-18), a=e)
                q = ease(u, deu, deu+.5)
                if q > 0:
                    # nhịp kim giây thưa bên cạnh nhịp rất dày
                    rrect(d, "1C1630", 90, 1370, 900, 290, 34, a=.85*q)
                    for i in range(6):
                        d.line(HONG, 14, (150+156*i, 1400), (150+156*i, 1490), a=q)
                    f = ease(u, deu+.8, D-.8)
                    for i in range(int(131*f)):
                        d.line(XANH, 3, (150+6*i, 1540), (150+6*i, 1630), a=q)
    if g > 0:
        lab(img, "1 mm", 540+1150*(1-g), 1060, 76, "FFFFFF", ease(u, mm, mm+.4), black=True)
