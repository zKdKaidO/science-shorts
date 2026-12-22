from ..chung import *


def khung3(img, add, u, D):
    cham, vo, lan_, cui, gio, do = at(3, "Khi bóng"), at(3, "Chấm đỏ vẫn"), at(3, "Nếu bóng"), at(3, "bạn cúi"), at(3, "Còn bây"), at(3, "tô đỏ đúng")
    g = ease(u, gio-.4, gio+.4)
    with vector_layer(img) as d:
        nen(d, u)
        d.rect("2E5A66/1E3C48", 0, 1560, 1080, 360)
        d.rect("8FE0D0", 0, 1560, 1080, 14)
        if g < 1:
            with d.group(-1150*g, 0):
                l = ease(u, lan_-.3, cui-.2)
                r = mix(255, 92, l)
                if u < cham:
                    y, b = 1540-10*abs(sin(u*2)), 0
                elif u < lan_-.3:
                    t = (u-cham+.35) % 1.25
                    f = t/1.25
                    y = 1558-4*250*f*(1-f)
                    b = max(0, 1-min(f, 1-f)/.12)*1.35
                else:
                    y, b = 1558, 0
                x = mix(540, 730, l)
                # ghế
                if l > 0:
                    a = ease(u, lan_-.4, lan_+.2)
                    for q in (560, 900):
                        rrect(d, "3A2430", q-19, 1230, 38, 334, 10, a=a)
                        rrect(d, "C88A5A", q-13, 1230, 26, 330, 8, a=a)
                    rrect(d, "3A2430", 510, 1170, 450, 76, 26, a=a)
                    rrect(d, "8F7AE0/6A56B8", 517, 1177, 436, 62, 22, a=a)
                    rrect(d, "3A2430", 884, 830, 62, 360, 26, a=a)
                    rrect(d, "8F7AE0/6A56B8", 891, 837, 48, 346, 20, a=a)
                qua_bong(d, x, y, r, b, .3+l*7.2)
                e = win(u, vo, lan_-.2, .3)
                if e > 0:
                    ry = r*(1-.20*b)
                    ring(d, "FFFFFF", 9, x-10, y-ry, r*.62, r*.58*(1-.2*b), a=e)
                e = win(u, cui, gio, .3)
                ring(d, "FFFFFF", 9, x, y-r, r*1.35, a=e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                pts = []
                for i in range(430):
                    q = rnd(i)*2-1
                    h = 330*(1-abs(q)**1.5)
                    pts.append((540+400*q, 1556-h*rnd(i, 1)**.8, i))
                d.shape("C88A2E", (110, 1562), (300, 1500, 430, 1240, 540, 1232), (650, 1240, 780, 1500, 970, 1562))
                for x, y, i in sorted(pts, key=lambda p: p[1]):
                    hat_cat(d, x, y, 15, i)
                k = pop(u, do)
                hat_cat(d, 540, 1395, 19+4*k, 3, blend("FFE29A", DO, ease(u, do, do+.2)))
                ring(d, "FFFFFF", 10, 540, 1395, 74*max(.01, k), a=min(1, k))
