from ..chung import *


def khung8(img, add, u, D):
    hang, thu = at(8, "Nhưng hàng")-.1, at(8, "Thật thú")-.1
    dh, thang = at(8, "chiếc đồng hồ"), at(8, "nếu con")
    if hang <= u < thu:
        anh(img, "ho1.jpg", u, hang-1, thu+1, PRINCE, focus=(.32, .5), zoom=(1.0, 1.12), pan=(40, 0))
        with vector_layer(img) as d:
            mo_tren(d, 640, .45, "061226")
        return
    A, B = (150, 1330), (900, 800)
    with vector_layer(img) as d:
        hai_do(d, u)
        if u < hang:
            P = lech(A, B, .22)
            t = .30+.35*u/hang
            d.line(CHI, 9, A, (B[0]+14, B[1]+8))
            d.oval(CHI, *A, 15)
            dao(d, *B, 1.12)
            dashp(d, "FFFFFF", 7, P, a=.85, f=t)
            x, y = on(P, t)
            x2, y2 = on(P, t+.02)
            chim(d, x, y, atan2(y2-y, x2-x), 1.0, u)
            return
        z = mix(1, 1.0, 0)
        g = ease(u, thang, dh-.4)
        q = -.62
        v = (u-thu)*60
        # sợi chỉ thẳng tắp chạy qua, chim thì trôi lệch dần khỏi nó
        c0 = (540, 1080)
        d.line("6A1F1A", 14, (c0[0]-900*cos(q), c0[1]-900*sin(q)+8), (c0[0]+900*cos(q), c0[1]+900*sin(q)+8), a=.3)
        d.line(CHI, 11, (c0[0]-900*cos(q), c0[1]-900*sin(q)), (c0[0]+900*cos(q), c0[1]+900*sin(q)))
        o = mix(20, 185, g)
        x, y = c0[0]-o*sin(q)*1, c0[1]+o*cos(q)
        for i in range(10):
            k = (i*90+v) % 900
            px, py = x-(k+120)*cos(q+.12), y-(k+120)*sin(q+.12)
            d.oval("FFFFFF", px, py, 7, a=.7*(1-k/900))
        chim(d, x, y, q+.14*g, 1.9, u*.8, vo=.7)
        k = ease(u, dh-.2, dh+.5)
        if k > 0:
            glow(d, NANG, x, y, 240*k, .75*k)
            dong_ho(d, x, y, 74*pop(u, dh-.2, .6), 7.5+.12*u)
