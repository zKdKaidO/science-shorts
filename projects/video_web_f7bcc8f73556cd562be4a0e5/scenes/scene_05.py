from ..chung import *


def khung5(img, add, u, D):
    nhieu, vat, dap, neu, du_, hai = at(5, "ở nhiều bước sóng"), at(5, "Vật nóng"), at(5, "Đáp án"), at(5, "Còn nếu"), at(5, "chẳng có khí quyển"), at(5, "gần hai nghìn bảy")
    g = ease(u, dap-.3, dap+.5)
    with vector_layer(img) as d:
        nen(d, u)
        rrect(d, "12060A", 14-1150*g, 790, 1052, 612, 20)
    if g < 1:
        a, (x, y, w, h) = the(img, "t1.jpg", u, -1, dap+.6, "Biểu đồ: NASA, ESA, CSA, R. Crawford (STScI)", y=1095, w=1020, zoom=(1., 1.), nen=False, x=540-1150*g)
        with vector_layer(img) as d:
            e = ease(u, nhieu-.2, nhieu+1.2)
            pts = [((px-166)/1226, (py-270)/497) for px, py in ((260, 679), (414, 663), (567, 645), (786, 674), (957, 562), (1127, 581), (1298, 569))]
            for i, (p, q) in enumerate(pts):
                k = ease(e*7, i, i+1)
                p = (p-.29)/.71
                if p < 0:
                    continue
                ring(d, VANG, 8, x+w*p, y+h*q, 30*k, a=k)
            for i in range(60):
                t = i/60
                d.rect(blend("FF9A4A", "7A1420", t), 30-1150*g+17*i, 1430, 18, 60, a=ease(u, nhieu, nhieu+.6))
            e = ease(u, vat-.2, vat+.5)
            if e > 0:
                X = 540-1150*g
                glow(d, CAM, X, 1640, 260, .5*e)
                d.oval("FF9A4A/C8381C", X, 1640, 84*e)
                for i in range(10):
                    b = tau*i/10
                    for j in range(2):
                        t = (u*.5+j/2) % 1
                        r = 105+130*t
                        d.line("FFB070", 9, (X+r*cos(b), 1640+r*sin(b)*.8), (X+(r+26)*cos(b), 1640+(r+26)*sin(b)*.8), a=e*(1-t))
        lab(img, "đá trần", x+w*.72, y+h*.22, 46, "E8E4E0", ease(u, nhieu+.6, nhieu+1.), black=True)
        lab(img, "khí quyển dày", x+w*.76, y+h*.84, 46, "FFC060", ease(u, nhieu+.6, nhieu+1.), black=True)
    if g > 0:
        ox = 1150*(1-g)
        m = .60*ease(u, dap, dap+1.)
        with vector_layer(img) as d:
            with d.group(ox, 0):
                thuoc(d, 300, 1580, 800, m)
                y1, y2 = 1580-780*.60, 1580-780*.90
                e = ease(u, dap+.5, dap+1.)
                d.line(VANG, 14, (250, y1), (450, y1), a=e)
                e = ease(u, neu, neu+.6)
                # mặt đá trần phơi dưới sao
                if e > 0:
                    d.shape("12060A", (520, 1700), (560, 1520), (690, 1470), (820, 1500), (940, 1460), (1040, 1540), (1100, 1700))
                    d.shape("B04A30/4A1A18", (532, 1700), (570, 1530), (692, 1482), (820, 1512), (940, 1474), (1030, 1546), (1100, 1700), a=e)
                    for i in range(4):
                        arr(d, VANG, 12, (640+110*i, 1270), (600+110*i, 1440), ease(u, neu+.15*i, neu+.6+.15*i), e)
                e = ease(u, hai-.4, hai+.3)
                dash(d, "FFFFFF", 14, (250, y2), (450, y2), a=e)
        lab(img, "≈ 1.800 °C", 720+ox, y1, 82, VANG, ease(u, dap+.5, dap+1.), black=True)
        lab(img, "gần 2.700 °C", 760+ox, y2, 82, "FFFFFF", ease(u, hai-.4, hai+.3), black=True)
