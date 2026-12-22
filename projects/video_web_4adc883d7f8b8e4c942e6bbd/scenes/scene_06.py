from ..chung import *


def khung6(img, add, u, D):
    may, mau_, oxy, tu, to, bong_, cat_ = at(6, "máy chụp"), at(6, "dòng máu"), at(6, "mức oxy"), at(6, "Từ đó"), at(6, "Mình thử"), at(6, "những nơi thiên về quả"), at(6, "những nơi thiên về dòng")
    g = ease(u, mau_-.7, mau_+.1)
    with vector_layer(img) as d:
        nen(d, u, "3A4E8A/2C3468/1A1C40")
        if g < 1:
            with d.group(0, 0, 0, 1):
                a = 1-g
                d.oval("0E1026", 560, 1560, 470, 60, a=.5*a)
                rrect(d, "0E1026", 150, 740, 790, 800, 190, a=a)
                rrect(d, "F0F2FA/B8C0D8", 162, 752, 766, 776, 180, a=a)
                d.oval("0E1026", 545, 1130, 292, a=a)
                d.oval("8A96BC", 545, 1130, 278, a=a)
                d.oval("20264E/12142E", 545, 1130, 240, a=a)
                k = ease(u, may-.2, may+.5)
                for i in range(3):
                    f = (u*.7+i/3) % 1
                    ring(d, "8FE8FF", 9, 545, 1130, 246+20*f, a=k*(1-f)*a)
                # màn hình nhỏ trong lòng máy
                rrect(d, "0E1026", 440, 940, 210, 126, 14, a=a)
                rrect(d, "8FA8F0", 448, 948, 194, 110, 9, a=a)
                f = (u*.9) % 1
                qua_bong(d, 480+130*((u*.45) % 1), 1050-4*50*f*(1-f), 19, 0, 0, False, a)
                # người nằm, nhìn từ phía đầu
                d.oval("0E1026", 545, 1240, 92, 98, a=a)
                d.oval("F2B48C", 545, 1240, 82, 88, a=a)
                d.shape("3A2430", (460, 1250), (450, 1330, 640, 1330, 630, 1250), (600, 1300, 490, 1300, 460, 1250), a=a)
                rrect(d, "0E1026", 330, 1330, 430, 90, 26, a=a)
                rrect(d, "7A6AD0", 340, 1340, 410, 70, 20, a=a)
        if g > 0:
            x, y, s = 540, 1130, 1.25
            nao(d, x, y, s, g)
            # máu chảy từ thân não toả lên
            k = win(u, mau_-.2, to+.2, .5)
            for b, P in enumerate((((150, 310), (120, 140), (40, 0), (-120, -110), (-230, -120)), ((150, 310), (150, 120), (150, -20), (120, -170), (40, -240)), ((150, 310), (190, 100), (240, 0), (270, -90), (230, -190)))):
                Q = [(x+s*px, y+s*py) for px, py in smooth(P, 7)]
                f = ease(u, mau_-.2, oxy+.6)
                d.line("8A1A2E", 24, *part(Q, f), a=.8*k)
                d.line("F0405A", 15, *part(Q, f), a=k)
                for i in range(5):
                    t = (u*.35+i/5) % 1
                    if t < f:
                        px, py = on(Q, t)
                        d.oval("FFD0D8", px, py, 11, a=k)
            # hai màu ở phía sau não
            for t0, c, ds in ((max(to+.5, bong_-1.8), BONG, ((300, -110, 70), (170, 60, 62), (120, -190, 60))), (max(to+.9, cat_-1.8), CAT, ((210, -50, 62), (270, 40, 58), (190, -190, 52)))):
                for i, (px, py, r) in enumerate(ds):
                    f = ease(u, t0+.15*i, t0+.15*i+.7)
                    if f > 0:
                        V = [(x+s*(px+r*f*(1+.18*sin(3*q+i*2))*cos(q)), y+s*(py+r*f*.85*(1+.15*sin(4*q+i))*sin(q))) for q in [tau*j/36 for j in range(36)]]
                        d.shape(c, *V, a=.88)
                        d.line("FFFFFF", 5, *V, V[0], a=.65)
            e = ease(u, to+.6, to+1.1)
            if e > 0:
                qua_bong(d, 330, 1690, 62*e, 0, .3, False)
                for i in range(46):
                    q = rnd(i)*2-1
                    hat_cat(d, 760+92*q*e, 1684-78*(1-abs(q)**1.4)*rnd(i, 1)*e, 12, i, a=e)
