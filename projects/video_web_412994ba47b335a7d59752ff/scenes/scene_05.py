from ..chung import *


def khung5(img, add, u, D):
    giat, vot, ghi, so_, con, can_ = at(5, "giật cần"), at(5, "mà vớt"), at(5, "đâu thể"), at(5, "Ở đây"), at(5, "Còn để"), at(5, "mình quay")
    g1 = ease(u, giat+.6, vot-.1)
    g2 = ease(u, can_-.3, can_+.5)
    with vector_layer(img) as d:
        if g2 < 1:
            sau(d, u, 1)
            d.rect("8AD0D0/3A98A0", 0, 0, 1080, 1130)
            mo_tren(d, 940, 0.57, "0E3A44")
            P = [(54*i, 1130+8*sin(i*.8+u*2)) for i in range(21)]
            d.line("FFFFFF", 10, *P, a=.9)
        if g1 < 1 and g2 < 1:
            with d.group(-1150*g1, 0):
                j = max(0, sin(u*9))**3 if u > giat-.2 else 0
                q = .16*j
                tip = (560-60*j, 800-70*j)
                d.line("3A2418", 26, (1100, 1180), (860, 1000), tip)
                d.line("D89A5A", 16, (1100, 1180), (860, 1000), tip)
                py = 1130+10*sin(u*3)-90*j
                d.line("FFFFFF", 4, tip, (420, py-46))
                d.oval("FFFFFF", 420, py, 34, 44)
                d.shape("E8453A", (386, py), (454, py), (448, py+26), (420, py+44), (392, py+26))
                d.line("FFFFFF", 4, (420, py+44), (420, py+330))
                d.line("D8E0E0", 9, *arc(406, py+338, 18, 0, pi*1.2))
                for i in range(4):
                    ca(d, 200+210*i+50*sin(u*.7+i), 1480+70*(i % 2), 1.2, u, "E8F0D0", .8, i % 2 == 0)
        if g1 > 0 and g2 < 1:
            with d.group(1150*(1-g1)-1150*g2, 0):
                rrect(d, "3A2418", 40, 800, 1000, 800, 26)
                d.rect("FFF6E2", 60, 820, 472, 760)
                d.rect("F6EAD0", 548, 820, 472, 760)
                n = int(100*ease(u, vot-.6, vot+.5))
                for k in range(n):
                    c, r = k//5 % 4, k//20
                    x = 92+108*c+17*(k % 5)
                    y = 880+136*r
                    if k % 5 == 4:
                        d.line("D8402E", 9, (92+108*c-6, y+80), (92+108*c+62, y+16))
                    else:
                        d.line("3A4A50", 9, (x, y), (x, y+96))
                for i in range(3):
                    k = pop(u, vot+.2+.2*i)
                    if k > 0:
                        ca(d, 780, 960+190*i, 2.3*k, u*.3, "3A98A0")
                e = pop(u, ghi-.3)
                if e > 0:
                    with d.group(540, 1200, 0, e):
                        d.oval("3A2418", 0, 0, 92)
                        d.oval("FFFFFF", 0, 0, 80)
                        d.line("3A2418", 17, (-40, -19), (40, -19))
                        d.line("3A2418", 17, (-40, 19), (40, 19))
                        d.line("D8402E", 19, (38, -54), mix2((38, -54), (-38, 54), ease(u, ghi+.1, ghi+.5)), a=ease(u, ghi+.1, ghi+.2))
                e = win(u, so_+.4, con, .3)
                if e > 0:
                    d.line(MO, 16, (66, 826), (526, 826), (526, 1574), (66, 1574), (66, 826), a=e*(.7+.3*sin(u*5)))
        if g2 > 0:
            with d.group(1150*(1-g2), 0):
                bai(d, u)
                can(d, 540, 1390, u, .02, 820)
