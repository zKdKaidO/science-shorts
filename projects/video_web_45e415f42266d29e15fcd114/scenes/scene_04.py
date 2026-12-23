from ..chung import *


def khung4(img, add, u, D):
    xoay, dau_, nhieu, om, bia, ban = at(4, "xoay nhẹ"), at(4, "Chính hai"), at(4, "khi nối"), at(4, "cả hàng"), at(4, "Bạn cũng"), at(4, "trên mặt bàn")
    b = ease(u, bia, bia+.8)
    with vector_layer(img) as d:
        san(d, u, 0)
        if b > 0:
            d.rect("C99A6A/A8784C/7E5636", 0, 0, 1080, 1920, a=b)
            for i in range(15):
                yy = 60+130*i
                d.line("8A5E3C", 4, *[(x, yy+10*sin(x*.006+i*1.7)) for x in range(0, 1100, 60)], a=.5*b)
            d.rect("3A2418", 0, 0, 1080, 640, a=.50*b)
            for i in range(10):
                d.rect("3A2418", 0, 640+i*12, 1080, 12.6, a=.5*b*(1-(i+.5)/10))
        s = mix(150, 74, ease(u, nhieu-.3, nhieu+1))
        th = .36*sin((u-xoay)*2.2)*win(u, xoay, nhieu, .4) if u < nhieu else 0
        g = mix(0, .27, ease(u, nhieu, om+1))
        n = 1+np.interp(u, [nhieu-.4, nhieu, om+.5], [1, 1, 9])
        P = []
        X, Y = mix(540-2*s, 130, ease(u, nhieu-.3, nhieu+1)), mix(1180, 1420, ease(u, nhieu-.3, nhieu+1))
        r = -g*4.6
        first = (X, Y)
        for i in range(10):
            f = min(1, max(0, n-i))
            if f <= 0:
                break
            if i == 1 and u < nhieu:
                r += th
            cx, cy = X+s*cos(r), Y+s*sin(r)
            P.append((cx, cy, r, f, X, Y))
            X, Y = X+2*s*cos(r), Y+2*s*sin(r)
            r += g
        mx = 0
        for i, (cx, cy, r, f, X, Y) in list(enumerate(P))[::-1]:
            c = blend(CAM if i == 1 else KINH, ("F2E2C0", "E8C890", "F6EBD2")[i % 3] if i != 1 else "F08A5A", b)
            so8(d, cx, cy+(1-f)*260, r, s, c, f*(.86 if b < .5 else 1))
        for i, (cx, cy, r, f, X, Y) in enumerate(P[1:], 1):
            if b > 0:
                d.oval("8A2A1E", X, Y, s*.17, a=b*f)
                d.oval("E8503A", X-2, Y-3, s*.13, a=b*f)
        if len(P) > 1 and u < nhieu:
            X, Y = P[1][4], P[1][5]
            e = win(u, xoay-.2, nhieu, .3)
            carr(d, "FFFFFF", 14, X, Y, s*3.15, -.5, .5, f=ease(u, xoay, xoay+.6), a=e)
            ring(d, "FFFFFF", 11, X, Y, s*.5, a=win(u, dau_, nhieu, .3))
