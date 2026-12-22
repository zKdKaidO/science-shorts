from ..chung import *


def khung6(img, add, u, D):
    tat, may, nhieu_, mu, ng, lan = at(6, "tắt đèn"), at(6, "các nhà"), at(6, "nhiều đốm"), at(6, "cả ở chiếc mũ"), at(6, "lẫn những"), at(6, "Lần này")
    b = 1-ease(u, tat+.35, tat+.6)
    sg = ease(u, nhieu_-.2, nhieu_+1.5)
    with vector_layer(img) as d:
        bien(d, u, .30*b)
        if b > 0:
            tau_lan(d, 130, 1610, 1, b, -.62, max(b, .001))
        x, y = 560, 1180+14*sin(u*.8)
        th = max(b, .10+.10*sg)
        sen(d, x, y, -.10, 1.38, u, .85+.12*sin(u*1.3), 1, sg*.95, th, .35)
        w = win(u, may, nhieu_, .4)
        if w > 0:
            # khung ngắm của máy quay thiếu sáng
            for gx in (-1, 1):
                for gy in (-1, 1):
                    X, Y = 540+gx*440, 1180+gy*330
                    d.line("FFFFFF", 9, (X, Y-gy*90), (X, Y), (X-gx*90, Y), a=.85*w)
            d.oval("FF5A4A", 160, 900, 14, a=w*(.5+.5*sin(u*6)))
        for t0, t1, X, Y, rx, ry in ((mu, ng, 780, 1150, 170, 260), (ng, lan, 175, 1225, 135, 230)):
            ring(d, "FFFFFF", 7, X, Y, rx, ry, a=.8*win(u, t0, t1, .3))
        e = ease(u, lan, lan+.8)
        if e > 0:
            for i in range(3):
                f = (u*.45+i/3) % 1
                ring(d, XANH, 6, x, y, 330+230*f, 220+230*f, a=.5*e*(1-f))
