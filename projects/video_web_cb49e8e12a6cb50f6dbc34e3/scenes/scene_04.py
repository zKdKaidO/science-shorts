from ..chung import *


def khung4(img, add, u, D):
    tam, lon, chua, cham_, nhin, xuyen, giao = at(4, "giữ tâm"), at(4, "Bây giờ cho"), at(4, "Lúc đầu"), at(4, "đúng một điểm"), at(4, "Bạn nhìn"), at(4, "đi xuyên qua"), at(4, "vết giao")
    C, YK = (540, 1420), 1020
    R0 = YK*-1+C[1]
    e = pop(u, .3)
    R = 120*e
    R = mix(R, 400, ease(u, lon, cham_+.1)) if u > lon else R
    R = mix(R, 520, ease(u, xuyen-.2, giao+.5)) if u > xuyen-.2 else R
    r = sqrt(max(0, R*R-R0*R0))
    ngh = .27
    with vector_layer(img) as d:
        nen(d, u)
        shade(d, 540, 1840, 330, 30, .35)
        K = [(540-470, YK+130), (540+330, YK+130), (540+470, YK-130), (540-330, YK-130)]
        # bóng phía dưới kính
        glow(d, TIM, *C, R*1.25, .35)
        d.oval("A8B8FF", *C, R, a=.22)
        ring(d, "D8E0FF", 9, *C, R, a=.9)
        for k in (.35, .7):
            ring(d, "D8E0FF", 4, C[0], C[1], R, R*k*.4, a=.35)
        d.oval("FFFFFF", C[0]-R*.42, C[1]-R*.45, R*.13, R*.08, a=.7)
        # kính
        d.shape("5AB8F0", *K, a=.36)
        d.line("C8ECFF", 9, *K, K[0], a=.95)
        d.shape("3A7AB8", K[0], K[1], (K[1][0], K[1][1]+20), (K[0][0], K[0][1]+20), a=.9)
        d.shape("2A5A90", K[1], K[2], (K[2][0], K[2][1]+20), (K[1][0], K[1][1]+20), a=.9)
        d.line("FFFFFF", 9, (300, YK+70), (400, YK-70), a=.35)
        # chỏm bóng nhô qua kính
        if r > 6:
            b0 = asin(R0/R)
            P = [(C[0]+R*cos(b), C[1]-R*sin(b)) for b in [b0+(pi-2*b0)*j/30 for j in range(31)]]
            d.shape("C8D0FF", *P, a=.30)
            d.line("F0F2FF", 9, *P)
        cham(d, *C, u, ease(u, tam-.2, tam+.2), .9)
        if u > tam:
            dash(d, NGOC, 6, C, (C[0], YK), a=win(u, tam, cham_, .4)*.8)
        t = win(u, cham_-.05, xuyen-.1, .15)
        if t > 0:
            glow(d, "FFFFFF", 540, YK, 130, .9*t)
            d.oval("FFFFFF", 540, YK, 16, a=t)
            ring(d, NGOC, 9, 540, YK, 50+8*sin(u*7), 24, a=t)
        # mũi tên nhìn từ trên xuống
        t = win(u, nhin, giao, .3)
        if t > 0:
            arr(d, NGOC, 18, (900, 720), (900, 880), 1, t)
        k = pop(u, giao)
        if k > 0:
            with d.group(540, YK, 0, k):
                d.oval("060A1E", 0, 0, 84)
                P = arc(0, -20, 34, -pi, .62, n=20)+[(8, 34), (0, 54)]
                d.line(NGOC, 20, *P)
                d.oval(NGOC, 0, 76, 13)
