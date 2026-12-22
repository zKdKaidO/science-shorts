from ..chung import *


def khung2(img, add, u, D):
    mat, nhin, vay, con = at(2, "đường viền"), at(2, "Bạn nhìn"), at(2, "Vậy đã"), at(2, "một mảnh")
    p = ease(u, .1, mat+1.0)
    with vector_layer(img) as d:
        phong(d, u)
        giay(d, 130, 700, 820, 800)
        coc(d, 540, 760, 640, 780, u)
        tam(d, 540, 1190, 330, 360, u, 1-p)
        for i in range(26):
            f = (u*.35+rnd(i)) % 1
            a = win(p, .1, .95, .15)*(1-f)
            q = i*2.4
            d.oval("FFF2C8", 540+(120+150*f)*cos(q), 1190+(130+140*f)*sin(q), 6*(1-f)+2, a=a*.8)
        # đồng hồ chạy hơn tám tiếng
        k = pop(u, .05)*(1-ease(u, vay-.4, vay))
        if k > .02:
            h = 8.6*p
            x, y, r = 890, 760, 108*k
            d.oval("120E22", x+5, y+9, r*1.05, a=.5)
            d.oval("E89A4A", x, y, r)
            d.oval("FFF9EA", x, y, r*.84)
            d.shape("FFC46B", (x, y), *arc(x, y, r*.70, -pi/2, -pi/2+h/12*tau+.01), a=.75)
            for i in range(12):
                q = i*tau/12
                d.line("4A3A5A", r*.05, (x+r*.74*sin(q), y-r*.74*cos(q)), (x+r*.63*sin(q), y-r*.63*cos(q)))
            q = h/12*tau
            d.line("2A1F3A", r*.10, (x, y), (x+r*.46*sin(q), y-r*.46*cos(q)))
            q = h*tau
            d.line("2A1F3A", r*.065, (x, y), (x+r*.66*sin(q), y-r*.66*cos(q)))
        g = ease(u, vay-.3, vay+.4)
        if g > 0:
            t = ease(u, vay, con)
            x, y = mix(360, 540, t)+60*sin(t*pi*2), mix(1000, 1190, t)
            lup(d, mix(1300, x, g), y, 165)
            hoi(d, x, y+18, 1.35*pop(u, con-.05), 1, "E8505B")
