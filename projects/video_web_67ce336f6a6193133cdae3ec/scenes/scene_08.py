from ..chung import *


def khung8(img, add, u, D):
    lan, duong, hay, thu, cach, muon, nhin = at(8, "Lần này"), at(8, "những đường thẳng"), at(8, "hay có tán"), at(8, "Thứ tấm ảnh"), at(8, "cách mặt đất"), at(8, "Muốn biết"), at(8, "ta còn phải")
    if lan-.1 <= u < hay-.1:
        anh(img, "pho1.jpg", u, lan-1.1, hay+1, JPL, zoom=(1., 1.))
        with vector_layer(img) as d:
            mo(d)
            e = ease(u, duong-.2, duong+.9)
            # lưới phố bám hướng đường thật trong ảnh
            a = .635
            c0 = (640, 1250)
            if e > 0:
                for i in range(-4, 5):
                    for ax, ay, bx, by in ((cos(a), sin(a), -sin(a), cos(a)), (-sin(a), cos(a), cos(a), sin(a))):
                        o = (c0[0]+bx*i*62, c0[1]+by*i*62)
                        d.line("FFFFFF", 7, (o[0]-ax*270*e, o[1]-ay*270*e), (o[0]+ax*270*e, o[1]+ay*270*e), a=.8*e)
        return
    if hay-.1 <= u < thu-.1:
        anh(img, "rung.jpg", u, hay-1.1, thu+1, JPL, zoom=(1., 1.))
        with vector_layer(img) as d:
            mo(d)
            P = smooth([(p[0]*1080/425, p[1]*1920/756) for p in ((0, 268), (90, 292), (140, 340), (205, 380), (270, 365), (330, 378), (365, 340), (425, 292))], 10)
            e = ease(u, hay, hay+1.4)
            d.line("0C0A26", 34, *part(P, e), a=.5)
            d.line(LA, 14, *part(P, e))
        return
    anh(img, "ho.jpg", u, -1 if u < lan else thu-1.1, lan+1 if u < lan else D+1, JPL, zoom=(1., 1.))
    with vector_layer(img) as d:
        mo(d, 760, .74)
        if u >= thu-.1:
            e = win(u, cach-.2, muon+.2, .4)
            for i in range(4):
                t = (u*.5+i/4) % 1
                ring(d, HONG, 11, 480, 1420, 60+330*t, (60+330*t)*.6, a=e*(1-t))
            q = ease(u, muon, muon+.5)
            if q > 0:
                k = ease(u, nhin, nhin+1.2)
                x, y = 730, 1370
                r = mix(74, 290, k)
                ring(d, "0C0A26", 26, x-60*k, y+20*k, r, a=.6*q)
                ring(d, "FFFFFF", 14, x-60*k, y+20*k, r, a=q)
                ring(d, LA, 12, x, y, 60, a=q)
                b = .8
                d.line("FFFFFF", 26, (x-60*k+r*cos(b), y+20*k+r*sin(b)), (x-60*k+(r+130)*cos(b), y+20*k+(r+130)*sin(b)), a=q)
