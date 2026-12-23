from ..chung import *


def khung2(img, add, u, D):
    la, con_, cho = at(2, "là một cái cân"), at(2, "Còn nhân"), at(2, "Chỗ này")
    vua = at(2, "vừa trở về")
    if con_-.1 <= u < vua+.9:
        anh(img, "h2.jpg", u, con_-1.1, vua+2, CGP, focus=(.62, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 720, .66, "2A1408")
        return
    with vector_layer(img) as d:
        bai(d, u)
        if u < con_:
            k = pop(u, la-.35)
            can(d, 540, mix(700, 1390, min(1, ease(u, la-.4, la))), u, .02+.05*exp(-max(0, u-la)*3)*sin(u*20)**2, a=ease(u, la-.4, la-.2))
        else:
            f = ease(u, vua+.9, cho+.6)
            v = .62*ease(u, cho, cho+1.0)+.05*exp(-max(0, u-cho-1)*2)*sin(u*12)*(u > cho+1)
            can(d, 540, 1410, u, v, 820, lun=16*ease(u, cho-.3, cho+.4))
            hai_cau(d, mix(1500, 540, f), 1290+16*ease(u, cho-.3, cho+.4)+8*abs(sin(u*7))*(1-f), 1.06, .03*sin(u*7)*(1-f), .5, u, .5*(1-f))
            e = ease(u, cho+.6, cho+1.2)
            arr(d, "FFFFFF", 13, (900, 1060), (900, 800), a=e)
