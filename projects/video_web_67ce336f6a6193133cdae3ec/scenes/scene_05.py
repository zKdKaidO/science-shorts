from ..chung import *


CO, SI = cos(.62), sin(.62)


def chieu(p):
    """Hình chiếu xiên của mô hình bìa: x sang phải, y ra xa, z lên."""
    x, y, z = p
    return (560+250*(x*.94+y*.42), 1500-250*(z*.92+y*.40-x*.10))


def xoay(p, t):
    x, y, z = p
    return (x*cos(t)-y*sin(t), x*sin(t)+y*cos(t), z)


def khung5(img, add, u, D):
    tia, duong, tuong, nguoc, xo, giu, khac, bia_, luong = at(5, "Một tia"), at(5, "gặp mặt đường"), at(5, "gặp tường"), at(5, "có thể quay ngược"), at(5, "Xoay cả"), at(5, "giữ nguyên"), at(5, "đường trở về"), at(5, "Các tấm"), at(5, "thế mà")
    t = .60*ease(u, xo, giu+.4)
    with vector_layer(img) as d:
        nen(d, u)
        shade(d, 560, 1640, 430, 70, .4)
        k0, k1 = ease(u, .1, .7), ease(u, .6, 1.4)
        q = lambda x, y, z: chieu(xoay((x, y, z), t))
        # vỉa hè nằm, tường dựng ở mép phải: mặt tường quay về bên trái
        S = [q(-1.25, -.95, 0), q(.5, -.95, 0), q(.5, .95, 0), q(-1.25, .95, 0)]
        W = [q(.5, -.95, 0), q(.5, .95, 0), q(.5, .95, 1.35*k1), q(.5, -.95, 1.35*k1)]
        d.shape("0A0820", *[(x, y+16) for x, y in S], a=k0)
        d.shape("E6D6B4", *S, a=k0)
        for i in range(1, 6):
            x = -1.25+1.75*i/6
            d.line("B8A47E", 4, q(x, -.95, 0), q(x, .95, 0), a=k0)
        if k1 > 0:
            d.shape("FFF2D8/D8BE94", *W)
            for i in range(4):
                for j in range(2):
                    y, z = -.72+.42*i, .32+.52*j
                    if z+.26 < 1.35*k1:
                        d.shape("8A7AA8", q(.5, y, z), q(.5, y+.2, z), q(.5, y+.2, z+.28), q(.5, y, z+.28))
            d.line("0A0820", 6, *W, W[0])
        # tia: hướng tới cố định, phản xạ trên sàn rồi trên tường đã xoay
        a = .80
        dx, dz = cos(a), -sin(a)
        n = (cos(t), sin(t), 0)
        P1 = (-.05, 0., 0.)
        P0 = (P1[0]-2.0*dx, 0., 2.0*sin(a))
        s = (.5-(P1[0]*n[0]+P1[1]*n[1]))/(dx*n[0])
        P2 = (P1[0]+s*dx, P1[1], s*sin(a))
        v = (dx, 0., sin(a))
        c = 2*(v[0]*n[0])
        r = (v[0]-c*n[0], v[1]-c*n[1], v[2])
        P3 = tuple(P2[i]+2.0*r[i] for i in range(3))
        # sau tường, sóng đi lên về phía nguồn (song song tia tới)
        A, B, C_, E = map(chieu, (P0, P1, P2, P3))
        f1, f2, f3 = ease(u, tia, duong+.1), ease(u, duong+.1, tuong+.1), ease(u, nguoc-.2, nguoc+.8)
        lac = ease(u, xo+.2, giu+.4)
        for w, al in ((40, .22), (13, 1)):
            if f1 > 0:
                d.line("FFFFFF", w, A, mix2(A, B, f1), a=al)
            if f2 > 0:
                d.line("FFFFFF", w, B, mix2(B, C_, f2), a=al)
        if f3 > 0:
            col = blend(HONG, LA, lac)
            d.line(col, 40, C_, mix2(C_, E, f3), a=.22)
            arr(d, col, 15, C_, E, f3)
        if f3 >= 1:
            w = (u*.9) % 1
            g3 = w*3
            seg = [(A, B), (B, C_), (C_, E)][min(2, int(g3))]
            d.oval(KEM, *mix2(*seg, g3 % 1), 18)
        # nguồn phát
        X, Y = A
        d.oval("0A0820", X-8, Y-16, 62)
        d.oval("FFD98A/C89448", X-8, Y-16, 52)
        d.oval("0A0820", X-8, Y-16, 22+4*sin(u*7))
        # cột tín hiệu nhận về
        e = ease(u, nguoc+.5, nguoc+1)
        if e > 0:
            H = 420
            m = mix(.92, .24, lac)+.02*sin(u*8)
            rrect(d, "0A0820", 926, 760, 84, H+16, 24, a=e)
            rrect(d, blend(HONG, LA, lac), 938, 768+H-H*m, 60, H*m, 18, a=e)
            ring(d, "FFFFFF", 9, 968, 768+H-H*m, 58, 22, a=win(u, luong, D+1, .3))
        q_ = win(u, bia_, luong, .3)
        for p in (q(-.5, -.95, 0), q(.5, 0, 1.35)):
            ring(d, KEM, 10, *p, 54+6*sin(u*6), a=q_)
        carr(d, KEM, 14, 560, 1640, 330, .5, 1.5, a=win(u, xo, khac+.3, .3), ry=70)
