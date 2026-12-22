from ..chung import *


def khung3(img, add, u, D):
    day, vat, dai, tu, mang, muon = at(3, "Đây là"), at(3, "Vắt qua"), at(3, "ba mươi chín"), at(3, "Từ đó"), at(3, "những mảng màu"), at(3, "Muốn đọc")
    anh(img, "ho.jpg", u, -1, D+1, JPL, zoom=(1., 1.))
    s = lambda x, y: ((x-1290)*1080/425, y*1920/756)
    HO = smooth([s(*p) for p in ((1405, 138), (1520, 152), (1620, 215), (1715, 248), (1700, 400), (1610, 470), (1480, 497), (1380, 478), (1292, 470), (1292, 320), (1340, 240), (1405, 138))], 8)
    HO = [q for q in HO if q[1] > 660]
    A, B = s(1507, 262), s(1495, 494)
    with vector_layer(img) as d:
        mo(d, 760, .72)
        e = win(u, day-.1, tu, .4)
        if e > 0:
            d.line("FFFFFF", 11, *part(HO, ease(u, day-.1, day+1.3)), a=.8*e)
        f = ease(u, vat, vat+1.5)
        if f > 0:
            q = mix2(A, B, f)
            d.line("0C0A26", 26, A, q, a=.6)
            d.line(KEM, 13, A, q)
            d.oval(KEM, *A, 17)
            if f > .98:
                d.oval(KEM, *B, 17)
        f = ease(u, tu, tu+1)
        if f > 0:
            arr(d, HONG, 18, (B[0], B[1]+30), (560, 1500), f)
            r = mix(120, 240, ease(u, mang-.3, mang+.6))
            ring(d, HONG, 13, 560, 1530, r*1.5, r*.8, a=ease(u, tu+.8, tu+1.2))
        q = ease(u, muon, muon+.8)
        if q > 0:
            d.rect("0C0A26", 0, 620, 1080, 1300, a=.45*q)
            for i in range(3):
                t = (u*.6+i/3) % 1
                P = [(mix(60, x, t), mix(700, y, t)) for x, y in ((330, 1640), (560, 1520), (760, 1380))]
                d.line("FFFFFF", 12, *smooth(P, 8), a=q*(1-t)*.9)
    lab(img, "≈ 39 km", 730, 830, 70, KEM, win(u, dai-.1, tu+.2), black=True)
