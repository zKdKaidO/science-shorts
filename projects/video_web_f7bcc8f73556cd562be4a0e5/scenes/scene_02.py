from ..chung import *


def khung2(img, add, u, D):
    nong, nguoi, dan, voi, thap = at(2, "một mảnh ghi nóng"), at(2, "một mảnh ghi nguội"), at(2, "bạn dán mảnh nào"), at(2, "Với nhóm"), at(2, "lại thấp hơn")
    g = ease(u, voi-.3, voi+.6)
    k1, k2 = pop(u, nong-.1), pop(u, nguoi-.1)
    q = .5+.5*sin((u-dan)*3) if dan < u < voi else 0
    A, B = (250, 1540-90*q), (830, 1540-90*(1-q)*(dan < u < voi))
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                hanh(d, 540, 1080, 270*ease(u, -.4, .5), u)
                giay(d, *A, "FFB48A", k1)
                giay(d, *B, "B8E0F0", k2)
        if g > 0:
            with d.group(1150*(1-g), 0):
                # gương lục giác
                for n, (cx, cy) in enumerate([(cos(pi/6+pi/3*i)*r, sin(pi/6+pi/3*i)*r) for r in (1.73, 3.46) for i in range(6)]+[(3*cos(pi/3*i), 3*sin(pi/3*i)) for i in range(6)]):
                    k = pop(u, voi+.05*n)
                    x, y = 330+cx*62, 1110+cy*62
                    H = lambda s: [(x+s*cos(pi/3*j), y+s*sin(pi/3*j)) for j in range(6)]
                    d.shape("12060A", *H(62*k))
                    d.shape(blend("F4C050", "FFE8A0", .5+.5*sin(u*1.5+n)), *H(55*k))
                d.line("12060A", 16, (330, 1110), (330, 870))
                d.line("12060A", 16, (330, 1110), (180, 1330))
                d.line("12060A", 16, (330, 1110), (480, 1330))
                d.oval("12060A", 330, 1110, 40)
                e = ease(u, voi+.3, thap+.4)
                thuoc(d, 800, 1560, 800, .04+.58*e)
                f = ease(u, thap-.2, thap+.4)
                dash(d, KEM, 10, (740, 840), (980, 840), a=e)
                d.line(VANG, 12, (740, 1560-760*.62), (980, 1560-760*.62), a=e)
                arr(d, LANH, 16, (930, 860), (930, 1070), f)
    if g < 1:
        dinh(img, A[0]-1150*g, A[1], "nóng quá", k1)
        dinh(img, B[0]-1150*g, B[1], "nguội quá", k2)
