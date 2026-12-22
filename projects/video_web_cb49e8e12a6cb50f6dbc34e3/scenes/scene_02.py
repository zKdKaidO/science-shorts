from ..chung import *


def khung2(img, add, u, D):
    chua, tua_, vong = at(2, "chừa cả"), at(2, "những tua đỏ"), at(2, "một cái vòng")
    with vector_layer(img) as d:
        nen(d, u)
        g = ease(u, .1, chua+.8)
        yb = mix(1420, 1600, g)
        bien_(d, u, yb)
        s = mix(.72, .50, g)
        L = choc(u, 1)
        giong(d, mix(690, 540, g), yb-130*s-10, s, L)
        a = pop(u, tua_-.1)
        e = ease(u, vong-.1, vong+.8)
        f = .78+.22*sin(u*13)*sin(u*7)
        vanh(d, 540, 1000, 440*e, 128*e, e*f, 18)
        tua(d, 540, 1100, .82, min(1, a)*f)
        ngam(d, mix(690, 540, g), mix(1330, 1190, g), mix(600, 1000, g), mix(400, 1000, g), 1-.55*ease(u, tua_, tua_+.6))
