from ..chung import *


def khung6(img, add, u, D):
    phong, tu, kinh_, khi, hat, va, loe = at(6, "một cú phóng điện"), at(6, "Từ đó"), at(6, "Thay tấm kính"), at(6, "Khi xung tới"), at(6, "các hạt mang điện"), at(6, "Qua những"), at(6, "rồi lóe")
    g = ease(u, khi-.3, khi+.6)
    with vector_layer(img) as d:
        nen(d, u)
        S0 = (540, 1500)
        if g < 1:
            with d.group(540, 860, 0, 1+1.6*g, anchor=(540, 860)):
                a = 1-ease(g, .55, 1)
                e = ease(u, kinh_-.2, kinh_+.8)
                V = [(x, 792+62*((x-540)/560)**2) for x in range(-20, 1110, 40)]
                d.shape("B06AD8", *V, *[(x, y+104) for x, y in V[::-1]], a=.40*e*a)
                for i in range(90):
                    x = 1080*rnd(i, 3)
                    d.oval("D8B8FF", x, 838+80*rnd(i, 4)-46*(1-((x-540)/560)**2), 5, a=.7*e*a)
                bien_(d, u, 1640)
                giong(d, 540, 1590, .62, choc(u, 0) if u > phong-.2 else .1)
                e = ease(u, tu-.1, tu+.3)
                for i in range(5):
                    r = (u*330+i*150) % 750
                    P = arc(*S0, r+40, -pi*.86, -pi*.14, n=40)
                    d.line("8AC8FF", 30, *P, a=.16*e*a*(1-r/750))
                    d.line("E0F2FF", 9, *P, a=.9*e*a*(1-r/800))
                cham(d, *S0, u, win(u, 0, tu+.6, .3), .9)
        if g > 0:
            b = ease(g, .5, 1)
            # phóng lớn lớp khí: phân tử đứng yên, hạt điện rung
            for i in range(50):
                d.rect("5A2E7A", 0, 560+9*i, 1080, 1360-9*i, a=.0095*b)
            for i in range(9):
                x, y = 210+330*(i % 3)+(50 if (i//3) % 2 else -30), 900+290*(i//3)
                t0 = va+.45*((i*4) % 9)/3
                s = max(0, min(1, (u-t0)*6))*exp(-max(0, u-t0-.5)*.9) if u > t0 else 0
                s = max(s, exp(-((u-loe-.12*(i % 4)) % 1.5)*2.4) if u > loe else 0)
                nito(d, x, y, i*.7, .92*b, s)
            for i in range(12):
                k = ease(u, hat-.4, hat+.4)
                A = 26+90*k
                x = 120+280*(i % 4)+A*sin(u*(5+4*k)+i*1.9)
                y = 770+330*(i//4)+A*.6*cos(u*(6+3*k)+i*2.7)
                d.line("8AE0FF", 9, (x-A*.5*cos(u*(5+4*k)+i*1.9), y), (x, y), a=.45*b*k)
                d.oval("060A1E", x, y, 27, a=b)
                d.oval("5AC8FF", x, y, 21, a=b)
                d.line("FFFFFF", 6, (x-11, y), (x+11, y), a=b)
            for i in range(3):
                yy = 1900-((u-khi)*520+i*430) % 1290
                d.line("E0F2FF", 10, *[(x, yy+((x-540)/540)**2*70) for x in range(-20, 1110, 40)], a=.55*b*(1-ease(u, va-.3, va+.4)))
