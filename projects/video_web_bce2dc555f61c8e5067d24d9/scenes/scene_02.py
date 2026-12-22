from ..chung import *


def khung2(img, add, u, D):
    tim, mep, het = at(2, "Mình muốn"), at(2, "Bạn có thể"), at(2, "Cả vùng")
    z = mix(1, .24, ease(u, tim-.2, mep+1.4))
    C = (540, 800)
    with vector_layer(img) as d:
        bien(d, u, 0, mix(1, .5, ease(u, tim, mep+1)))
        with d.group(*C, 0, z):
            glow(d, NGOC, 0, 0, 470, .45)
            vong_bot(d, 0, 0, 340, -.9, -.9+tau-.62, 32, 33, u)
            ca_con(d, 0, 0, 165, u, 80, s=1.15)
            b = ease(u, .3, tim-.1)
            d.oval("020C16", 0, 10, 60+130*b, 80+170*b, a=.75*b, k=3)
            d.shape("020C16", (0, -190*b), (70*b, -90*b, 80*b, 100*b, 0, 170*b), (-80*b, 100*b, -70*b, -90*b, 0, -190*b), a=.5*b)
        # ô tìm kiếm lướt quanh biển
        P = smooth([(540, 800), (860, 420), (930, 900), (780, 1270), (250, 1250), (160, 760), (230, 340), (560, 250)], 10)
        t = ease(u, tim+.6, het-.1)
        a = win(u, tim+.4, het+.3, .3)
        x, y = on(P, t)
        dashp(d, "BFF5F0", 4, P, a=.35*a, on=1, off=1, f=t)
        w = 105
        for sx in (-1, 1):
            for sy in (-1, 1):
                d.line(CAM, 9, (x+sx*w, y+sy*(w-46)), (x+sx*w, y+sy*w), a=a)
                d.line(CAM, 9, (x+sx*w, y+sy*w), (x+sx*(w-46), y+sy*w), a=a)
        glow(d, "BFF5F0", x, y, 150, .25*a)
        e = ease(u, het, het+.8)
        for i in range(3):
            r = 120+420*((u-het)*.35+i/3) % 460 if u > het else 0
            if r:
                ring(d, "BFF5F0", 4, 540, 800, 90+r, a=.5*e*(1-r/470))
