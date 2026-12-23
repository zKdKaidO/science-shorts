from ..chung import *


def khung3(img, add, u, D):
    rut, vi, voi, nap, roi, mau_ = at(3, "Bạn rút"), at(3, "vì năng"), at(3, "Với cái"), at(3, "Nó đã được"), at(3, "Có rồi"), at(3, "Mấu chốt")
    g = ease(u, voi-.3, voi+.5)
    with vector_layer(img) as d:
        xuong(d, u)
        if g < 1:
            with d.group(-1100*g, 0):
                f = ease(u, rut, rut+.6)
                x, y, w, h = 350, 760, 380, 700
                Y = y+h+10+230*f
                P = smooth([(540, Y+60), (540, Y+130), (640, Y+200), (900, Y+190), (1150, Y+160)], 8)
                d.line("0C0A0A", 26, *P)
                d.line("E8E4DC", 17, *P)
                rrect(d, "0C0A0A", 540-44, Y-6, 88, 80, 12)
                rrect(d, "F4F0E8", 540-37, Y, 74, 66, 9)
                d.rect("B8B4AC", 540-22, Y-26, 44, 26)
                glow(d, "8FC8FF", 540, 1100, 380, .35)
                rrect(d, "0A0A0E", x-14, y-14, w+28, h+28, 58)
                rrect(d, "4A7FC8/7A5FC0", x, y, w, h, 46)
                rrect(d, "0A0A0E", 540-52, y+18, 104, 24, 12)
                # pin trong máy
                bx, by, bw, bh = 440, 960, 200, 330
                k = ease(u, vi-.2, vi+.5)
                rrect(d, "0C1424", bx-10, by-10, bw+20, bh+20, 30, a=.55+.35*k)
                rrect(d, "0C1424", 540-40, by-34, 80, 30, 8, a=.55+.35*k)
                m = mix(.72, .92, ease(u, 0, rut))
                rrect(d, "9CFFB4/6DF08A", bx+8, by+8+(bh-16)*(1-m), bw-16, (bh-16)*m, 20, a=.75+.25*sin(u*3)*k)
                if f < .5:
                    d.shape("FFFFFF", (560, 1040), (490, 1150), (535, 1150), (515, 1235), (595, 1115), (547, 1115), a=1-2*f)
        if g > 0:
            with d.group(1100*(1-g), 0):
                m = ease(u, nap-.1, roi+.3)
                vom(d, day=m)
                day_dien(d)
                den(d, ease(u, roi, roi+.3), u)
                hoi(d, 540, 1560, 1.1*pop(u, voi+.4)*(1-ease(u, nap+.3, nap+.6)), 1, VANG)
                # dây nạp cắm vào chân trái
                f = ease(u, nap-.6, nap+.1)*(1-ease(u, roi-.3, roi+.3))
                X = mix(-260, 96, f)
                P = [(X-400+20*i, 1560+30*sin(i*.35)*(1-i/20)) for i in range(20)]+[(X-20, 1470)]
                d.line("0C0A0A", 26, *P)
                d.line(VANG, 16, *P)
                rrect(d, "0C0A0A", X-54, 1410, 66, 76, 10)
                rrect(d, "FFE7A8", X-48, 1416, 54, 64, 8)
                d.rect("B8B4AC", X+10, 1428, 26, 10)
                d.rect("B8B4AC", X+10, 1456, 26, 10)
                if m > 0 and f > .9:
                    for i in range(8):
                        t = (u*.8+i/8) % 1
                        q = pi+pi*t*.98
                        e_(d, CX+335*cos(q), CY+335*sin(q), 1, 1-t*.3)
                w = ease(u, mau_, mau_+.6)
                if w > 0:
                    for i in range(14):
                        q = pi+pi*(i+.5)/14
                        r = 335+42*sin(i*2.3+u*1.5)
                        e_(d, CX+r*cos(q), CY+r*sin(q), 1, w)
