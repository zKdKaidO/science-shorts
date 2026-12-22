from ..chung import *


def khung4(img, add, u, D):
    di, kq, ba, luoi_, con, cao = at(4, "đối chiếu"), at(4, "Kết quả"), at(4, "Những bà"), at(4, "có thể dùng"), at(4, "Còn anh chàng"), at(4, "Nó cạo")
    g1, g2 = ease(u, ba-.4, ba+.5), ease(u, con-.4, con+.9)
    with vector_layer(img) as d:
        bien(d, u, .35*(1-g2)+.10)
        if g1 < 1:
            with d.group(-1150*g1, 0):
                rrect(d, "CFE8F2", 70, 800, 940, 430, 40, a=.13)
                d.line("FFFFFF", 9, (70, 830), (70, 1190), (110, 1230), (970, 1230), (1010, 1190), (1010, 830), a=.7)
                sen(d, 540, 1015, 0, 1.12, u, .7+.15*sin(u*1.5), 1, uon=.35)
                k = ease(u, di-.4, di+1.2)
                n = 34
                for i in range(int(n*k)):
                    x = 130+25*i
                    y1, y2 = 1470+72*sin(i*.42+u*1.6), 1470-72*sin(i*.42+u*1.6)
                    c = ("FF8A6A", "6FF3FF", "FFE6A0", "B8A0FF")[int(4*rnd(i))]
                    d.line(c, 8, (x, y1), (x, y2), a=.85)
                    d.oval("FFFFFF", x, y1, 11)
                    d.oval("9FD8E8", x, y2, 11)
                e = ease(u, kq, kq+.5)
                ring(d, "FFE6A0", 12, 540, 1015, 430, 200, f=e, a=e)
        if g1 > 0 and g2 < 1:
            with d.group(1150*(1-g1), 1300*g2):
                P = [(-20+45*i, 1450+34*sin(i*.7)+20*sin(i*1.9)) for i in range(26)]
                d.shape("6A5A6E/3A3048/1E1828", *P, (1110, 1960), (-20, 1960))
                for i in range(40):
                    x = 20+27*i
                    h = 26+34*rnd(i)
                    y = np.interp(x, [p[0] for p in P], [p[1] for p in P])
                    if x > 330+60*(u-ba) or x < 120:
                        d.line("6FA85A", 8, (x, y+6), (x+8*sin(u*1.5+i), y-h*.6, x+14*sin(u*1.5+i), y-h), a=.9)
                X = 330+36*(u-ba)
                Y = np.interp(X, [p[0] for p in P], [p[1] for p in P])-58
                with d.group(X, Y, .03*sin(u*2)):
                    P2 = [(-190, 30), (-90, 10), (20, 2), (120, 14), (170, 26)]
                    than(d, "2A3A7A", P2, (26, 104, 124, 100, 60))
                    than(d, "5A7AE0", P2, (18, 92, 112, 88, 48))
                    than(d, "FFD23E", [(x, y+48) for x, y in P2], (10, 18, 20, 18, 12))
                    for i in range(8):
                        q = -2.4+.24*i
                        d.line("FFB03A", 13, (-96+9*i, -34), (-110+14*i, -84-10*sin(i+u*2)))
                    for g in (0, 26):
                        d.line("FFB03A", 11, (138+g*.6, -8), (158+g, -62))
                    k = ease(u, luoi_, luoi_+.3)
                    lx = 26*(.5+.5*sin(u*9))
                    d.line("FF7A8A", 17, (184, 40), (206+lx, 60), a=k)
        if g2 > 0:
            with d.group(0, -1500*(1-g2)):
                z = mix(1.05, .52, ease(u, con+.3, cao+.2))
                sen(d, 540+30*sin(u*.7), 1150+24*sin(u*.9), -.12, z, u, .8+.2*sin(u*1.7), 1, uon=.7)
                k = ease(u, cao-1.6, cao-.6)
                for g in (-1, 1):
                    arr(d, "9FD8E8", 9, (540, 1150+g*170), (540, 1150+g*430), f=k, a=.7)
                hoi(d, 830, 1010, 1.25*pop(u, cao), 1, "FFE6A0")
