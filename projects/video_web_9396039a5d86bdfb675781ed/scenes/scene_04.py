from ..chung import *


def khung4(img, add, u, D):
    go, nhac_, song, dung = at(4, "Những chỗ"), at(4, "Cát bị"), at(4, "Qua nhiều"), at(4, "dừng tay")
    cao = np.interp(u, [0, go, nhac_, song, dung, D], [6, 12, 24, 52, 92, 94])
    het = ease(u, dung-.2, dung+1.2)
    v = cos(u*2.5)*(1-het)
    wl = 270
    Y = 1130
    with vector_layer(img) as d:
        d.rect("7FC3BE/3C8086/1F5560", 0, 0, 1080, 1920)
        glow(d, "E8FFF8", 540, 260, 700, .35)
        # mặt nước
        P = [(x, 300+(20*sin(x*.008-u*2.5)+7*sin(x*.03-u*4))*(1-het)) for x in range(-20, 1120, 20)]
        d.shape("4A2F3A", (-20, 0), *P, (1100, 0))
        d.line("F2FFFA", 8, *P)
        # đường nước lượn trên gợn
        for j in range(5):
            y0 = Y-150-95*j
            L = [(x, y0-(gon(x+wl/2, wl, cao))*exp(-j*.6)) for x in range(-20, 1120, 18)]
            d.line("DFFBF4", 4, *L, a=(.26-.03*j)*(1-.6*het))
            for i in range(6):
                x = (i*210+j*70+170*sin(u*2.5)/2.5*(1-.12*j)*(1-het)*2) % 1200-60
                y = y0-gon(x+wl/2, wl, cao)*exp(-j*.6)
                s = 1 if v > 0 else -1
                w = abs(v)*(1-.1*j)
                if w > .12:
                    arr(d, "FFFFFF", 7, (x-s*36*w, y), (x+s*40*w, y), a=.75*w)
        day_cat(d, Y, wl, cao, pha=wl/2)
        # xoáy sau mỗi sống
        m = ease(u, nhac_, nhac_+.6)*(1-het)
        for i in range(-1, 5):
            cx = i*wl+wl/2
            s = 1 if v > 0 else -1
            x, y = cx+s*78, Y-cao*.62-18
            r = 20+.40*cao
            for k in range(9):
                q = u*5*s+k*.7
                rr = r*(.45+.6*(k % 3)/2)
                d.oval("FFDFAE", x+rr*cos(q), y+rr*.8*sin(q)-6, 6, a=m*abs(v)*.95)
            carr(d, CAM, 7, x, y, r, -2.4*s, 1.6*s, f=min(1, abs(v)*1.6), a=m*abs(v))
        e = ease(u, dung+.8, dung+1.6)
        for i in range(5):
            glow(d, "FFE2B8", i*wl+wl/2-wl, Y-cao+10, 90, .55*e*ease(u, dung+.8+.2*i, dung+1.4+.2*i))
