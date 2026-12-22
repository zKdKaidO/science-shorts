from ..chung import *


def khung3(img, add, u, D):
    be, nho, thua, chuoi, xe, mau_, soi_, xuong = at(3, "Mình có thể bẻ"), at(3, "nhiều mảnh"), at(3, "nhỏ đến"), at(3, "Những chuỗi"), at(3, "Cũng như"), at(3, "bạn cầm"), at(3, "các sợi"), at(3, "phải nhìn")
    with vector_layer(img) as d:
        phong(d, u, 0)
        if u < xe:
            glow(d, "FFE6B0", 540, 1150, 520, .22)
            n = np.interp(u, [0, be+.35, nho, thua, thua+1.4], [0, 1, 2, 3, 5])
            lv = int(n)
            fr = ease(n-lv, 0, .6)
            m = 2**lv
            g = 1+.05*lv+.10*fr
            W = 560
            for i in range(m):
                for j in range(m):
                    cx, cy = (i+.5)/m-.5, (j+.5)/m-.5
                    s = W/m
                    x, y = 540+cx*W*g*1.15, 1150+cy*W*g*1.15
                    r = (rnd(i*31+j)-.5)*.5*min(1, lv/2)
                    with d.group(x, y, r):
                        h = s*.47
                        J = .08*s
                        P = [(-h, -h+J*rnd(i, j)), (h-J*rnd(j, i), -h), (h, h-J*rnd(i+3, j)), (-h+J*rnd(i, j+3), h)]
                        d.shape("FFF2C8", *P, a=.55)
                        d.line("FFFFFF", max(2, 8/(lv+1)), *P, P[0], a=.9)
            k = win(u, chuoi-.2, xe, .4)
            if k > 0:
                lup(d, 540, 1150, 290*mix(.5, 1, k), k)
                d.oval("2A2852", 540, 1150, 270*k, a=.92*k)
                for i in range(6):
                    P = [(540-215*sin(pi*(i+1)/7)+430*sin(pi*(i+1)/7)*t/14, 950+68*i+16*sin(t*.9+i*2+u*2)) for t in range(15)]
                    d.line("8A5A2A", 19, *P, a=k)
                    d.line("FFD890", 12, *P, a=k)
            return
        # chiếc khăn, xé thành mẩu rồi phóng vào chỗ hai sợi bắt chéo
        t = ease(u, xe+.7, xe+1.6)
        z = ease(u, xuong-.2, xuong+1.3)
        a = 1-ease(u, xuong+.5, xuong+1.2)
        s = mix(1, 7, z**2)
        with d.group(540, 1140, 0, s):
            for part_ in range(4):
                dx, dy = ((-1, -1), (1, -1), (-1, 1), (1, 1))[part_]
                with d.group(dx*150+dx*50*t, dy*170+dy*45*t+8*sin(u*2+part_), dx*dy*.10*t):
                    d.rect("E8607A", -150, -170, 300, 340, a=a)
                    for i in range(15):
                        x = -140+20*i
                        d.line("FF9FB0", 8, (x, -170), (x, 170+(14*rnd(i, part_)*t if dy < 0 else 0)), a=.75*a)
                    for i in range(17):
                        y = -160+20*i
                        d.line("C23E5C", 5, (-150-(12*rnd(i, part_)*t if dx > 0 else 0), y), (150, y), a=.8*a)
        k = win(u, soi_-.4, xuong+.3, .4)
        if k > 0:
            lup(d, 540+200, 1140-215, 150*k, k)
            with d.group(740, 925):
                for i in range(5):
                    w = 118*sin(pi*(i+1)/6)
                    d.line("FFC4CE", 17, (-70+35*i, -w), (-70+35*i, w), a=k)
                for i in range(5):
                    w = 118*sin(pi*(i+1)/6)
                    d.line("A83050", 13, (-w, -70+35*i), (w, -70+35*i), a=k)
        g = ease(u, xuong+.6, xuong+1.4)
        if g > 0:
            for i in (0, 1):
                P = [(80+920*t/30, 1140+(1 if i else -1)*(330-660*t/30)+14*sin(t*.6+u*1.6+i*2)) for t in range(31)]
                c = ("FF9FB0", "FFD890")[i]
                d.line(tone(c, -.5), 92, *P, a=g)
                d.line(c, 78, *P, a=g)
                for q in (-20, 6, 26):
                    d.line(tone(c, -.2), 6, *[(x, y+q) for x, y in P], a=.6*g)
            e = .75+.25*sin(u*5)
            ring(d, "FFF6D0", 13, 540, 1140, 150+10*e, a=g)
            glow(d, "FFF0B0", 540, 1140, 210, .45*g*e)
