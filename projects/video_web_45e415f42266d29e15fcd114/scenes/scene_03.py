from ..chung import *


def khung3(img, add, u, D):
    so_, that, chot_, dat, day, nhac_, con = at(3, "một con số tám"), at(3, "chỗ thắt"), at(3, "hai chốt"), at(3, "Mình đặt"), at(3, "Đẩy ngang"), at(3, "Nhấc thẳng"), at(3, "vẫn còn")
    with vector_layer(img) as d:
        san(d, u, 700)
        ng = ease(u, chot_-.6, chot_+.2)
        s, h = 165, 150
        bx, by = mix(540, 380, ease(u, dat-.5, dat+.3)), mix(1190, 1500, ng)
        dep = mix(1., .52, ng)
        gach(d, bx, by, 0, s, h*ng+1, KINH, 1, 9, dep, chot=ng > .3, sang=win(u, chot_, dat+.3, .3))
        f = ease(u, so_-.1, so_+1.3)
        a = 1-ng
        if f > 0 and a > 0:
            P = [(bx+s*1.12*sin(t)*1.55, by+s*.86*sin(2*t)*.95) for t in [tau*i/80 for i in range(81)]]
            d.line("2A1A14", 34, *part(P, f), a=.45*a)
            d.line(CAM, 22, *part(P, f), a=a)
            ring(d, "FFFFFF", 9, bx, by, 60, a=win(u, that, chot_-.4, .2))
        if u > dat-.3:
            v = ease(u, dat, dat+1.1)
            up = ease(u, nhac_, nhac_+.8)
            dx = 0
            if day < u < nhac_:
                t = u-day
                dx = 15*exp(-(t % .8)*5)*sin((t % .8)*26)
            x = bx+2*s+dx
            y = by-h-(1-v)*420-up*230
            gach(d, x, y, 0, s, h, CAM, min(1, 3*(u-dat+.3)), 9)
            e = win(u, day, nhac_-.1, .25)
            if e > 0:
                t = (u-day) % .8
                X = mix(1050, 1000, min(1, t*5))
                arr(d, "FFFFFF", 22, (1060, y-75), (x+1.86*s+8, y-75), a=e)
                ring(d, "FFFFFF", 12, bx+s, by-h-10, 78, 44, a=e)
            if u > nhac_:
                arr(d, "FFFFFF", 20, (x, y-h-60), (x, y-h-190), f=ease(u, nhac_, nhac_+.5), a=1-ease(u, con, con+.4))
