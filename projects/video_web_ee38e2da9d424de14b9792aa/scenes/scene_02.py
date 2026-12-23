from ..chung import *


def khung2(img, add, u, D):
    tren, them, bo = at(2, "trên người con"), at(2, "thêm một hạt"), at(2, "bỏ sót")
    z = 1+.10*ease(u, 0, D)
    with vector_layer(img) as d:
        vuon(d, u)
        with d.group(500, 1300, 0, z*1.13, anchor=(500, 1240)):
            hoa(d, HX, HY, 1, 0, bo=1)
            glow(d, "FFFFFF", 500, 1245, 250, .55)
            buom(d, BX, BY, 1.12, .75)
            e = 1-.65*ease(u, them, them+.6)
            hat(d, HX-9, HY+14, 17, e, u*.3)
            ring(d, "FFFFFF", 8, HX-9, HY+14, 42+3*sin(u*5), a=win(u, tren-.3, them+.2, .3))
            k = ease(u, them-.1, them+.4)
            hat(d, 512, 1080, 17*k+.1, k, u*.3)
            ring(d, "FFFFFF", 8, 512, 1080, 42+3*sin(u*5), a=k)
        hoi(d, 880, 1320, 1.35*pop(u, bo-.1), 1)
