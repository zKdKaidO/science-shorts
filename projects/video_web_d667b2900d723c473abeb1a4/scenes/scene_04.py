from ..chung import *


def khung4(img, add, u, D):
    nui_, dua, nang, dai, the_, ein, nhip = at(4, "một ngọn núi"), at(4, "Muốn đưa"), at(4, "năng lượng nâng"), at(4, "Người ta dùng"), at(4, "thế hấp dẫn"), at(4, "Theo Einstein"), at(4, "nhịp thời gian")
    k = mix(.03, 1, ease(u, nui_-.2, nui_+.9))
    P = smooth([(175, 1470), (280, 1372), (395, 1196), (500, 1050), (588, 922)], 10)
    with vector_layer(img) as d:
        nen(d, ban=False)
        for i in range(5):
            d.oval("FFFFFF", (i*290+u*16) % 1400-160, 900+90*(i % 3), 150, 18, a=.16, k=3)
        nui(d, k)
        if u < nui_+.4:
            e = 1-ease(u, nui_-.2, nui_+.4)
            d.rect("F0DDB0/C8A878", 0, 1676, 1080, 40, a=e)
        f = ease(u, dua+.2, nang+1.2)
        e = ease(u, dua-.1, dua+.3)
        if e > 0:
            x, y = on(P, f)
            r = atan2(on(P, min(1, f+.03))[1]-on(P, max(0, f-.03))[1], .06*413+1) if 0 < f < 1 else 0
            for q in range(3):
                t = ((u*1.4+q/3) % 1)
                if f < 1:
                    d.line(VANG, 9, (x-60-50*t, y+66+40*t), (x-90-50*t, y+96+40*t), a=(1-t)*e*.9)
            with d.group(x-10, y-34, max(-.9, r)*.8):
                rrect(d, "1C1630", -52, -48, 104, 96, 18, a=e)
                rrect(d, "E88A5A/A8502E", -43, -39, 86, 78, 12, a=e)
            # cột năng lượng trên mỗi đơn vị khối lượng
            H = 620
            rrect(d, "1C1630", 74, 900, 84, H+16, 26, a=e)
            hh = max(24, (H-16)*(1470-y)/(1470-922))
            rrect(d, "FFE8A8/FFB648", 86, 900+H-hh, 60, hh, 20, a=e)
            for i in range(9):
                d.line("FFFFFF", 5, (166, 912+i*74), (190, 912+i*74), a=.7*e)
            glow(d, VANG, 116, 900+H-hh, 90, .6*e*win(u, the_-.2, ein, .3))
            q = win(u, the_, ein+.2, .3)
            if q > 0:
                dash(d, "FFFFFF", 6, (170, 912), (560, 912), a=q)
                dash(d, "FFFFFF", 6, (170, 1486), (300, 1486), a=q)
        for x, y, t0 in ((236, 1660, ein), (830, 1000, ein+.5)):
            q = pop(u, t0)
            if q > 0:
                if x > 500:
                    dash(d, "FFFFFF", 6, (640, 930), (730, 900), a=q)
                dong(d, x, y, .62*q, T0+50+u)
        e = ease(u, nhip-.4, nhip+.3)
        if e > 0:
            vach(d, 420, 1610, 380, 44, a=e, sang=e)
            vach(d, 420, 1720, 380, 0, a=e)
