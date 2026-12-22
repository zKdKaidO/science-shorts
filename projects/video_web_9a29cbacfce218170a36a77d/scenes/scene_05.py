from ..chung import *


def khung5(img, add, u, D):
    mo_, giu, khep, nhot, dt, phong_, cham = at(5, "Khi mũ"), at(5, "đủ để giữ"), at(5, "Chiếc mũ khép"), at(5, "con mồi"), at(5, "Cũng chính"), at(5, "phóng đi"), at(5, "Còn lúc")
    m = np.interp(u, [0, mo_, mo_+.9, khep, khep+.35, dt, dt+.8, phong_-.35, phong_], [.35, .35, 1.15, 1.15, .05, .05, 1.05, 1.05, .05])
    # phóng lùi theo hướng đuôi
    v = ease(u, phong_-.1, phong_+.9)*(1-ease(u, cham-.3, cham+.9))
    tha = ease(u, cham, cham+.9)
    x = 500-330*v+60*sin((u-cham)*.6)*tha
    y = 1200+40*sin(u*.9)*tha
    with vector_layer(img) as d:
        bien(d, u, .34)
        glow(d, "FFE6A0", 640, 1180, 640, .12)
        s = 1.28
        a_ = 1-ease(u, cham-.3, cham+.4)
        n = 9
        for i in range(n):
            trong = i < 5
            f = ease(u, giu-.2+.1*i, khep+.1)
            ax = 900+120*rnd(i)-30*sin(u*1.3+i)
            ay = 980+400*rnd(i, 1)+20*sin(u*1.7+i*2)
            if trong:
                tx = x+s*(112+26*(i % 3))+4*sin(u*9+i)
                ty = y+s*(-24+17*i-10)*.9+4*cos(u*8+i)
                X, Y = mix(ax, tx, f), mix(ay, ty, f)
            else:
                X, Y = ax+60*ease(u, khep, khep+1), ay
            with d.group(X, Y, .4*sin(u*2+i), .72 if trong else .85):
                than(d, "FF6A4A", [(-30, 6), (-6, -4), (20, 0)], (10, 21, 15), a_)
                than(d, "FFC0A0", [(-24, 1), (-4, -8), (14, -4)], (4, 8, 5), a_)
                for j in range(4):
                    d.line("FFA890", 4, (-14+10*j, 6), (-20+10*j, 20+4*sin(u*14+j)), a=a_)
                d.line("FFA890", 3, (24, -4), (52, -18), a=a_)
                d.oval("1A0A0A", 22, -3, 3.5, a=a_)
        sen(d, x, y, -.06+.10*tha*sin(u*.8), s, u, m if u < cham else .55+.2*sin(u*1.3), 1, uon=.12+1.1*tha)
        e = win(u, phong_-.1, phong_+1.2, .15)
        if e > 0:
            for i in range(9):
                f = ((u-phong_+.1)*1.3+i*.11) % 1
                yy = y+(i-4)*36
                X = x+290+420*f
                d.line("BFF4FF", 9, (X, yy+(i-4)*22*f), (X+90, yy+(i-4)*30*f), a=e*(1-f))
            arr(d, "FFE6A0", 22, (x+60, y+320), (x-240, y+320), a=e)
        if tha > 0:
            for i in range(6):
                yy = 1000+110*i
                t = (u*.16+rnd(i)) % 1.3
                P = [(1180-1400*t+30*j, yy+16*sin(j*.5+i+u)) for j in range(9)]
                d.line("9FD8E8", 6, *P, a=.35*tha)
