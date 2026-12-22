from ..chung import *


def khung3(img, add, u, D):
    gan, so, tb, quay = at(3, "Ở chỗ"), at(3, "ba trăm"), at(3, "Trên tàu")-.1, at(3, "Lần này")-.1
    C, R = (540, 3260), 1880
    if tb <= u < quay:
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920)
        the(img, "eu6.jpg", u, tb-1, quay+1, VIBA, y=1080, w=1080, crop=(.16, .0, .84, 1.), zoom=(1., 1.12), nen=False)
        return
    with vector_layer(img) as d:
        sao(d, u)
        glow(d, "BFEAFF", 540, 1400, 760, .20)
        d.shape("E9F6FA/B9CBD0/6B6A6E", *arc(*C, R, -pi/2-.34, -pi/2+.34, n=60), (1200, 2000), (-120, 2000))
        for i in range(26):
            q = -pi/2-.3+rnd(i)*.6
            r = R-20-rnd(i, 1)*380
            g = q+(.08+.1*rnd(i, 2))*(1 if i % 2 else -1)
            d.line("A8775C" if i % 3 else "FFFFFF", 5, *[(C[0]+(r+26*sin(j+i)-j*14)*cos(mix(q, g, j/5)), C[1]+(r+26*sin(j+i)-j*14)*sin(mix(q, g, j/5))) for j in range(6)], a=.5)
        d.line("FFFFFF", 8, *arc(*C, R, -pi/2-.34, -pi/2+.34, n=60))
        if u < tb:
            t = ease(u, -.6, gan+1.0)*.5+.10*ease(u, gan+1, tb)
            x, y = mix(-190, 1270, t), 910+190*(t-.5)**2*4*.4
            dashp(d, LANH, 5, [(mix(-190, 1270, i/40), 910+76*(i/40-.5)**2*4*.25*4) for i in range(41)], a=.35, f=t)
            juno(d, x, y, u*.5, 1.0, .8)
            k = ease(u, so-.7, so+.2)
            if k > 0:
                yd = C[1]-sqrt(R*R-(x-C[0])**2)
                yb = mix(y+80, yd-6, k)
                d.line(AM, 9, (x, y+80), (x, yb))
                d.line(AM, 9, (x-32, y+80), (x+32, y+80))
                d.line(AM, 9, (x-32, yb), (x+32, yb))
        else:
            x, y = 540+70*sin((u-quay)*.45-.4), 880
            k = ease(u, quay+.6, quay+1.6)
            yd = 1395
            d.shape("FFD9B8/FFB787", (x-22, y+50), (x+22, y+50), (mix(x+22, x+230, k), mix(y+50, yd, k)), (mix(x-22, x-230, k), mix(y+50, yd, k)), a=.17)
            d.oval(AM, x, yd, 230*k, 40*k, a=.45)
            ring(d, AM, 6, x, yd, 230*k, 40*k, a=k)
            juno(d, x, y, u*.5, 1.12, .8)
            f = (u*.55) % 1
            for i in range(3):
                g = (f+i/3) % 1
                q = .8*g
                ring(d, AM, 5, x, mix(yd, y+60, g), mix(220, 26, g), mix(38, 6, g), a=.8*k*sin(pi*g))
    if u < tb:
        lab(img, "≈ 360 km", x-215, 1190, 60, "FFFFFF", ease(u, so, so+.4), black=True)
