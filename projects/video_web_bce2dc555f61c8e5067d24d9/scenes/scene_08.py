from ..chung import *


def khung8(img, add, u, D):
    gap, ngoan, nhung, vay_ = at(8, "gặp nhau"), at(8, "Cảnh ngoạn")-.1, at(8, "Nhưng nếu")-.1, at(8, "chiếc vây")
    re = at(8, "rẽ kịp")
    if ngoan <= u < nhung:
        anh(img, "luoi1.jpg", u, ngoan-1, nhung+1, KHAN, focus=(.47, .55), zoom=(1.0, 1.22))
        return
    C = (540, 1080)
    with vector_layer(img) as d:
        if u < ngoan:
            bien(d, u)
            glow(d, NGOC, *C, 470, .5)
            k = ease(u, .3, gap+.25)
            ho = mix(.62, 0, k)
            vong_bot(d, *C, 340, -.9+(.31-ho/2)*0, -.9+tau-ho, 36, 34, u)
            ca_con(d, *C, 165, u, 90, s=1.15)
            q = -.9-ho/2
            x, y = C[0]+340*cos(q), C[1]+340*sin(q)
            r = mix(108, 60, k)
            ring(d, CAM, 10, x, y, r, a=1-ease(u, gap+.3, gap+.7))
            e = u-gap-.15
            if e > 0:
                ring(d, "FFFFFF", 9, x, y, 60+260*e, a=max(0, .8-e))
        else:
            a = ease(u, nhung, nhung+.3)
            d.rect("06213A", 0, 0, 1080, 1920, a=a)
            if a >= .99:
                bien(d, u, .3)
            z = mix(.92, 1.28, ease(u, vay_-.5, D))
            with d.group(540, 1080, 0, z, anchor=(540, 1080)):
                glow(d, NGOC, *C, 450, .35*a)
                R = 300
                k = np.interp(u, [nhung, vay_, re, D], [2.9, 4.2, 5.0, 5.75])
                for i in range(38):
                    t = i/38*5.9
                    if t < k-.55:
                        ve_bot(d, C[0]+R*cos(-2.2+t), C[1]+R*sin(-2.2+t), 12+22*min(1, (k-t)/3), a, i)
                ca_con(d, *C, 125, u, 70, a=a)
                v = ease(u, vay_-.2, vay_+.7)
                P = voi(d, *C, R, -2.2+k, .98, 1, vay=v, sang=v, a=a)
                if v > 0:
                    glow(d, CAM, *P[3], 190, .22*v)
                    carr(d, CAM, 13, *C, R+150, -2.2+k-.1, -2.2+k+.7, f=ease(u, re-.3, re+.5))
