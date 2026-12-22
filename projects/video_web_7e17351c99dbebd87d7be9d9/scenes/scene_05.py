from ..chung import *


def khung5(img, add, u, D):
    dot, voi, lien, thu, ngay = at(5, "đột ngột"), at(5, "Cái vòi"), at(5, "họ còn muốn"), at(5, "Bạn cứ thử"), at(5, "những nhánh")
    g = ease(u, lien-.3, lien+.5)
    with vector_layer(img) as d:
        ban_ve(d, u)
        if g < 1:
            with d.group(-1150*g, 150):
                A, K, B = (170, 1640), (540, 830), (910, 1640)
                f = ease(u, -.6, dot+.7)
                Z = [mix2(A, K, i/20) for i in range(21)]+[mix2(K, B, i/20) for i in range(1, 21)]
                R = smooth([A, (330, 1290), (455, 1050), (540, 975), (625, 1050), (750, 1290), B], 10)
                h = ease(u, voi, lien-.4)
                if h > 0:
                    Q = part(R, h)
                    d.line(tone(VUA, -.6), 128, *Q)
                    d.line(VUA, 112, *Q)
                    d.line(tone(VUA, .4), 8, *[(x-30, y) for x, y in Q], a=.5)
                    d.shape("FF6A4A", (468, 988), K, (612, 988), (540, 912), a=.55*ease(u, voi+1.5, voi+2.2))
                d.line("BFE0FF", 9, *Z, a=.40*(1-h))
                d.line("FFFFFF", 12, *part(Z, f))
                if h <= 0:
                    d.oval("FFFFFF", *on(Z, f), 22)
                    ring(d, CAM, 11, *K, 74, a=ease(u, dot-.1, dot+.3))
                else:
                    x, y = on(R, h)
                    but(d, x, y+10, 0, .72, 1, nho=2.35)
        if g > 0:
            with d.group(1150*(1-g), 0):
                ke(d)
                cau(d, 12, "BFE0FF", .45, vien=False)
                # bút đi liền một nét rồi mắc ở nhánh cụt
                W = [(980, 985), (890, 985), (818, 1238), (745, 985), (640, 985), (678, 1139), (540, 1105), (540, 985), (440, 985), (402, 1139), (262, 1238), (335, 985)]
                f = ease(u, lien+.4, ngay+.1)
                V = []
                for p, q in zip(W, W[1:]):
                    V += [mix2(p, q, i/8) for i in range(8)]
                V.append(W[-1])
                Q = part(V, max(.01, f))
                d.line(tone(VUA, -.6), 38, *Q)
                d.line(VUA, 28, *Q)
                x, y = Q[-1]
                e = ease(u, ngay, ngay+.3)
                j = 8*sin(u*28)*e
                but(d, x+j, y, .30, .72)
                for P in (((335, 985), (190, 985)), ((190, 985), (262, 1238)), ((262, 1238), (150, 1370))):
                    dash(d, "FF6A4A", 14, *P, a=e*(.6+.4*sin(u*7)))
                ring(d, "FF6A4A", 13, x, y, 70+8*sin(u*7), a=e)
