from ..chung import *


def khung2(img, add, u, D):
    du, chup, cao, thu = at(2, "theo nhịp triều"), at(2, "chụp ảnh"), at(2, "đo độ cao"), at(2, "Thứ nó đo")
    tt = at(2, "từ trường")
    g = ease(u, thu-.2, thu+.6)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                giay(d, 900)
                ghi(d, 900, u, BIEN, 1)
                giay(d, 1200)
                ghi(d, 1200, u, "8A6AE8", 1, 70)
                x = 996
                dash(d, VANG, 7, (x, 790), (x, 1310), a=ease(u, du-.2, du+.3))
                for X, t0, i in ((330, chup, 0), (750, cao, 1)):
                    k = pop(u, t0-.2)
                    if k <= 0:
                        continue
                    with d.group(X, 1540, 0, k):
                        rrect(d, "0A0C28", -150, -130, 300, 260, 34)
                        rrect(d, "4A4A90", -140, -120, 280, 240, 28)
                        if i == 0:
                            rrect(d, "E8E8F8", -92, -50, 184, 118, 16)
                            rrect(d, "E8E8F8", -40, -76, 80, 40, 8)
                            d.oval("2A2A60", 0, 8, 44)
                            d.oval("8CC8FF", 0, 8, 28)
                        else:
                            d.rect("E8E8F8", -20, -92, 40, 184)
                            for q in range(7):
                                d.line("2A2A60", 5, (-20, -80+26*q), (4, -80+26*q))
                            d.line(BIEN, 12, *[(-110+11*j, 20+14*sin(j*.8+u*3)) for j in range(21)])
                        e = ease(u, t0+.3, t0+.6)
                        d.line("FF6A6A", 22, (-104, 90), (104, -90), a=e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                duong_suc(d, 540, 1240, 205, u, 1, ease(u, tt-.2, tt+1.4))
                dat(d, 540, 1240, 205)
                r = -pi*.95+(u-thu)*.32
                with d.group(540+400*cos(r), 1240+420*sin(r), r+pi/2, .52):
                    vt(d)
