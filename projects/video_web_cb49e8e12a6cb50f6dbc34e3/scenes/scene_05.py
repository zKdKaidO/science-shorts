from ..chung import *


def khung5(img, add, u, D):
    lon, dau, qua, the_, kinh_, muc = at(5, "Quả bóng càng"), at(5, "Mình chấm"), at(5, "Đường tròn đi qua"), at(5, "Thế mà"), at(5, "tấm kính chưa"), at(5, "cũng chẳng")
    X, Y, W = 540, 1200, 460
    Q = (X+215, Y-150)
    q = hypot(215, 150)
    with vector_layer(img) as d:
        nen(d, u)
        kinh(d, X, Y, W)
        d.oval("FFFFFF", X, Y, 9, a=.8)
        # vòng tròn nở
        if u < dau:
            r = 90*ease(u, 0, .5)+250*ease(u, lon-.1, dau)
            a = 1-ease(u, dau-.3, dau)
        elif u < the_:
            r = 440*max(0, (u-qua+.45)/1.6)
            a = (1-ease(r, 400, 440))*ease(r, 4, 30)
        else:
            t = (u-the_) % 2.6
            r = 440*t/1.7
            a = (1-ease(r, 380, 440))*ease(r, 4, 30)*.75
        if r > 4 and a > 0:
            vanh(d, X, Y, r, r, a, 20)
        e = pop(u, dau)
        hit = exp(-((r-q)/26)**2)*a
        if hit > .05:
            glow(d, "FFFFFF", *Q, 150, hit)
        cham(d, *Q, u, e, 1.15)
        t = ease(u, kinh_-.1, kinh_+.4)
        if t > 0:
            ring(d, NGOC, 9, *Q, 62+4*sin(u*5), a=t)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    px, py = X+sx*(W+12), Y+sy*(W+12)
                    d.line("FFFFFF", 12, (px-sx*70, py), (px, py), (px, py-sy*70), a=t)
        # giọt mực tưởng tượng: đường gạch chéo
        t = win(u, muc, D+1, .4)
        if t > 0:
            dash(d, "FF8A9A", 9, (X+20, Y-14), (Q[0]-60, Q[1]+42), a=t)
            m = mix2((X, Y), Q, .5)
            k = pop(u, muc+.6)
            for s in (-1, 1):
                d.line("060A1E", 28, (m[0]-34*k, m[1]-34*k*s), (m[0]+34*k, m[1]+34*k*s))
                d.line("FFFFFF", 14, (m[0]-34*k, m[1]-34*k*s), (m[0]+34*k, m[1]+34*k*s))
