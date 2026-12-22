from ..chung import *


def khung7(img, add, u, D):
    dc, bay, chi, man, ngo = at(7, "đối chiếu"), at(7, "bảy loài"), at(7, "chỉ cá"), at(7, "màn giăng"), at(7, "Điều đó")
    dai = (1.42, 1.28, .98, .92, .78, .70, .62)
    with vector_layer(img) as d:
        bien(d, u, .4)
        g = ease(u, chi-.2, chi+1.0)
        m = ease(u, ngo, ngo+1)
        for i in range(7):
            y = 690+134*i
            gu = i == 2
            a = (1-.62*g+.22*m) if not gu else 1-ease(u, chi+.3, chi+1.1)
            x = 720-60*(i % 2)+16*sin(u*.8+i)
            k = pop(u, bay-.9+.14*i) if u < bay+2 else 1
            c = ("20394A", "3E6074", "7FA3B3") if not gu else ("20394A", blend("3E6074", "5FB8AE", g), blend("7FA3B3", "E0FFF8", g))
            h = win(u, dc+.2+.16*i, dc+.9+.16*i, .2)
            if h > 0:
                glow(d, "8FF3DF", x-120, y, 210, .55*h)
            if a > .02:
                s = dai[i]*.72
                voi(d, x-130+215*s, y+30000, 30000, -pi/2+.0001, s*(1 if u > 1 else mix(.94, 1, u)), 1, a=a*mix(.82, 1, min(1, max(0, k))), mau=c, tay=1. if gu else .38)
        if g > 0:
            C = (560, 1060)
            R = 250
            q = -1.3+(u-chi-.4)*.85
            f = max(0, min(5.7, (u-chi-.9)*.85))
            d.oval("031427", *C, 470, a=.42*g, k=3)
            for i in range(34):
                z = i/34*5.8
                if z < f-.6:
                    ve_bot(d, C[0]+R*cos(-1.3+z), C[1]+R*sin(-1.3+z), 12+18*min(1, (f-z)/2), g, i)
            voi(d, *C, R, min(q, -1.3+5.75), .86, 1, a=g, vay=.8, sang=.7, mau=("20394A", "4E8E92", "C8F5EC"))
        if m > 0:
            for i in range(3):
                f = ((u-ngo)*.3+i/3) % 1
                ring(d, "8FF3DF", 5, 220+300*i, 1530-60*(i % 2), 30+110*f, 12+40*f, a=.6*m*(1-f))
