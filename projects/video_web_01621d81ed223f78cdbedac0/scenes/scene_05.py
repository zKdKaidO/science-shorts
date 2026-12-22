from ..chung import *


def khung5(img, add, u, D):
    chuoi, don, vai, hut, con = at(5, "trồng cây"), at(5, "Hai chân trước"), at(5, "hướng lực"), at(5, "hấp thụ"), at(5, "Nghĩa là")
    B = (390, 1330)
    with vector_layer(img) as d:
        rung(d, u, 200)
        d.rect("081512", 0, 0, 1080, 1920, a=.28)
        canh(d, B[0], B[1]+62, 62, 640, -130)
        n = ease(u, don, hut+1.2)
        q = mix(.55, 1.28, ease(u, 0, chuoi+.6))
        voi = mix(225, 160, n)
        sx, sy = B[0]+voi*cos(pi+q-.25), B[1]+voi*sin(pi+q-.25)
        # hình người trồng chuối thay bằng cây chuối thật thì sai nghĩa, nên chỉ kẻ trục dựng
        c = win(u, chuoi-.2, don+.6)
        dash(d, "FFFFFF", 6, (B[0]-6, B[1]-20), (B[0]-90, B[1]-560), a=.7*c)
        soc(d, sx, sy, q, (B[0]-4, B[1]+2), None, 1.1, duoi=.95)
        f = ease(u, vai, vai+.7)
        if f > 0:
            pw = (B[0]-4, B[1]-6)
            arr(d, NANG, 20, pw, (sx+18, sy+10), f=f)
            glow(d, NANG, sx+14, sy+8, 110, .75*f)
        # cột động năng
        k = ease(u, don-.2, don+.5)
        if k > 0:
            x, y, w, h = 800, 700, 128, 600
            rrect(d, "0B1714", x-10, y-10, w+20, h+20, 34, a=.85*k)
            m = 1-.86*ease(u, hut-.5, hut+1.7)
            hh = h*m
            rrect(d, "FFE0A0/FF9B50/D9552E", x, y+h-hh, w, hh, 26, a=k)
            d.oval("FFF2C8", x+w/2, y+h-hh+12, w*.36, 9, a=.6*k)
            z = ease(u, hut+.5, hut+1.2)
            d.line("FFFFFF", 5, (x-34, y+6), (x-34, y+.86*h), a=.8*z)
            d.line("FFFFFF", 5, (x-46, y+6), (x-22, y+6), a=.8*z)
            d.line("FFFFFF", 5, (x-46, y+.86*h), (x-22, y+.86*h), a=.8*z)
        e = win(u, con+.3, D+1)
        hx_, hy_ = sx-280*cos(q)-100*sin(q), sy-280*sin(q)+100*cos(q)
        ring(d, "FFFFFF", 7, hx_+4, hy_, 62, a=.9*e, f=ease(u, con+.3, con+1))
    lab(img, "động năng", 850, 1370, 42, "FFFFFF", ease(u, don-.2, don+.5))
    z = ease(u, at(5, "tám mươi"), at(5, "tám mươi")+.35)
    lab(img, "86%", 615, 940, 92, NANG, z, scale=.8+.2*pop(u, at(5, "tám mươi")), black=True)
