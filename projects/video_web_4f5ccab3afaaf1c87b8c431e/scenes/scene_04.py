from ..chung import *


def khung4(img, add, u, D):
    cat, moi, am, hat_, lay, gi = at(4, "Bên trong nước")-.1, at(4, "mỗi lần"), at(4, "Đấy là"), at(4, "Một hạt lúa"), at(4, "lay động"), at(4, "Một cái lay")
    if u < cat:
        anh(img, "mua1.jpg", u, -1, cat+1, PRU, focus=(.47, .5), zoom=(1.0, 1.14))
        with vector_layer(img) as d:
            mo_tren(d, 660, .5, "06121C")
        return
    M = 760
    chu = 1.8
    t = (u-cat) % chu
    H = (540, 1290)
    with vector_layer(img) as d:
        nen_mua(d, u)
        P = []
        for i in range(56):
            x = i*20-10
            r = abs(x-300)
            v = 260.
            dau = (t-.3)*v
            am_ = 20*exp(-((r-dau)/70)**2) if t > .3 else 0
            P.append((x, M+am_*sin((r-dau)*.09)+3*sin(x*.02+u*2)))
        d.shape("5FB4CE/2A6C8A/0E2A3E", *P, (1110, 1930), (-20, 1930))
        d.line("FFFFFF", 9, *P)
        if t < .3:
            giot(d, 300, mix(640, M, (t/.3)**2), 26)
        for k in range(4):
            r = (t-.3)*1250-75*k
            if t > .3 and 0 < r < 1500:
                d.line(SONG, 26-4*k, *arc(300, M+6, r, .03, pi-.03), a=max(0, .55-r/2200)*(1-.2*k))
                d.line("FFFFFF", 5, *arc(300, M+6, r, .03, pi-.03), a=max(0, .8-r/1500)*(1-.2*k))
        # hạt nước bị ép và giãn
        for i in range(90):
            x, y = rnd(i)*1080, M+70+rnd(i, 1)*980
            r = hypot(x-300, y-M)
            w = exp(-((r-(t-.3)*1250+110)/130)**2) if t > .3 else 0
            q = atan2(y-M, x-300)
            d.oval("CFF4FF", x+26*w*cos(q), y+26*w*sin(q), 5+3*w, a=.35+.6*w)
        va = exp(-((hypot(H[0]-300, H[1]-M)-(t-.3)*1250+130)/210)**2) if t > .3 else 0
        k = ease(u, hat_-.4, hat_+.4)
        s = mix(1.3, 2.5, ease(u, hat_, lay+.6))
        g = 1 if u > lay-.3 else .45
        if va > .05:
            for z in (-1, 1):
                hat(d, H[0]+z*24*va*g, H[1]+z*7*va, -.2+z*.07*va, s, a=.35*k)
        hat(d, H[0]+16*va*g*sin(u*58), H[1]+6*va*sin(u*43), -.2+.07*g*va*sin(u*52), s, a=k)
        e = ease(u, gi, gi+.5)
        for z in (-1, 1):
            for j in range(2):
                R = 235+46*j+8*sin(u*8)
                d.line(MAM, 11-3*j, *arc(H[0], H[1], R, (0 if z > 0 else pi)-.34, (0 if z > 0 else pi)+.34), a=e)
