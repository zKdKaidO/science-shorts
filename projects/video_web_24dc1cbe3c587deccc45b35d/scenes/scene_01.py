from ..chung import *


def khung1(img, add, u, D):
    not_, minh, cuon = at(1, "đúng một nốt"), at(1, "Mình có"), at(1, "cuộn gọn")
    g = ease(u, minh-.3, minh+.5)
    with vector_layer(img) as d:
        phong(d, u)
        chu = 1.05
        t = u % chu
        nh = ease(t, 0, .08)*(1-ease(t, .30, .5))
        if g < 1:
            with d.group(-1150*g, 0):
                dan(d, 235, 1370, .98, nh)
                for k in range(3):
                    r = ((u-.08) % chu+k*chu)*420
                    if u-.08 > k*chu and r < 1000:
                        d.line(SONG, 15, *arc(270, 1330, 70+r, -.85, .85), a=.95*(1-r/1000))
                # rèm lụa nhìn chính diện, trong mờ
                for i in range(7):
                    x = 610+66*i
                    P = [(x+10*sin(y*.006+u*1.3+i)+7*sin(u*6+i)*exp(-t*2), y) for y in range(690, 1610, 40)]
                    d.line(LUA, 72, *P, a=.42)
                    d.line("FFE0EA", 9, *[(px-24, py) for px, py in P], a=.55)
                d.line("D8A860", 22, (560, 684), (1080, 684))
        if g > 0:
            with d.group(1150*(1-g), 0):
                f = ease(u, cuon-.6, cuon+.7)
                c = "F2B48C"
                o = tone(c, -.55)
                for cc, e in ((o, 14), (c, 0)):
                    than(d, cc, [(540, 1960), (540, 1780), (540, 1620)], (240+e, 236+e, 270+e))
                    for i in range(4):
                        q = -pi/2+(i-1.5)*mix(.24, .12, f)
                        bx, by = 540+(i-1.5)*70, 1540
                        L = (190, 225, 215, 175)[i]*mix(1, .70, f)
                        than(d, cc, [(bx, by), (bx+L*.55*cos(q), by+L*.55*sin(q)), (bx+L*cos(q), by+L*sin(q))], (80+e, 76+e, 62+e))
                    d.oval(cc, 540, 1610, 160+e/2, 130+e/2)
                    than(d, cc, [(400, 1660), (320, 1570), (mix(270, 350, f), 1470)], (90+e, 84+e, 66+e))
                if f < 1:
                    P = []
                    for i in range(25):
                        t = i/24
                        P.append((mix(220, 860, t)*(1-f)+(540)*f+(1-f)*0, 1150+300*f+60*sin(t*7+u*2.4)*(1-f)))
                    U = [(x, y-190*(1-f)) for x, y in P]
                    d.shape(LUA, *U, *P[::-1], a=.80*(1-f*.5))
                    for k in range(5):
                        d.line("FFE0EA", 7, *[(x, y-(30+36*k)*(1-f)) for x, y in P], a=.5*(1-f))
                if f > .3:
                    a = ease(f, .3, 1)
                    d.oval("8A3A58", 540, 1500, 138*a, 100*a)
                    d.oval(LUA, 540, 1494, 130*a, 92*a)
                    for k in range(4):
                        ring(d, "FFE0EA" if k % 2 else "C8688C", 9, 540, 1494, (108-26*k)*a, (74-18*k)*a, a=.9, a0=k)
