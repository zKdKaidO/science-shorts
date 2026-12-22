from ..chung import *


def long_(d, x, y, s, p, a=1.):
    """Một lông chuyển: p 0..0.4 quạt vươn thẳng, 0.4..1 thu về cong sát thân. Trả về đầu lông."""
    p = p % 1
    if p < .4:
        q = ease(p, 0, .4)
        g0, cong = mix(-2.35, -.85, q), 0.10*sin(pi*q)
    else:
        q = ease(p, .4, 1)
        g0, cong = mix(-.85, -2.35, q), 1.75*sin(pi*min(1, q*1.05))**.8
    P = [(x, y)]
    n = 16
    L = 430*s
    for i in range(n):
        t = (i+1)/n
        h = g0+cong*t*1.25-.10*cong
        P.append((P[-1][0]+L/n*cos(h), min(y-14*s, P[-1][1]+L/n*sin(h)) if i > 1 else P[-1][1]+L/n*sin(h)))
    d.line("0C0A20", 44*s, *P, a=a)
    d.line("BFEFA8", 30*s, *P, a=a)
    d.line("F0FFE0", 7*s, *[(px-7*s, py) for px, py in P], a=.8*a)
    d.oval("BFEFA8", *P[-1], 15*s, a=a)
    return P[-1]


def vet_long():
    class R:
        def __getattr__(self, k):
            return lambda *a, **k: None
    return tuple(long_(R(), 540, 1500, 1., i/60) for i in range(61))


def khung4(img, add, u, D):
    tren, mot, quat, thu, cung, dong = at(4, "Trên người"), at(4, "Bạn nhìn"), at(4, "Lúc quạt"), at(4, "Khi thu"), at(4, "Cùng trở"), at(4, "Dòng nước")
    if u < tren-.05:
        anh(img, "t1.jpg", u, -1, tren+1, PIC, focus=(.62, .5), zoom=(1.0, 1.10))
    elif u < mot-.05:
        anh(img, "t2.jpg", u, tren-1.05, mot+1, FAI, focus=(.45, .5), zoom=(1.0, 1.12))
    if u < mot-.05:
        with vector_layer(img) as d:
            mo_tren(d, 720, .72, "14122E")
        return
    # pha chạy theo lời: quạt, thu, rồi lặp
    if u < cung:
        p = np.interp(u, [mot, quat, thu-.3, thu+.2, cung-.2], [0, 0, .4, .4, 1])
    else:
        p = (u-cung)*.38
    V = vet_long()
    with vector_layer(img) as d:
        nen(d, u)
        d.shape("2A5A3A/1E4430", *smooth([(-60, 1560), (200, 1506), (540, 1496), (880, 1506), (1140, 1560)], 8), (1140, 1940), (-60, 1940))
        d.line("8AD090", 12, *smooth([(-60, 1560), (200, 1506), (540, 1496), (880, 1506), (1140, 1560)], 8))
        for i in range(10):
            d.oval("4A9A60", 60+110*i, 1640+90*(i % 3), 30, a=.5)
        m = int(60*min(1, p if u < cung else 1))
        for i in range(m):
            d.line(CHAM if i < 24 else XANH, 11, V[i], V[i+1], a=.85)
        if m > 14:
            i = 13
            arr(d, CHAM, 11, V[i-3], V[i+2], head=46)
        if m > 46:
            arr(d, XANH, 11, V[42], V[47], head=46)
        long_(d, 540, 1500, 1., p)
        e = ease(u, dong-.1, dong+.5)
        if e > 0:
            for i in range(4):
                t = (u*.42+i/4) % 1
                x = mix(60, 880, t)
                arr(d, "FFFFFF", 14, (x, 860+44*(i % 2)), (x+120, 860+44*(i % 2)), a=e*sin(pi*t))
