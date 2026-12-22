from ..chung import *


def khung1(img, add, u, D):
    tac, bay, nhin, cua = at(1, "có một tác"), at(1, "dài chừng"), at(1, "Nhìn từ"), at(1, "mang nó")
    if u < tac-.1:
        anh(img, "bos.jpg", u, -1, tac+1, PAC, focus=(.62, .4), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 720, .72, "24101E")
        return
    with vector_layer(img) as d:
        nen(d, u, 1660)
        for x in (90, 990):
            d.rect("5A2A3C/3A1A2A", x-52, 640, 104, 1020)
            d.rect("8A4A5A", x-52, 640, 10, 1020, a=.6)
        d.rect("3A1826", 0, 620, 1080, 26)
        dai(d, u, f=ease(u, tac-.1, tac+1.4), lac_=4)
        k = ease(u, bay-.1, bay+.8)*(1-ease(u, cua+.6, cua+1))
        if k > 0:
            y = 1300
            d.line("FFFFFF", 9, (60, y), (mix(60, 1020, k), y), a=k)
            d.line("FFFFFF", 9, (60, y-26), (60, y+26), a=k)
            d.line("FFFFFF", 9, (mix(60, 1020, k), y-26), (mix(60, 1020, k), y+26), a=k)
        # khung cửa, cùng thước với dải nhôm: rộng khoảng 1 m trên 7 m
        e = ease(u, cua-.2, cua+.4)
        if e > 0:
            w, h = 140, 294
            rrect(d, "2A141C", 540-w/2-20, 1662-h-20, w+40, h+20, 8, a=e)
            d.rect("F2D8A8/C8A06A", 540-w/2-12, 1662-h-12, w+24, h+12, a=e)
            d.rect("2A141C", 540-w/2, 1662-h, w, h, a=e)
            j = 5*sin(u*20)*win(u, cua+.8, D, .2)
            for g in (-1, 1):
                arr(d, KHOA, 14, (540+g*(w/2+150), 1520), (540+g*(w/2+34)+j, 1520), a=e)
    lab(img, "≈ 7 m", 540, 1366, 66, KHOA, ease(u, bay, bay+.4)*(1-ease(u, cua-.1, cua+.3)), black=True)
