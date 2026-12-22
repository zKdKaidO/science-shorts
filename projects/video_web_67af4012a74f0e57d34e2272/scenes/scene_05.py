from ..chung import *


def dau_cheo(p, nguoc, x=520, y=1540, s=1.55):
    a, b = gap(p, nguoc)
    L = 150*s
    q1 = -pi/2-.62+1.24*a
    q2 = q1-.75+1.5*b
    return x+L*cos(q1)+L*cos(q2), y+L*sin(q1)+L*sin(q2)


def khung5(img, add, u, D):
    thay, goc, tren, gap_, mo_, ve, doi = at(5, "thay một"), at(5, "Mình tô"), at(5, "khớp trên"), at(5, "Gập khớp"), at(5, "sau đó mở"), at(5, "đầu mái chèo"), at(5, "Đổi thứ")
    ng = u >= doi
    if u < doi:
        p = np.interp(u, [gap_, mo_, ve+.6], [0, .5, 1.0]) if u < ve+.6 else (u-ve-.6)*.45
    else:
        p = (u-doi)*.40
    with vector_layer(img) as d:
        nen(d, u)
        de(d, 1540, 400)
        k = ease(u, thay-.1, thay+.9)
        if k < 1:
            P = smooth([(520, 1540), (440, 1380), (430, 1220), (520, 1080)], 8)
            d.line("0C0A20", 62, *P, a=1-k)
            d.line("BFEFA8", 44, *P, a=1-k)
        # vệt đầu chèo
        f = 1 if (u > ve+.6) else max(0, min(1, p))
        if u > gap_:
            n = int(72*(f if not ng else 1))
            V = [dau_cheo(i/72, ng) for i in range(n+1)]
            if len(V) > 2:
                d.line("0C0A20", 24, *V, a=.7)
                d.line("FFFFFF", 14, *V)
            for t in (.12, .37, .62, .87):
                if t < (f if not ng else 1):
                    A, B = dau_cheo(t-.02, ng), dau_cheo(t+.02, ng)
                    L = hypot(B[0]-A[0], B[1]-A[1]) or 1
                    ux, uy = (B[0]-A[0])/L, (B[1]-A[1])/L
                    d.shape(CHAM, (A[0]+44*ux, A[1]+44*uy), (A[0]-22*ux-30*uy, A[1]-22*uy+30*ux), (A[0]-22*ux+30*uy, A[1]-22*uy-30*ux))
        a, b = gap(p, ng) if u > gap_ else (0, 0)
        T = cheo(d, 520, 1540, 1.55, a, b, k)
        q1 = -pi/2-.62+1.24*a
        K = (520+150*1.55*cos(q1), 1540+150*1.55*sin(q1))
        pp = (p % 1)*4
        v_on = (int(pp) in (0, 2)) != ng
        for (x, y), c, t0, on_ in (((520, 1540), VANG, goc, v_on), (K, XANH, tren, not v_on)):
            e = win(u, t0, gap_-.1, .2) if u < gap_ else (1 if on_ else 0)
            ring(d, c, 13, x, y, 78+6*sin(u*8), a=e)
        if u > ve:
            cham(d, *T, 26)
