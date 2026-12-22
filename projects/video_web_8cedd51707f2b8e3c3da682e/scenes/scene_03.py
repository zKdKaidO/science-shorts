from ..chung import *


def khung3(img, add, u, D):
    noi, goc, day, thoi, ly = at(3, "nối thành"), at(3, "Ở mỗi góc"), at(3, "đẩy cạnh"), at(3, "biến thành"), at(3, "góc giữa")
    q = .62*ease(u, day, day+1.3)-.30*win(u, day+2.2, thoi-.2, .8)+.10*sin((u-ly)*2)*ease(u, ly, ly+.5)
    G = khung4_(q)
    with vector_layer(img) as d:
        nen(d, u, 1610)
        f = ease(u, .2, noi+.5)
        if f < 1:
            for i, (p, r) in enumerate((((540, 1560), 0), ((800, 1300), pi/2), ((540, 1040), 0), ((280, 1300), pi/2))):
                X, Y = mix((300, 780, 380, 700)[i], p[0], f), mix((1500, 1420, 900, 1180)[i], p[1], f)
                R = mix((.5, -.4, -.3, .6)[i], r, f)
                que(d, (X-260*cos(R), Y-260*sin(R)), (X+260*cos(R), Y+260*sin(R)))
        else:
            ve_khung(d, G)
        e = win(u, goc-.1, day, .3)
        for p in G:
            ring(d, KHOA, 10, *p, 52+7*sin(u*5), a=e)
        k = win(u, day-.6, thoi+.6, .4)
        if k > 0 and f >= 1:
            ngon_tay(d, G[3][0]-34-260*(1-k), G[3][1], 0, .72, k)
        e = ease(u, ly-.2, ly+.4)
        if e > 0:
            A = G[0]
            d.shape(KHOA, A, *arc(*A, 150, 0, -pi/2+q), a=.35*e)
            carr(d, KHOA, 13, *A, 175, -pi/2+q, -.12, a=e)
            B = G[2]
            d.shape(KHOA, B, *arc(*B, 120, pi, pi/2+q), a=.35*e)
