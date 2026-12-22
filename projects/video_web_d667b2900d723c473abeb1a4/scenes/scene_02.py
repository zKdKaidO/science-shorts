from ..chung import *


def khung2(img, add, u, D):
    nao, hai, cau = at(2, "chiếc nào"), at(2, "Hai chiếc"), at(2, "câu hỏi")
    z = ease(u, hai, D)
    with vector_layer(img) as d:
        with d.group(mix(540, 700, z), mix(1200, 1120, z), 0, mix(1, 1.75, z), anchor=(540, 1200)):
            d.rect("8E6A9C", -900, -900, 3000, 4000)
            nen(d)
            d.rect("5C3A34/2E1C22", -900, BAN, 3000, 1400)
            d.line("B4806A", 8, (-900, BAN), (2000, BAN))
            for x, h in ((290, 14), (790, 0)):
                shade(d, x, BAN+8, 170, 20, .45)
                dong(d, x, BAN-h, 1.12, T0+9+u)
            bia(d, 290, BAN)
            y = mix(900, BAN-14, ease(u, .2, hai+.5))
            dash(d, XANH, 6, (60, y), (1020, y), a=.9)
            for x, t0 in ((290, nao-.1), (790, nao+.35)):
                e = pop(u, t0)*(1-ease(u, hai-.3, hai+.2))
                if e > 0:
                    with d.group(x, 770, 0, e):
                        P = arc(0, -20, 34, -pi, .62, n=20)+[(8, 34), (0, 62)]
                        d.line("1C1630", 34, *P)
                        d.line(VANG, 20, *P)
                        d.oval("1C1630", 0, 100, 19)
                        d.oval(VANG, 0, 100, 12)
