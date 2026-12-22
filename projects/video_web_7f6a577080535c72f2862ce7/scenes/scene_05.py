from ..chung import *


def khung5(img, add, u, D):
    tron, chia, tren, duoi, noi_, lay, kho, tam_ = at(5, "Hai thành"), at(5, "tự chia"), at(5, "Phía trên"), at(5, "bên dưới"), at(5, "các điểm"), at(5, "Nhóm nghiên"), at(5, "làm khô"), at(5, "một tấm trong")
    X, Y, W, H = 270, 860, 540, 640
    ra = ease(u, lay-.2, lay+.9)
    with vector_layer(img) as d:
        phong(d, u)
        a = 1-ra
        if a > 0:
            with d.group(0, 0, 0, 1):
                f = ease(u, tron-.3, chia-.3)
                top = Y+H-20-(H-130)*max(.12, f)
                s = ease(u, chia-.2, tren+.6)
                w = win(u, tron-.4, chia-.4, .3)
                for x, c, r in ((400, HONG, -.5), (680, BAC, .5)):
                    d.line(c, 24, (x, 690), (x+(540-x)*.35, top), a=.85*w)
                    with d.group(x+r*70, 670, -r*1.4):
                        rrect(d, "FFFFFF", -40, -120, 80, 190, 24, a=.35*max(w, .0))
                        d.rect(c, -32, -50, 64, 112, a=.8*w)
                gi = mix(top, Y+H*.60, s)
                P = [(X+16+(W-32)*i/24, top+5*sin(i*.9+u*2)) for i in range(25)]
                Q = [(X+16+(W-32)*i/24, gi+(7*sin(i*.7+u*1.4))*s) for i in range(25)]
                tr = blend("CDB7DE", "BFE3EE", s)
                d.shape(tr, *P, (X+W-16, Y+H-16), (X+16, Y+H-16), a=mix(.75, .40, s)*a)
                d.shape("FFD9A0/E8A87A", *Q, (X+W-16, Y+H-16), (X+16, Y+H-16), a=.92*s*a)
                d.line("FFFFFF", 6, *P, a=.9*a)
                d.line("FFF6D0", 8, *Q, a=s*a)
                # giọt đặc chìm xuống
                for i in range(34):
                    x = X+50+(W-100)*rnd(i)
                    y0 = top+40+rnd(i, 1)*(Y+H-top-90)
                    yy = mix(y0, gi+40+rnd(i, 2)*(Y+H-gi-90), ease(u, chia-.3+.5*rnd(i, 3), chia+1+.5*rnd(i, 3)))
                    d.oval("FFE2B0", x+8*sin(u*2+i), yy, 9+9*rnd(i, 4), a=.7*a*ease(u, chia-.9, chia)*(1-.7*s))
                e = ease(u, noi_-.3, noi_+.5)
                for i in range(12):
                    x, y = X+80+(W-160)*((i % 4)+.5*(i//4 % 2))/3.5, gi+60+62*(i//4)
                    soi(d, x, y, (0 if i % 2 else pi/2)*.7+.3, .55, HONG if i % 2 else BAC, u*.6, i, e*a, dau=False)
                    noi(d, x+40, y+10, e*a, .7)
                d.line("FFFFFF", 16, (X, Y), (X, Y+H), (X+W, Y+H), (X+W, Y), a=.85*a)
                d.line("9FDDEC", 6, (X, Y), (X, Y+H), (X+W, Y+H), (X+W, Y), a=a)
                arr(d, "FFFFFF", 12, (900, gi+90), (X+W+16, gi+90), f=ease(u, duoi, duoi+.5), a=a)
        if ra > 0:
            k = ease(u, kho-.3, tam_+.5)
            cong = .9*sin(max(0, u-tam_-.8)*4.2)*exp(-max(0, u-tam_-.8)*.8)*(u > tam_+.8)
            y0 = mix(1360, 1150, ra)
            ww, th = mix(230, 390, k), mix(120, 26, k)
            T = [(540-ww+2*ww*i/20, y0-cong*110*(1-((i-10)/10)**2)-th/2+(0 if k > .9 else 14*(1-k)*sin(i*.9+u*2))) for i in range(21)]
            B = [(x, y+th) for x, y in T]
            c = blend("F0B884", "FFF2C8", k)
            shade(d, 540, 1440, 420, 40, .5)
            d.shape(c, *T, *B[::-1], a=mix(.95, .62, k)*ra)
            d.line("FFFFFF", 8, *T, a=ra)
            d.line("C98A3A", 6, *B, a=.8*ra)
            for i in range(9):
                f = (u*.6+i/9) % 1
                x = 220+80*i
                P = [(x+14*sin(j*.8+u*3+i), y0-70-260*f-20*j) for j in range(7)]
                d.line("DCEBFF", 7, *P, a=.55*win(u, kho-.4, tam_+.6, .4)*(1-f))
