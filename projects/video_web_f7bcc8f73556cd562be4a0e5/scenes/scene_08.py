from ..chung import *


def khung8(img, add, u, D):
    bay, nong, nguoi, chinh, bao = at(8, "Bây giờ mình"), at(8, "Tấm nóng"), at(8, "Còn tấm nguội"), at(8, "Chính khoảng"), at(8, "có thể đang")
    g = ease(u, bay-.3, bay+.5)
    if u >= bao-.1:
        anh(img, "t2.jpg", u, bao-.5, D+1, TRANH, focus=(.5, .76), zoom=(1.12, 1.))
        return
    y1, y2 = 1580-780*.52, 1580-780*.95
    ym = (y1+y2)/2
    k1, k2 = ease(u, nong-.2, nong+.6), ease(u, nguoi-.2, nguoi+.6)
    A = mix2((560, 1640), (740, y1+130), k1)
    B = mix2((880, 1480), (740, ym), k2)
    B = (740, mix(1640, ym, k2))
    A = (740, mix(1460, y1+150, k1))
    ox = 1150*(1-g)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                hanh(d, 540, 1190, 290, u, ease(u, .2, bay-.5), .6)
        if g > 0:
            with d.group(ox, 0):
                f = ease(u, chinh-.1, chinh+.6)
                if f > 0:
                    glow(d, LANH, 330, ym, 330, .8*f)
                    d.rect(LANH, 330, y2, 110, y1-y2, a=.7*f)
                thuoc(d, 270, 1580, 800, .52)
                d.line(VANG, 14, (220, y1), (450, y1))
                dash(d, "FFFFFF", 14, (220, y2), (450, y2))
                giay(d, *A, "FFB48A", 1)
                giay(d, *B, "B8E0F0", 1)
    if g > .97:
        lab(img, "≈ 1.800 °C", 650, y1, 64, VANG, ease(u, bay+.5, bay+.8), black=True)
        lab(img, "gần 2.700 °C", 680, y2, 64, "FFFFFF", ease(u, bay+.5, bay+.8), black=True)
        dinh(img, A[0]+ox, A[1], "nóng quá", g)
        dinh(img, B[0]+ox, B[1], "nguội quá", g)
