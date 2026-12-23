from ..chung import *


def khung2(img, add, u, D):
    lam, hay, thu = at(2, "rung theo"), at(2, "hay tìm"), at(2, "đã thử")
    with vector_layer(img) as d:
        phong(d, u, 0)
        for i, (x0, t0) in enumerate(((50, .1), (555, hay-.2))):
            k = ease(u, t0, t0+.5)
            if k <= 0:
                continue
            w, y0, h = 475, 760, 860
            e = ease(u, thu, thu+.4)
            rrect(d, blend("0E1A18", SONG, e), x0-10, y0-10, w+20, h+20, 44, a=k)
            rrect(d, "2C5048/1C3630", x0, y0, w, h, 36, a=k)
            X = x0+w*.56
            for q in range(5):
                r = 40+((u*260+q*105) % 525)
                if r < 215:
                    d.line(SONG, 13, *arc(x0-10, y0+h/2, r+30, -.62, .62), a=k*(1-r/330))
            b = 46*ease(u, lam-.2, lam+.5) if i == 0 else 40*(1-ease(u, hay+.1, hay+1.0))
            rem(d, u, b, X, y0+86, y0+h-60, 38, k)
            if i == 1 and u > hay+.6:
                for yy in (y0+260, y0+h/2, y0+h-220):
                    for g in (-1, 1):
                        arr(d, "FFFFFF", 11, (X+g*130, yy), (X+g*44, yy), a=ease(u, hay+.7, hay+1.1))
            if i == 0:
                for q in range(3):
                    r = ((u*260+q*105) % 315)
                    d.line(LUA, 11, *arc(X-60, y0+h/2, r+90, -.5, .5), a=.8*k*(1-r/315)*ease(u, lam, lam+.5)*(1 if r < 160 else 0))
