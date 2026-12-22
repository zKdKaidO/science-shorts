from ..chung import *


def khung2(img, add, u, D):
    dat, luot = at(2, "dưới đất"), at(2, "lướt qua")
    g = ease(u, dat-.7, dat+.5)
    with vector_layer(img) as d:
        if g < 1:
            with d.group(0, -1900*g):
                buong(d, u, 0, 0, 1)
                # ô kính bị bỏ: viền nét đứt chỗ màn hình
                dashp(d, XANH, 12, [mix2(p, q, i/20) for p, q in (((200, 690), (880, 690)), ((880, 690), (880, 1170)), ((880, 1170), (200, 1170)), ((200, 1170), (200, 690))) for i in range(20)], a=ease(u, .3, .8), on=2, off=1, f=ease(u, .3, 1.6))
        if g > 0:
            with d.group(0, 1900*(1-g)):
                troi(d, u, 1620)
                x = mix(1500, -420, ease(u, dat+.1, D+1.0))
                with d.group(x, 900, 0, .8):
                    cu(d)
                shade(d, x, 1680, 260, 22, .3)
                with d.group(540, 1700, 0, 1.0):
                    nguoi(d)
                tai_cho(d, 580, 1442, u, ease(u, dat+.3, dat+.8))
                e = ease(u, luot-.2, D)
                for q in range(3):
                    r = 120+((u*520+q*200) % 600)
                    d.line("FFFFFF", 9, *arc(x+60, 900, r, .25*pi, .75*pi), a=.7*e*(1-(r-120)/600))
