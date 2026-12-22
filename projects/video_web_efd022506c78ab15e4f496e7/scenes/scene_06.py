from ..chung import *


def khung6(img, add, u, D):
    nhanh, lien, chenh, cach, ban, xoay = at(6, "bay thật"), at(6, "nó liên tục"), at(6, "Độ chênh"), at(6, "Với cách"), at(6, "Trên bản đồ"), at(6, "xoay theo")
    d1 = ease(u, lien-.4, chenh+1.0)
    gio_chim = 8+.22*u
    gio_nang = gio_chim+d1
    B = (930, 1120)
    A = (250, 1390)
    with vector_layer(img) as d:
        hai_do(d, u*(1+1.5*win(u, nhanh, cach)))
        # vệt gió ngược khi bay nhanh
        w = win(u, nhanh, cach, .5)
        for i in range(9):
            x = 1300-((u*900+i*310) % 1700)
            y = 1080+58*i
            d.line("FFFFFF", 5, (x, y), (x+150, y), a=.30*w)
        dao(d, *B, .85)
        dong_ho(d, 300, 800, 165, gio_chim, vien="FF9C86")
        dong_ho(d, 780, 800, 165, gio_nang, vien="FFD76A")
        # biểu tượng gắn với từng đồng hồ
        chim(d, 135, 660, -.5, .36, u)
        mat_troi(d, 950, 650, 34, 1, u)
        k = ease(u, chenh, chenh+.8)
        if k > 0:
            a0 = gio_nang % 1*tau-pi/2
            h1, h2 = gio_chim/12*tau-pi/2, gio_nang/12*tau-pi/2
            d.shape(NANG, (780, 800), *arc(780, 800, 96, h1, h2), a=.55*k)
        q0 = atan2(B[1]-A[1], B[0]-A[0])
        g = ease(u, xoay-1.0, xoay+1.0)
        q = q0+.36*g
        f = ease(u, ban-.4, ban+.5)
        L = 560
        arr(d, CHI, 15, (A[0]+110*cos(q0), A[1]+110*sin(q0)), (A[0]+L*cos(q0), A[1]+L*sin(q0)), f=max(.0, ease(u, cach, cach+.8)))
        if f > 0:
            d.shape(NANG, A, *arc(*A, 400, q0, q0+.36*g+.001), a=.30*f)
            arr(d, NANG, 15, (A[0]+110*cos(q), A[1]+110*sin(q)), (A[0]+L*cos(q), A[1]+L*sin(q)), f=f)
            carr(d, "FFFFFF", 12, *A, 455, q0+.02, q0+.36, f=g)
        chim(d, *A, q, .9, u, vo=1.4)
    lab(img, "≈ 1 giờ", 540, 1000, 58, NANG, k, black=True)
