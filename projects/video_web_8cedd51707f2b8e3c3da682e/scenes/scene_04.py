from ..chung import *


def khung4(img, add, u, D):
    them, bay, day, nghieng_, dai_, chan, bi = at(4, "đúng một thanh"), at(4, "Bây giờ"), at(4, "đẩy lại"), at(4, "Để hình"), at(4, "phải dài"), at(4, "Các chốt"), at(4, "đã bị")
    rung_ = .010*sin(u*30)*win(u, day, nghieng_+.2, .2)
    G = khung4_(rung_)
    with vector_layer(img) as d:
        nen(d, u, 1610)
        e = win(u, nghieng_-.1, chan+.3, .4)
        if e > 0:
            t = .5-.5*cos((u-nghieng_)*1.6)
            H = khung4_(.62*t)
            for p, q in zip(H, H[1:]+H[:1]):
                d.line("F2D8A8", 30, p, q, a=.30*e)
            # đường chéo của hình đổ, dài hơn thanh thật
            d.line("FF8A7A", 12, H[0], H[2], a=e)
            L0 = hypot(G[2][0]-G[0][0], G[2][1]-G[0][1])
            L1 = hypot(H[2][0]-H[0][0], H[2][1]-H[0][1])
            f = L0/L1
            P = mix2(H[0], H[2], f)
            d.line("FF8A7A", 36, P, H[2], a=.9*e)
        k = ease(u, them-.5, them+.35)
        A, C = G[0], G[2]
        off = 260*(1-k)
        ve_khung(d, G)
        if k > 0:
            que(d, (A[0]-off, A[1]-off-0), (C[0]-off, C[1]-off), c=KHOA, w=38, a=k)
            for p in (A, C):
                chot(d, *p, a=1)
        w = win(u, day-.5, nghieng_+.3, .35)
        if w > 0:
            ngon_tay(d, G[3][0]-34-260*(1-w), G[3][1], 0, .72, w)
        w = win(u, chan, bi, .3)
        for i, p in enumerate(G):
            carr(d, "FFFFFF", 10, *p, 62, u*1.5, u*1.5+4.2, a=w)
        w = ease(u, bi-.1, bi+.3)
        if w > 0:
            glow(d, KHOA, 540, 1300, 420, .30*w)
            d.line(KHOA, 16, A, C, a=w*(.6+.4*sin(u*6)))
