from ..chung import *


def khung1(img, add, u, D):
    cat = at(1, "con sóc")-.12
    nhay, dap = at(1, "phóng"), at(1, "đáp")
    lui = at(1, "Mình xin")
    if u < cat+.3:
        anh(img, "soc1.jpg", u, -1, cat+.3, ANH1, focus=(.52, .5), zoom=(1.06, 1.16))
    if u < cat:
        return
    # thời gian của cú nhảy; đoạn cuối chạy lùi
    t = ease(u, nhay, dap+.1)
    if u > lui:
        t = 1-.62*ease(u, lui+.15, D-.5)
    nhun = win(u, cat, nhay+.12, .5)
    with vector_layer(img) as d:
        rung(d, u, 120*t)
        A, B = (150, 1370), (850, 1180)
        d.shape("9A6A40/6A4328/3A2415", (-40, 1360), (170, 1366), (182, 1408), (-40, 1470))
        d.line("E0A870", 5, (-40, 1368), (168, 1374), a=.5)
        canh(d, 850, 1215, 46, 420, -110)
        lac(d, 925, 1150, .9)
        P = [(150, 1230), (330, 950), (560, 850), (760, 1050)]
        Q = smooth(P, 14)
        if u > nhay:
            dashp(d, NANG, 6, Q, a=.65*(1-.4*ease(u, lui, lui+1)), f=t)
        x, y = on(Q, t)
        th = mix(-.75, .62, ease(t, .1, 1))
        y += 34*nhun*(1-t)
        ve = u > lui and u < D-.3
        if ve:
            for i in range(3):
                xx, yy = on(Q, min(1, t+.05*(i+1)))
                soc(d, xx, yy, th+.05*i, s=.92, a=.16, toi=.2)
        tr = mix2((x+105, y+110), (850, 1168), ease(t, .72, 1))
        sa = mix2((95, 1362), (x-250*cos(th)-20, y-250*sin(th)+90), ease(t, .02, .2))
        soc(d, x, y, th, tr, sa, .92, duoi=.75*ease(t, .1, .6))
        v = win(u, lui, D-.25, .3)
        for i in range(16):
            yy = (i*127+u*900) % 1920
            d.rect("FFFFFF", 0, yy, 1080, 3+5*rnd(i), a=.10*v)
        for i in range(2):
            xx = 500-70*i
            d.shape("FFFFFF", (xx+60, 1520), (xx+60, 1600), (xx, 1560), a=.85*v)
