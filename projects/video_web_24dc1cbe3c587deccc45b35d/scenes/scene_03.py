from ..chung import *


def khung3(img, add, u, D):
    mo_, ra, lui, nen_, vay, loa = at(3, "bạn nhìn"), at(3, "Màng đi"), at(3, "Màng lùi"), at(3, "Những lần"), at(3, "Vậy nếu"), at(3, "ta có thêm")
    if u < mo_-.6:
        anh(img, "loa.jpg", u, -1, mo_+1, JAC, focus=(.5, .5), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 720, .78, "13221F")
        return
    w = 2.6
    h = ease(u, vay-.2, vay+1.0)
    with vector_layer(img) as d:
        phong(d, u, 0)
        X0, Y = 300, 1190
        dx = 34*sin(u*w)
        # chấm khí: lắc quanh chỗ cũ, đợt nén chạy sang phải
        k = 2*pi/300
        for j in range(17):
            for i in range(26):
                x0 = X0+40+26*i+13*(j % 2)
                y = 820+46*j
                tr = 26*sin(u*w-k*(x0-X0))*exp(-(x0-X0)/1500)
                nen2 = -cos(u*w-k*(x0-X0))
                d.oval(blend("5A8A7A", SONG, .5-.5*nen2), x0+tr, y, 8, a=.9*(1-.5*abs(j-8)/9))
        if h < 1:
            a = 1-h
            x = X0+dx
            d.shape("0A0E0E", (60, Y-120), (150, Y-120), (150, Y+120), (60, Y+120), a=a)
            d.shape("8A9298/5A6268", (68, Y-112), (142, Y-112), (142, Y+112), (68, Y+112), a=a)
            d.line("0A0E0E", 26, (150, Y-60), (X0-20, Y-330), a=a)
            d.line("0A0E0E", 26, (150, Y+60), (X0-20, Y+330), a=a)
            d.shape("0A0E0E", (150+dx*.8, Y-52), (x+8, Y-312), (x+24, Y-312), (x-60, Y), (x+24, Y+312), (x+8, Y+312), (150+dx*.8, Y+52), a=a)
            d.shape("D8C8A8/A89470", (158+dx*.8, Y-44), (x+6, Y-296), (x-66, Y), (x+6, Y+296), (158+dx*.8, Y+44), a=a)
            for g in (-1, 1):
                d.line("3A4A48", 18, *arc(x*.5+(X0-10)*.5, Y+g*318, 22, pi, tau), a=a)
        if h > 0:
            P = [(X0-20+64*sin(pi*i/30)*sin(u*w), mix(760, 1640, i/30)) for i in range(31)]
            d.line("0E1A18", 52, *P, a=.6*h)
            d.line(LUA, 38, *P, a=h)
            d.line("FFF0E0", 7, *[(x-10, y) for x, y in P], a=.8*h)
        e1, e2 = win(u, ra, lui, .25), win(u, lui, nen_, .25)
        arr(d, "FFFFFF", 20, (X0+60, Y+430), (X0+240, Y+430), a=e1*(1-h))
        arr(d, "FFFFFF", 20, (X0+240, Y+430), (X0+60, Y+430), a=e2*(1-h))
        tai_nghe(d, 975, Y, .95, ease(u, nen_-.3, nen_+.3))
