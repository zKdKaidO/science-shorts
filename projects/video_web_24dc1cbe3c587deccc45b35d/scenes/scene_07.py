from ..chung import *


def khung7(img, add, u, D):
    chong, giu, phan, thu, giam, con = at(7, "chống lại"), at(7, "Mảnh lụa được"), at(7, "một phần âm"), at(7, "Trong phép"), at(7, "có thể giảm"), at(7, "Con số")
    h = ease(u, thu-.3, thu+.5)
    with vector_layer(img) as d:
        phong(d, u, 0)
        s = mix(1, .72, h)
        with d.group(540, mix(1180, 1010, h), 0, s, anchor=(540, 1180)):
            nh = .5+.5*sin(u*9)
            dan(d, 200, 1330, .88, nh)
            song(d, 220, 1230, u, 0, 430, chu=.698, qmo=.72, R=1500, toi=310)
            y_ = ease(u, giu-.2, giu+.9)
            b = 58*(1-.93*y_)
            P = rem(d, u, b, 560, w=46, soi_=True)
            e = win(u, chong-.2, giu+1.4, .4)
            if e > 0:
                sg = -1 if sin(u*9) > 0 else 1
                for i in (6, 11, 16, 21, 26):
                    px, py = P[i]
                    arr(d, SOI, 15, (px-sg*30, py), (px+sg*(60+60*abs(sin(u*9))), py), a=e)
            for q in range(4):
                r = ((u*430) % 300)+q*300
                if r < 380:
                    d.line(LUA, 11, *arc(440, 1180, 190+r, -.50, .50), a=.85*(1-r/420)*(1-.80*y_))
            tai_nghe(d, 950, 1180, 1.1)
            e = ease(u, phan-.2, phan+.5)
            if e > 0:
                for q in range(3):
                    r = ((u*430) % 300)+q*300
                    if r < 330:
                        d.line("FFE8C0", 11, *arc(660, 1180, 160+r, pi-.5, pi+.5), a=.8*e*(1-r/360))
        if h > 0:
            # mức truyền âm
            for i, (y, v, c) in enumerate(((1500, 1., "9AA8A0"), (1640, mix(1, .25, ease(u, giam, giam+1.0)), LUA))):
                rrect(d, "0E1A18", 90, y-46, 900, 92, 30, a=h)
                rrect(d, c, 102, y-34, 876*v*h, 68, 22, a=h)
            if u > con:
                e = ease(u, con, con+.4)
                d.line("FFFFFF", 14, (870, 1380), (950, 1380), a=e*0)
    lab(img, "truyền âm giảm tới 75%", 540, 1770, 60, LUA, ease(u, giam+.2, giam+.7), black=True)
