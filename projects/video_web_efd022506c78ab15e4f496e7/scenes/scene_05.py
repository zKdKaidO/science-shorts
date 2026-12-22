from ..chung import *


def khung5(img, add, u, D):
    tay, xa, sang, vua, tai = at(5, "có con bay"), at(5, "xa tới"), at(5, "Sáng hôm"), at(5, "Mặt Trời vừa lên"), at(5, "tại hòn đảo")
    T, F = ban_do(-5.6, 51.7), ban_do(-19.6, 53.4)
    # vạch bình minh: tới đảo trước, tới chỗ kiếm ăn đúng lúc đọc "vừa lên"
    vx = np.interp(u, [0, sang-.3, sang+.7, vua+.3, D], [1500, 1300, T[0]+60, F[0]-10, F[0]-150])
    with vector_layer(img) as d:
        hai_do(d, u)
        for P, c in ((IRE, "E3C27E"), (ANH_, "EBCF90"), (PHAP, "D9B878")):
            Q = [ban_do(*p) for p in P]
            d.line("BFEFEA", 16, *Q, Q[0], a=.25)
            d.shape("FFE9B0/"+c+"/B58B4E", *Q)
            d.line("8A6636", 4, *Q, Q[0], a=.7)
        # đêm ở phía tây vạch sáng
        w = 260
        sl = 120
        d.shape("071530", (-900, 0), (vx-w/2+sl, 0), (vx-w/2-sl, 1920), (-900, 1920), a=.66)
        for i in range(14):
            x0 = vx-w/2+w*i/14
            d.shape("071530", (x0+sl, 0), (x0+w/14+1+sl, 0), (x0+w/14+1-sl, 1920), (x0-sl, 1920), a=.66*(1-(i+.5)/14))
        glow(d, NANG, vx+60, 1130, 330, .42)
        d.line(NANG, 7, (vx+sl, 0), (vx-sl, 1920), a=.8)
        dao(d, *T, .34, to=False)
        k = .5+.5*sin(u*3)
        ring(d, CHI, 7, *T, 46+8*k)
        t = ease(u, tay-.2, xa+1.2)
        P = lech(T, F, -.10)
        dashp(d, "FFFFFF", 6, P, a=.85, f=t)
        x, y = on(P, t)
        chim(d, x, y, pi+.1 if t < 1 else pi+.1, .55, u)
        if u > xa:
            yy = 1395
            f = ease(u, xa, xa+.8)
            d.line("FFFFFF", 8, (T[0], yy), (mix(T[0], F[0], f), yy), a=1)
            d.line("FFFFFF", 8, (T[0], yy-24), (T[0], yy+24))
            d.line("FFFFFF", 8, (mix(T[0], F[0], f), yy-24), (mix(T[0], F[0], f), yy+24))
        m = ease(u, tai, tai+1.2)
        if m > 0:
            mat_troi(d, T[0]+20, mix(T[1]-60, T[1]-210, m), 40, m, u)
        v = ease(u, vua-.1, vua+.5)
        if v > 0:
            X, Y = F[0]+20, F[1]-120
            d.shape("FFF6CF/FFB23E", *arc(X, Y, 46, pi, tau, n=30), a=v)
            d.line("FFFFFF", 8, (X-80, Y+4), (X+80, Y+4), a=v)
            for i in range(5):
                q = pi+pi*(i+.5)/5
                d.line("FFE7A0", 7, (X+62*cos(q), Y+62*sin(q)), (X+84*cos(q), Y+84*sin(q)), a=v)
    lab(img, "≈ 1.000 km", 460, 1460, 54, a=ease(u, xa+.3, xa+.8), black=True)
