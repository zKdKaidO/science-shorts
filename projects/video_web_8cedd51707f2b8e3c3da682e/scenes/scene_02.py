from ..chung import *


def khung2(img, add, u, D):
    phang, kho, sao_, treo = at(2, "nằm phẳng"), at(2, "Câu hỏi"), at(2, "những miếng"), at(2, "khi treo")
    with vector_layer(img) as d:
        nen(d, u, 1640)
        g = ease(u, kho-.3, sao_)
        if g < 1:
            m = mix(1., 1.98, ease(u, .1, phang+.3))
            for i, x in enumerate((215, 540, 865)):
                y = mix(1120, 1560, ease(u, .1, phang+.3))
                kieng(d, x, y, 175*(1-g), m, .4*i+.3, a=1-g)
        if g > 0:
            t = max(0, u-treo)
            m = mix(1.98, 1.0, ease(u, kho, sao_+.3))
            if u > treo:
                m = 1.0-.62*(1-exp(-t*3.2)*cos(t*9))
            y = mix(1520, 1130, ease(u, sao_-.2, treo-.1))
            r = .10*sin(u*3.4)*exp(-t*.3)*(u > treo-.3)
            with d.group(540, 640, r, anchor=(540, 640)):
                k = ease(u, sao_, treo-.2)
                d.line("D8C8CC", 7, (540, 640), (540, y-150), a=k)
                kieng(d, 540, y, 300*g, m, .35+.2*sin(u*.6), a=g)
            hoi(d, 880, 960, 1.3*pop(u, treo+.4), 1, KHOA)
