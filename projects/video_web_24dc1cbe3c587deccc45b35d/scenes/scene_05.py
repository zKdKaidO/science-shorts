from ..chung import *


def khung5(img, add, u, D):
    nhich, duong, luc, chang, bat_, moi = at(5, "nhích micro"), at(5, "Đường từ đàn"), at(5, "Lúc này"), at(5, "chẳng còn"), at(5, "Bạn bắt"), at(5, "mời cả")
    A, B = (270, 800), (810, 800)
    M0, M1 = (540, 1230), (850, 1330)
    lam_ = 150.
    t = ease(u, nhich, nhich+1.1)*(1-ease(u, bat_-.2, bat_+.8))
    M = mix2(M0, M1, t)
    with vector_layer(img) as d:
        phong(d, u, 0)
        d.rect("1E332D", 30, 700, 1020, 1060)
        d.line("7A624A", 12, (30, 700), (1050, 700), (1050, 1760), (30, 1760), (30, 700))
        g = ease(u, bat_, bat_+1)
        if g > 0:
            # trường giao thoa hai nguồn ngược pha quanh chiếc ghế
            n = 0
            for j in range(26):
                for i in range(25):
                    x, y = 52+41*i, 722+41*j
                    ra, rb = hypot(x-A[0], y-A[1]), hypot(x-B[0], y-B[1])
                    rm = hypot(M0[0]-A[0], M0[1]-A[1])-hypot(M0[0]-B[0], M0[1]-B[1])
                    b = abs(sin(pi*((ra-rb)-rm)/lam_/1.0))
                    xa = hypot(x-M0[0], (y-M0[1]))
                    b = mix(b, 1, min(1, xa/420)) if xa > 110 else b*.8
                    d.rect(SONG, x-20.5, y-20.5, 41, 41, a=.42*b*g*(.75+.25*sin(u*6-ra*.04)))
        for (x, y), c in ((A, SONG), (B, LUA)):
            for q in range(8):
                r = ((u*230) % lam_)+q*lam_
                if 40 < r < 1000:
                    d.line(c, 9, *arc(x, y, r, .12, pi-.12), a=.75*(1-r/1000)*(1-.75*g))
        dan(d, A[0], A[1]-10, .42, .5+.5*sin(u*9))
        with d.group(B[0], B[1]-10, pi/2):
            d.line("8A3A58", 40, (0, -110), (12*sin(u*9), 0), (0, 110))
            d.line(LUA, 28, (0, -110), (12*sin(u*9), 0), (0, 110))
        e = win(u, duong-.2, bat_, .3)
        if e > 0:
            d.line("FFFFFF", 9, (A[0], A[1]+70), M, a=e)
            d.line("FFFFFF", 9, (B[0], B[1]+20), M, a=e)
            for (x, y), c in ((A, SONG), (B, LUA)):
                L = hypot(M[0]-x, M[1]-y)
                k = 0
                while k*lam_ < L:
                    r = ((u*230) % lam_)+k*lam_
                    if r < L:
                        p = mix2((x, y), M, r/L)
                        d.oval("0E1A18", *p, 23, a=e)
                        d.oval(c, *p, 18, a=e)
                    k += 1
        if g > 0:
            for i, (x, y) in enumerate(((200, 1150), (880, 1130), (230, 1560), (540, 1620), (870, 1540))):
                k = pop(u, moi-.2+.12*i)
                ghe(d, x, y, .62*k, 1, "9AA8A0")
            ghe(d, M0[0]-6, M0[1]+40, .72*g)
            ring(d, "FFFFFF", 12, *M0, 128, a=g)
        else:
            pass
        micro(d, M[0], M[1], .72*(1-.35*g))
        if t > .9:
            ring(d, "FF7A5A", 11, *M, 92+8*sin(u*8), a=win(u, chang-.2, bat_, .3))
