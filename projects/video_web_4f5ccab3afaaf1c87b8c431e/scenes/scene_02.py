from ..chung import *


def khung2(img, add, u, D):
    mua, yen, doan, nho = at(2, "một cơn mưa"), at(2, "còn bên phải"), at(2, "bạn đoán"), at(2, "Nhớ nhé")
    Y = 1000
    yy = Y+340-294*.72
    with vector_layer(img) as d:
        nen_mua(d, u)
        w = ease(u, mua-.2, mua+.8)
        # chậu nước kề bên khay trái là nơi mưa rơi
        d.shape("7FC8DC/3E86A2/1F536E", *[(-20+i*13, yy+w*9*sin(i*1.1-u*8)) for i in range(16)], (175, 1700), (-20, 1700), a=.9)
        d.line("E8FBFF", 5, *[(-20+i*13, yy+w*9*sin(i*1.1-u*8)) for i in range(16)])
        for i in range(9):
            f = (u*1.15+rnd(i)) % 1
            x = 18+rnd(i, 1)*125
            if w > 0:
                giot(d, x, mix(560, yy, f*f), 9+5*rnd(i, 2), a=w*min(1, f*5))
                g = (f+.0) % 1
                ring(d, "FFFFFF", 4, x, yy, 60*g, 13*g, a=w*(1-g)*.8)
        # sóng lan qua thành khay
        for k in range(4):
            f = (u*.8+k/4) % 1
            d.line(SONG, 7, *arc(90, yy+120, 60+560*f, -.62, .62), a=w*(1-f)*.75)
        khay(d, 190, Y, 360, 340, u, .72, .9*w, so=5, seed=1)
        khay(d, 640, Y, 360, 340, u, .72, .02, so=5, seed=2)
        for i, x in enumerate((370, 820)):
            hoi(d, x, 860, 1.15*max(.001, pop(u, doan+.15*i)), min(1, max(0, (u-doan)*4))*(1-ease(u, nho+.2, nho+.8)), MAM if i == 0 else "FFFFFF")
        e = ease(u, nho+.3, nho+1.1)
        dash(d, MAM, 8, (190, yy), (190+810*e, yy), a=e)
