from ..chung import *


def khung5(img, add, u, D):
    hat, tai, gio, lieu, cach = at(5, "hất nhanh"), at(5, "Tai người"), at(5, "Giờ thay vì"), at(5, "Liệu có thể"), at(5, "cách nhau")
    boc = at(5, "bọc một lớp")
    def cu_lon(t):
        # áp suất kiểu nhảy dựng rồi tụt dần rồi nhảy về
        if t < .18 or t > .82:
            return 0.
        return 1-2*(t-.18)/.64
    def bac(t):
        P = [(0, 0), (.08, 0), (.09, .22), (.17, .22), (.18, .42), (.26, .42), (.27, .56), (.36, .5), (.62, -.5), (.70, -.56), (.71, -.42), (.79, -.42), (.80, -.22), (.88, -.22), (.89, 0), (1, 0)]
        return float(np.interp(t, [p[0] for p in P], [p[1] for p in P]))
    with vector_layer(img) as d:
        troi(d, u)
        # máy đo
        g = ease(u, gio-.3, gio+.5)*(1-ease(u, lieu-.5, lieu+.3))
        chu = 2.6
        t = ((u-hat+.2) % chu)/chu if u > hat-.2 else 0
        tr = ease(u, cach-.3, cach+1.0)
        v = (cu_lon(t)*(1-tr)+bac(t)*tr)
        with d.group(-1100*g, 0):
            kim(d, 540, 880, 215, .02*sin(u*4)+v*.85)
            # tai
            e = ease(u, tai, tai+.5)
            if e > 0:
                for q in range(3):
                    r = 250+((u*300+q*70) % 210)
                    d.line(DO if tr < .5 else XANH, 11, *arc(540, 880, r, -.45, .45), a=e*(1-(r-250)/210)*abs(v)**.3*.9)
            # đường ghi
            rrect(d, "0C1830", 80, 1180, 920, 470, 36, a=.82)
            d.line("6F8FB4", 5, (120, 1415), (960, 1415), a=.8)
            N = 150
            for fn, c, a in ((cu_lon, DO, 1-.62*tr), (bac, XANH, tr)):
                if a > .02:
                    P = [(130+820*i/N, 1415-175*fn(i/N)) for i in range(N+1)]
                    d.line(c, 12, *P, a=a*(.35 if u < hat-.2 else 1)*(ease(u, .2, .9)))
            if u > hat-.2:
                d.oval("FFFFFF", 130+820*t, 1415-175*v, 18)
        if g > 0:
            with d.group(1100*(1-g), 0):
                # động cơ bọc cách âm rồi gạch đi
                e = ease(u, boc-.2, boc+.8)
                rrect(d, "0C1830", 180, 960, 720, 330, 120)
                rrect(d, "D8E2EC/8FA2B8", 194, 974, 692, 302, 110)
                d.oval("0C1830", 240, 1125, 60, 140)
                for q in range(8):
                    r = q*pi/4+u*7
                    d.line("8FA2B8", 12, (240, 1125), (240+48*cos(r), 1125+122*sin(r)))
                d.shape("FFB454/FF6A4A", (886, 1050), (1060+30*sin(u*20), 1125), (886, 1200), a=.9)
                for q in range(9):
                    k = ease(e, q/12, q/12+.3)
                    rrect(d, "F0D890", 330+q*56, 940-30*(1-k), 46, 370+60*(1-k), 20, a=.92*k)
                e = ease(u, lieu-1.0, lieu-.6)
                d.line(DO, 30, (330, 900), (760, 1350), a=e)
                d.line(DO, 30, (760, 900), (330, 1350), a=e)
