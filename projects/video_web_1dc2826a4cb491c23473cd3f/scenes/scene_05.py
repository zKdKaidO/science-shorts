from ..chung import *


def khung5(img, add, u, D):
    bun, hoa, chua, lop, bui, thang, doan = at(5, "một hạt bùn"), at(5, "Chất hữu cơ"), at(5, "Chưa hết"), at(5, "nó còn phải"), at(5, "có cả bụi"), at(5, "Có ánh sáng"), at(5, "Đoạn nào")
    g = ease(u, chua-.3, chua+.7)
    h = ease(u, doan-.4, doan+.3)
    with vector_layer(img) as d:
        bg(d, "050E28/16487A/8CD0DC")
        yb = mix(760, 1560, g)
        if g > 0:
            # lớp khí quyển
            for i in range(60):
                d.rect("BFE8F4", 0, 1000+9*i, 1080, yb-1000-9*i, a=.0105*g)
            for i in range(60):
                x = (rnd(i)*1200+u*(16+20*rnd(i, 3))) % 1200-60
                d.oval("F0D8A8" if i % 2 else "FFFFFF", x, 1080+440*rnd(i, 1), 5+6*rnd(i, 2), a=.75*ease(u, bui-.3, bui+.4))
        song_bien(d, u, yb)
        if g < 1:
            a = 1-g
            # hạt bùn đổi hướng tia sáng, chất hòa tan hấp thụ
            e = ease(u, bun-.4, bun+.3)*a
            for i in range(9):
                d.oval("8A6A44", 140+100*i+16*sin(u+i), 1000+120*rnd(i)+500*g, 15+10*rnd(i, 2), a=e*.8)
            K = (430, 1160+700*g)
            ball(d, "B08850", *K, 62, a=e)
            f = ease(u, bun, bun+.8)
            d.line("FFF6C0", 14, (230, 660), mix2((230, 660), K, f), a=a)
            arr(d, "FFF6C0", 14, (K[0]+50, K[1]-40), (640, 850), ease(u, bun+.8, bun+1.5), a)
            e = ease(u, hoa-.2, hoa+.4)*a
            for i in range(16):
                x, y = 700+300*rnd(i, 7), 1180+400*rnd(i, 8)+700*g
                d.line("D8B050", 8, (x-12, y), (x, y-14), (x+14, y+4), a=.8*e)
            t = ease(u, hoa+.2, hoa+1.6)
            d.line("8CB8FF", 14, (850, 680), (850, mix(680, 1330, t)), a=e*(1-.75*t))
            d.line("8CB8FF", 14, (850, 680), (850, 1000), a=e)
        if g > 0:
            X = 620
            with d.group(X, mix(480, 800, g), 0, .72):
                vt(d)
            A, B = (300, yb+20), (X-6, 890)
            f = ease(u, lop-.6, lop+1.2)
            d.line(NGOC, 40, A, mix2(A, B, f), a=.2)
            d.line(NGOC, 14, A, mix2(A, B, f))
            for i in range(3):
                t = (u*.5+i/3) % 1
                if t < f:
                    d.oval("FFFFFF", *mix2(A, B, t), 13)
            f = ease(u, thang-.1, thang+1.4)
            P = [(1100, 900), (880, 1220), (X+10, 890)]
            Q = part([mix2(P[0], P[1], i/10) for i in range(10)]+[mix2(P[1], P[2], i/10) for i in range(11)], f)
            if f > 0:
                d.line("FFD27A", 40, *Q, a=.2)
                d.line("FFD27A", 14, *Q)
                if f > .5:
                    ring(d, "FFD27A", 9, *P[1], 40+6*sin(u*6))
        if h > 0:
            rrect(d, "04101E", 60, 1290, 960, 430, 40, a=.94*h)
            F = lambda t: .42*pho(t, 1)
            for i in range(SO):
                t = (i+.5)/SO
                x = 90+900*i/SO
                k = .30+.42*exp(-t*2.4)
                w0 = 380*F(t)*h
                w1 = 380*k*h
                d.rect(NGOC, x, 1690-w0, 3.6, w0, a=h)
                d.rect("FFD27A", x, 1690-w0-w1, 3.6, w1, a=h)
