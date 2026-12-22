from ..chung import *


def khung6(img, add, u, D):
    chuyen, chinh, nhom, giu, so, nhieu, it = at(6, "một chuyển đổi"), at(6, "chỉnh nhịp"), at(6, "Nhóm ở Mỹ"), at(6, "Họ giữ"), at(6, "so phần trên"), at(6, "Nhiều tác động"), at(6, "ít làm rối")
    g = ease(u, nhom-.2, giu+.1)
    with vector_layer(img) as d:
        nen(d, ban=False)
        d.rect("141230", 0, 0, 1080, 1920, a=.45)
        if g < 1:
            with d.group(-1150*g, 0):
                k = ease(u, chinh, chinh+1.4)
                w = mix(.040+.012*sin(u*2.4), .030, k)
                c = blend("FF7A9A", XANH, k)
                P = [(x, 1010+70*sin(x*w-u*9)) for x in range(-10, 1095, 12)]
                d.line(c, 44, *P, a=.16)
                d.line(c, 13, *P)
                # hai nấc của nguyên tử
                n = ease(sin(u*3.2), -.25, .25)
                for y in (1300, 1520):
                    d.line("FFFFFF", 12, (330, y), (750, y), a=.85*ease(u, .2, .7))
                e = ease(u, chuyen-.2, chuyen+.3)
                arr(d, VANG, 12, (690, 1500), (690, 1325), a=e)
                y = mix(1520, 1300, n*e)-42
                glow(d, VANG, 540, y, 120, .55)
                ball(d, VANG, 540, y, 40)
                dash(d, VANG, 7, (540, y-50), (540, 1080), a=.6*e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                r = ease(u, nhieu-.1, nhieu+.4)*(1-.5*ease(u, it, it+.8))
                jx, jy = 26*r*sin(u*17), 14*r*sin(u*23+1)
                t = ease(u, so-.2, so+.5)
                glow(d, "7F9CF0", 420+jx, 1180+jy, 420, .30)
                for i in range(110):
                    a, q = tau*rnd(i), sqrt(rnd(i, 1))
                    x = 420+jx+150*q*cos(a)+5*sin(u*2+i)
                    v = 330*q*sin(a)
                    y = 1180+jy+v+5*cos(u*1.7+i*2)
                    c = blend("C8D4FF", VANG if v < 0 else HONG, t if abs(v) > 40 else 0)
                    d.oval(c, x, y, 11, a=.95)
                if t > 0:
                    dash(d, "FFFFFF", 7, (200, 1180), (640, 1180), a=t)
                    for sg, c in ((-1, VANG), (1, HONG)):
                        y = 1180+sg*170
                        d.line(c, 9, (600+jx, y+jy), (700, y), a=t)
                        rrect(d, "1C1630", 700, y-84, 300, 168, 28, a=t)
                        d.line(c, 9, *[(724+252*i/40, y+jy*1.6+38*sin(i*.55-u*6-(.5 if sg < 0 else 0))) for i in range(41)], a=t)
                e = ease(u, it-.4, it+.3)
                if e > 0:
                    rrect(d, "1C1630", 700, 1560, 300, 110, 28, a=e)
                    d.line(XANH, 14, (730, 1615), (970, 1615), a=e)
                    arr(d, "FFFFFF", 11, (850, 1450), (850, 1545), a=e)
