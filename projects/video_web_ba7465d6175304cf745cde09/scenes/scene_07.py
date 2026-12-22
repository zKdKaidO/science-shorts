from ..chung import *


def khung7(img, add, u, D):
    lui, vom, phinh, the_, hinh, man = at(7, "lùi xa"), at(7, "Nếu làm"), at(7, "một chỗ phình"), at(7, "Thế là"), at(7, "Hình ảnh"), at(7, "màn hình")
    if the_+.1 <= u < hinh-.2:
        the(img, "b3.jpg", u, the_+.1, hinh-.2, "Ảnh: NASA/Jim Ross", y=1130, w=1080, zoom=(1.0, 1.12), fade=.25)
        with vector_layer(img) as d:
            mo_tren(d, 660, .6, "101A2C")
        return
    with vector_layer(img) as d:
        troi(d, u)
        L = mix(180, 640, ease(u, .4, lui+.6))      # chiều dài mũi
        px, y = mix(560, 800, ease(u, .4, lui+.6)), 1200
        tip = px-90-L
        v = ease(u, vom, vom+.8)*(1-ease(u, the_-.6, the_))
        H = mix(70, 250, v)
        P = [(tip, y), (px-110, y-62), (px-60, y-62-H*.5), (px+20, y-62-H*.62), (px+110, y-62-H*.35), (px+190, y-70), (1300, y-70), (1300, y+130), (px, y+110), (px-200, y+80), (tip, y)]
        d.line("0C1830", 22, *P)
        d.shape("FFFFFF/D8E2EC/9FB2C6", *P)
        # khoang kính và phi công
        with d.group(px, y-14*(1-v)-70*v-6):
            rrect(d, "1C2A44", -100, -62, 236, 150, 40)
            d.line("8A5A3A", 26, (70, -20), (84, 78))
            d.line("4A6A3A", 46, (36, 24), (40, 78))
            d.oval("0C1830", 26, -22, 36)
            d.oval("E6ECF4", 26, -24, 30)
            d.oval("2A3A54", 8, -20, 16, 14)
        ex, ey = px+10, y-20-70*v
        # đường nhìn thẳng
        e = ease(u, lui+.2, lui+.9)*(1-ease(u, hinh-.2, hinh+.2))
        if e > 0:
            if v > .5:
                dash(d, XANH, 9, (ex-30, ey-10), (40, y-150), a=e, off=-u*60)
            else:
                dash(d, DO, 9, (ex-30, ey), (mix(px, tip, .22), y-18), a=e, off=-u*60)
                q = (mix(px, tip, .24), y-20)
                d.line(DO, 14, (q[0]-26, q[1]-26), (q[0]+26, q[1]+26), a=e)
                d.line(DO, 14, (q[0]+26, q[1]-26), (q[0]-26, q[1]+26), a=e)
        e = ease(u, phinh-.8, phinh)*v
        if e > 0:
            glow(d, DO, px-60, y-190, 170, .5*e)
            for i in range(3):
                r = ((u*.8+i/3) % 1)
                d.line(DO, 12, (px-70+r*90, y-190-r*40), (px+130+r*160, y-420-r*120), a=e*(1-r))
        e = ease(u, hinh-.1, hinh+.4)
        if e > 0:
            cx, cy = px-150, y-78
            with d.group(cx, cy, 0, 1+.05*sin(u*6)):
                rrect(d, "0C1830", -40, -34, 74, 52, 14, a=e)
                d.oval("0C1830", -44, -8, 26, a=e)
                d.oval("6FC8FF", -44, -8, 17, a=e)
            d.shape("BFE8FF", (cx-50, cy-8), (0, cy-210), (0, cy+60), a=.25*e)
            # màn hình phóng to bên dưới
            f = ease(u, man-.6, man)
            dash(d, XANH, 9, (cx, cy+20), (330, 1420), a=e, off=-u*120)
            rrect(d, "05080E", 90, 1400, 480, 330, 26, a=f)
            if f > .5:
                duong_bang(d, 330, 1565, 440, 290, u)
                hud(d, 330, 1565, 440, 290, u, f)
            dash(d, XANH, 9, (570, 1500), (px-20, y+20), a=f, off=-u*120)
