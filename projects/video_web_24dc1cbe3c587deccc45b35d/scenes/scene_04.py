from ..chung import *


def khung4(img, add, u, D):
    khau, doi, mic, dan_, lua_, bu, nho = at(4, "khâu vào"), at(4, "có thể đổi"), at(4, "Giờ mình"), at(4, "Đúng khi"), at(4, "mình cho tấm"), at(4, "Nếu hai"), at(4, "tiếng đàn tại")
    g = ease(u, mic-.3, mic+.5)
    with vector_layer(img) as d:
        phong(d, u, 0)
        if g < 1:
            with d.group(-1150*g, 0):
                # mặt lụa dệt phóng to
                rrect(d, "8A3A58", 60, 760, 960, 820, 30)
                for i in range(20):
                    d.line(LUA, 30, (72, 788+42*i), (1008, 788+42*i), a=.95)
                for i in range(23):
                    d.line("FFD0E0", 14, (80+41*i, 772), (80+41*i, 1568), a=.55)
                f = ease(u, khau-.3, doi-.3)
                sig = ease(u, doi-.1, doi+.4)
                for r in range(3):
                    y = 930+240*r
                    s = 1+.55*sig*sin(u*7)
                    P = [(60+960*i/60, y+34*sin(i*.55)*s) for i in range(61)]
                    ff = ease(f, r*.2, r*.2+.6)
                    d.line("7A4A10", 40, *part(P, ff))
                    d.line(SOI, 28, *part(P, ff))
                    d.line("FFFBE0", 7, *[(x, yy-8) for x, yy in part(P, ff)], a=.8)
                    if sig > 0:
                        for i in range(4):
                            t = (u*.9+i/4+r*.1) % 1
                            glow(d, "FFFFFF", *on(P, t), 54, .9*sig)
        if g > 0:
            with d.group(1150*(1-g), 0):
                micro(d, 160, 1130, 1.25)
                bu_ = ease(u, bu-.2, nho+.3)
                bien_l = ease(u, lua_-.2, lua_+.7)
                bien_d = ease(u, dan_-.4, dan_+.2)
                rows = ((860, SONG, lambda x: bien_d*sin(x*.021-u*5)), (1130, LUA, lambda x: -bien_l*(.45+.55*bu_)*sin(x*.021-u*5)), (1440, "FFFFFF", None))
                for i, (y, c, F) in enumerate(rows):
                    y = mix(y, 1130, 0)
                    dash(d, "BFE0D0", 4, (330, y), (1030, y), a=.5)
                    if F is None:
                        F = lambda x: rows[0][2](x)+rows[1][2](x)
                    P = [(330+7*k, y-88*F(330+7*k)) for k in range(101)]
                    a = (bien_d, bien_l, ease(u, bu-.3, bu+.2))[i]
                    d.line("0E1A18", 26, *P, a=.6*a)
                    d.line(c, 16, *P, a=a)
                e = win(u, dan_, bu, .3)
                arr(d, SONG, 15, (290, 910), (290, 790), a=e)
                arr(d, LUA, 15, (290, 1080), (290, 1200), a=win(u, lua_, bu, .3))
                e = ease(u, bu, bu+.4)
                d.line("FFFFFF", 12, (290, 1290), (330, 1290), a=e)
                d.line("FFFFFF", 12, (290, 1316), (330, 1316), a=e)
                ring(d, "FFFFFF", 9, 160, 1130, 118, a=ease(u, nho, nho+.4))
