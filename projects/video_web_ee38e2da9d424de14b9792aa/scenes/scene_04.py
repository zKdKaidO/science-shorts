from ..chung import *


def khung4(img, add, u, D):
    it, quanh, ngay, xe, gan, ca = at(4, "một ít điện"), at(4, "Quanh chiếc"), at(4, "Ngay cả"), at(4, "vẫn có thể"), at(4, "Phía gần"), at(4, "thế là cả")
    tach = ease(u, 1.2, it+.8)
    h = ease(u, quanh-.4, quanh+.4)
    g = ease(u, ngay-.4, ngay+.3)
    with vector_layer(img) as d:
        vuon(d, u)
        Y = mix(1080, 900, h)
        if h < 1:
            a = 1-h
            y0 = 1090+150*tach
            P = [(110, y0), (970, y0), (1010, y0+230), (70, y0+230)]
            d.shape("3A1A4A", *[(px, py+8) for px, py in P], a=a)
            d.shape("8A4AAA/5A2A78", *P, a=a)
            for i in range(11):
                k = ease(u, it-.4+.09*i, it+.5+.09*i)
                x = 170+74*i
                dau_(d, x, y0+66, 22, True, a)
                dau_(d, x, mix(y0+130, Y-60, k), 21, False, a*(1 if k < 1 else 0))
        thuoc(d, 540, Y, 0, 1, 1, 1 if u > it+1.4 or h > 0 else 0)
        if u <= it+1.4 and h <= 0:
            for i in range(11):
                if ease(u, it-.4+.09*i, it+.5+.09*i) >= 1:
                    dau_(d, 540-370+74*i, Y-60, 21, False)
        e = ease(u, quanh, quanh+.8)
        if e > 0:
            for i in range(9):
                x = 180+90*i
                xx = x+(x-540)*.35
                P = smooth([(x, Y+12), ((x+xx)/2, Y+300), (xx, Y+820)], 8)
                d.line("FFFFFF", 7, *part(P, e), a=.35)
                t = (u*.35+i*.21) % 1
                d.oval("FFFFFF", *on(P, 1-t), 9, a=.8*e)
        if g > 0:
            f = ease(u, ca-.1, ca+1.0)
            y = mix(1430, 1180, f)
            P = [(200, y-120), (510, y-150), (880, y-116), (870, y+110), (560, y+146), (214, y+116)]
            d.shape("3A3A3A", *[(540+(px-540)*1.03, y+(py-y)*1.07) for px, py in P], a=g)
            d.shape("FFFFFF/E8ECE4", *P, a=g)
            s = 34*ease(u, xe-.1, xe+.9)
            for i in range(6):
                x = 280+104*i
                dau_(d, x-16*(1-s/34), y-22-s, 30, True, g)
                dau_(d, x+16*(1-s/34), y+22+s, 30, False, g)
            e = ease(u, gan-.1, gan+.4)
            for x in (330, 750):
                arr(d, DUONG, 26, (x, y-130), (x, y-250), a=e)
            for x in (330, 750):
                arr(d, AM, 15, (x, y+130), (x, y+205), a=e, head=34)
