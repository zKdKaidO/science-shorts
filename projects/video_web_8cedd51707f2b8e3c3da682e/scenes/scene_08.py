from ..chung import *


def khung8(img, add, u, D):
    thao, gap, dat, cong_, dung, cap, giu = at(8, "Tháo thanh"), at(8, "nó lại gập"), at(8, "Đặt thanh"), at(8, "phải làm cong"), at(8, "Đứng dưới"), at(8, "những cặp"), at(8, "Đến đúng")
    g = ease(u, dung-.4, dung+.5)
    with vector_layer(img) as d:
        nen(d, u, 1610 if g < .5 else 1680)
        if g < 1:
            with d.group(0, 1300*g):
                q = 1.28*ease(u, gap-.1, gap+.8)*(1-ease(u, dat-.5, dat+.2))
                w = win(u, cong_-.2, dung, .3)
                cong = 34*w*(.7+.3*sin(u*6))
                G = khung4_(q)
                k = ease(u, thao, thao+.5)*(1-ease(u, dat-.1, dat+.35))
                ve_khung(d, G, None, cong)
                A, C = khung4_(0)[0], khung4_(0)[2]
                o = 330*k
                que(d, (A[0]-o*.5, A[1]-o*.9), (C[0]-o*.5, C[1]-o*.9), c=KHOA, w=38, a=1-.5*k, cong=cong*.5)
                for p in (G if k < .02 else ()):
                    chot(d, *p)
                if w > 0:
                    ngon_tay(d, G[3][0]-34, G[3][1], 0, .72, w)
        if g > 0:
            with d.group(0, -1000*(1-g)):
                f = ease(u, cap-.2, giu+.8)
                dai(d, u, y0=1160, s=128, f=1, khoa=max(.001, f), lac_=5*(1-ease(u, giu, giu+.8)))
                if u > giu:
                    glow(d, KHOA, 540, 1160, 620, .16*ease(u, giu, giu+.8))
