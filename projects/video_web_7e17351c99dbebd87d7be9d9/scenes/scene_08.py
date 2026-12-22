from ..chung import *


def khung8(img, add, u, D):
    vl, dau, voi, vuong, muon, la = at(8, "Bạn muốn"), at(8, "hay muốn"), at(8, "Với bài"), at(8, "đã vướng"), at(8, "Muốn bớt"), at(8, "lại là cây")
    g = ease(u, voi-.3, voi+.4)
    with vector_layer(img) as d:
        ban_ve(d, u)
        if g < 1:
            with d.group(0, -1500*g*0):
                a = 1-g
                for i, x in enumerate((285, 795)):
                    k = pop(u, (.5, dau-.2)[i] if i else .4)
                    if k <= 0:
                        continue
                    e = win(u, vl if i == 0 else dau, dau if i == 0 else voi+1, .3)
                    with d.group(x, 1180, 0, k*(1+.05*e)):
                        rrect(d, "0C1626", -222, -322, 444, 644, 50, a=a)
                        rrect(d, blend("2F78B4", CAM, .5*e), -210, -310, 420, 620, 42, a=a)
                        if i == 0:
                            rrect(d, tone(VUA, -.6), -128, -118, 256, 256, 22, a=a)
                            rrect(d, VUA, -118, -108, 236, 236, 16, a=a)
                            for j in range(16):
                                d.oval("9A9082", -95+190*rnd(j), -85+190*rnd(j, 1), 7+6*rnd(j, 2), a=a)
                            arr(d, "FFFFFF", 22, (0, -270), (0, -140), a=a)
                            arr(d, "FFFFFF", 22, (0, 290), (0, 160), a=a)
                        else:
                            but(d, 0, 200, 0, .74, 1, a=a, nho=mix(1.8, .55, ease(u, dau+.2, dau+1.4)))
                            d.line(VUA, mix(60, 18, ease(u, dau+.2, dau+1.4)), (-150, 235), (150, 235), a=a)
        if g > 0:
            ke(d, g)
            t = ease(u, muon, la)
            w = mix(34, 13, t)
            cau(d, w, VUA, g)
            tai(d, u, voi+.2, 0, 7, 2, 966+(34-w)/2)
            e = win(u, vuong-.2, muon+.2, .3)
            for i in range(3):
                P = ((262, 1238), (540, 1105), (818, 1238))[i]
                ring(d, "FF6A4A", 12, *P, 52+6*sin(u*6), a=e)
            k = ease(u, muon-.2, muon+.7)
            if k > 0:
                x, y = mix(1300, 640, k), 1690
                but(d, x, y, .9, 1.0, nho=mix(1.5, .5, t))
                P = [(120+(x-120)*i/20, y+12*sin(i*.9)) for i in range(21)]
                d.line("FFFFFF", mix(38, 12, t), *P, a=k)
