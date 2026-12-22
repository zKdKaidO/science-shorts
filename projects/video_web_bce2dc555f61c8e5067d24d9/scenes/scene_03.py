from ..chung import *


def khung3(img, add, u, D):
    mot, bot, vao, the_ = at(3, "Một con cá"), at(3, "Những đám"), at(3, "Con cá voi quay"), at(3, "Thế nếu")
    cat = bot-.15
    if u < cat+.3:
        with vector_layer(img) as d:
            d.rect("06213A", 0, 0, 1080, 1920)
        the(img, "luoi2.jpg", u, -1, cat+.3, NOAA, y=1010, w=1180, zoom=(1.0, 1.14))
    if u < cat:
        return
    M = 640
    C = (540, 1230)
    with vector_layer(img) as d:
        duoi_nuoc(d, u, M)
        R, ry = 360, 96
        g = ease(u, vao, vao+1.6)
        # mỗi cụm bọt nổi từ vòng bơi lên mặt
        def cot(sau):
            for i in range(26):
                q = i/26*tau
                if (sin(q) < 0) != sau:
                    continue
                for k in range(8):
                    f = ((u-cat)*.24+k/8+rnd(i)*.13) % 1
                    hien = ease(u, cat+.05*i, cat+.05*i+.8)
                    x = C[0]+R*cos(q)*(1-.05*f)+14*sin(u*2+i+k*2)
                    y = mix(C[1]+ry*sin(q), M+10+30*(sin(q)+1), f)
                    r = (7+17*f)*(.7+.5*rnd(i, k))*(.8 if sau else 1.1)
                    d.oval("CFF7F2", x, y, r, a=(.30 if sau else .50)*hien*min(1, (1-f)*5))
                    d.oval("FFFFFF", x-r*.3, y-r*.3, r*.35, a=.8*hien*min(1, (1-f)*5))
        cot(True)
        ca_con(d, 540, mix(980, 860, g), mix(210, 150, ease(u, cat, vao)), u, 90, s=1.05)
        q = 2.3+(u-cat)*1.15
        if g < .02:
            if sin(q) < 0:
                voi_ngang(d, C[0]+R*cos(q), C[1]+ry*sin(q)+40, 0, .62, -sin(q)*-1 if abs(sin(q)) > .25 else .25)
        cot(False)
        if g < .02 and sin(q) >= 0:
            voi_ngang(d, C[0]+R*cos(q), C[1]+ry*sin(q)+40, .04, .86, min(-.28, -sin(q)))
        if g >= .02:
            y = mix(1500, 930, ease(u, vao, vao+2.0))+18*sin(u*1.6)
            voi_ngang(d, mix(700, 560, g), y+120, -pi/2+.18*(1-g)-.05*sin(u), 1.0, 1, ease(u, vao+.7, vao+1.8)*(.8+.2*sin(u*1.5)))
        for i in range(12):
            f = (u*.3+i/12) % 1
            d.oval("FFFFFF", 540+360*cos(i*2.1), M+4, 26*f, 6*f, a=.5*(1-f))
