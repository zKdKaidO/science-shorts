from ..chung import *


def khung5(img, add, u, D):
    quay, keo, nho, manh, bien_ = at(5, "quay cục"), at(5, "Đầu dây"), at(5, "muốn ép"), at(5, "bạn phải"), at(5, "Cá voi")
    C = (540, 1080)
    g = ease(u, bien_-.2, bien_+.6)
    with vector_layer(img) as d:
        if g < 1:
            d.rect("B9875A/9A6A42/6A4429", 0, 0, 1080, 1920)
            for i in range(9):
                y = i*220
                d.line("5A3820", 5, (0, y+30), (1080, y+18), a=.5)
                for j in range(4):
                    d.line("7E5433", 3, (0, y+70+36*j), (360, y+50+36*j+18*rnd(i, j), 700, y+90+36*j, 1080, y+66+36*j), a=.35)
            glow(d, "FFE2B0", 760, 700, 760, .45)
        if g > 0:
            d.rect("0F4A63/0A3550/06213A", 0, 0, 1080, 1920, a=g)
            for i in range(60):
                x = (rnd(i)*1240+u*12) % 1240-80
                y = rnd(i, 2)*1920
                d.line("8FD6E0", 3, (x, y), (x+20, y-8, x+50, y+2), a=.22*g)
        R = mix(365, 205, ease(u, nho, manh+.2))
        # cùng tốc độ: góc quay tích lũy nhanh hơn khi bán kính nhỏ
        v = 520.
        t0 = quay+.1
        def goc(t):
            if t <= t0:
                return 0.
            n = 60
            dt = (t-t0)/n
            return sum(v*ease(t0+dt*(j+.5), t0, t0+.8)/mix(365, 205, ease(t0+dt*(j+.5), nho, manh+.2))*dt for j in range(n))
        q = -.5+goc(u)
        x, y = C[0]+R*cos(q), C[1]+R*sin(q)
        ring(d, "FFFFFF", 5, *C, mix(R, 300, g), a=.35*ease(u, quay, quay+.8))
        if u > nho:
            ring(d, "FFFFFF", 4, *C, 365, a=.18*(1-g))
        if g < 1:
            for i in range(7):
                z = q-.09*(i+1)*ease(u, quay+.2, quay+1)
                d.oval("F29AA8", C[0]+R*cos(z), C[1]+R*sin(z), 36-3*i, a=.12*(1-g))
            d.line("4A2C1A", 9, C, (x, y+5), a=.4*(1-g))
            d.line("FFF6DE", 7, C, (x, y), a=1-g)
            with d.group(x, y, q+pi/2):
                a = 1-g
                rrect(d, "3A2418", -58, -30, 124, 76, 16, a=.45*a)
                rrect(d, "FFC2C8/F08C9C/BF5A6E", -62, -38, 124, 76, 16, a=a)
                rrect(d, "7FC4E8/4A93C4", -62, -38, 50, 76, 16, a=a)
                d.line("FFF6DE", 8, (-6, -38), (-6, 38), a=a)
            # đầu ngón tay giữ dây
            with d.group(*C, a := 0):
                than(d, "8A5236", [(6, 8), (56, 150), (150, 420), (210, 900)], (62, 84, 130, 210), 1-g)
                than(d, "F3BE93", [(0, 0), (48, 146), (140, 420), (200, 900)], (56, 76, 120, 198), 1-g)
                d.oval("FFE3CC", -4, -8, 19, 15, a=1-g)
                than(d, "8A5236", [(-16, 10), (-34, 120), (20, 320), (150, 640)], (54, 80, 110, 130), 1-g)
                than(d, "FBCBA2", [(-20, 4), (-40, 116), (12, 318), (140, 640)], (48, 72, 100, 120), 1-g)
                d.oval("FFE3CC", -22, -4, 16, 14, a=1-g)
                d.line("D99A70", 4, (-66, 126), (-40, 138), (-8, 132), a=.6*(1-g))
        f = ease(u, keo, keo+.5)
        L = mix(120, 128, 0)*mix(1, 1.0, 0)+mix(0, 62, ease(u, nho, manh+.3))
        w = mix(15, 24, ease(u, nho, manh+.3))
        L = min(L, R-26)
        e = (x-(62)*cos(q), y-62*sin(q))
        arr(d, "D8412F" if g < .5 else CAM, w, e, (e[0]-L*cos(q)*.8, e[1]-L*sin(q)*.8), f=f, a=(1-g))
        if g > 0:
            voi(d, *C, 300, -1.9+(u-bien_)*.42, .95, 1, a=g)
            dash(d, "FFFFFF", 6, C, (C[0]+250*cos(-1.9+(u-bien_)*.42), C[1]+250*sin(-1.9+(u-bien_)*.42)), a=.55*g*(1-ease(u, bien_+1.6, bien_+2.6)))
            d.oval(CAM, *C, 15, a=g)
            ring(d, CAM, 5, *C, 30+10*sin(u*3), a=.7*g)
