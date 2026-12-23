from ..chung import *


def khung5(img, add, u, D):
    lo, chay, di, them, de, luot = at(5, "có một lò"), at(5, "Khi vật"), at(5, "đầu in đi"), at(5, "rồi đặt"), at(5, "Bạn để ý"), at(5, "mỗi đường")
    z = ease(u, de-.4, de+.8)
    L = 13
    p = np.interp(u, [0, chay, de-.3], [1.0, 2.0, L])
    s, H = 170, 300
    bx, by = 540, 1610
    with vector_layer(img) as d:
        d.rect("4A2A2E/6A3A34/3A2220", 0, 0, 1080, 1920)
        glow(d, "FF9A4A", 540, 820, 620, .30)
        with d.group(540, 1500, 0, mix(1, 2.1, z), anchor=(mix(540, 560, z), mix(1500, 1610, z))):
            d.rect("2A2A32/1A1A20", -400, by-20, 1900, 700)
            d.rect("8A8A96", -400, by-20, 1900, 8)
            m = int(p)
            V = [(x*s, y*s*.42) for x, y in vien8()]
            hl = H/L
            ptip = None
            for i in range(m+1):
                f = 1 if i < m else p-m
                if f <= 0:
                    continue
                y = by-hl*i-12
                Q = [(bx+px, y+py) for px, py in V]
                Q.append(Q[0])
                tuoi = p-i
                n = ease(tuoi, .4, 3.2)
                c = blend("FF7A2A", KINH, n)
                R_ = part(Q, f)
                if i == 0 or n > .9:
                    d.shape(tone(c, -.2), *Q, a=.16)
                d.line(tone(c, -.45), hl*1.15, *R_, a=.9)
                d.line(c, hl*.80, *R_, a=.95)
                d.line(tone(c, .6), hl*.20, *[(x, yy-hl*.22) for x, yy in R_], a=.8)
                ptip = R_[-1]
            if z < 1 and ptip:
                a = 1-z
                x, y = ptip
                # lò và vòi in
                d.shape("1A1A20", (x-190, 640), (x+190, 640), (x+190, y-330), (x+40, y-120), (x+22, y-34), (x-22, y-34), (x-40, y-120), (x-190, y-330), a=a)
                d.shape("9AA0AC/6A707C", (x-178, 640), (x+178, 640), (x+178, y-334), (x+30, y-126), (x+15, y-42), (x-15, y-42), (x-30, y-126), (x-178, y-334), a=a)
                k = .8+.2*sin(u*5)
                yy = y-340
                d.shape("FFF0B0/FF9A3A/F0602A", (x-130, 700), (x+130, 700), (x+130, yy), (x+22, y-150), (x-22, y-150), (x-130, yy), a=a)
                glow(d, "FFC05A", x, yy-40, 210*k, .6*a*ease(u, lo-.3, lo+.3))
                d.line("FF8A2A", 19, (x, y-44), (x, y), a=a)
                glow(d, "FFB04A", x, y, 90, .8*a)
        if z > .9:
            e = ease(u, luot-.3, luot+.2)
            f = ((u-de-.7)*.55) % 1
            i = 5+int((u-de-.7)*.55)
            y = (by-hl*min(L-1, i)-12-1610)*2.1+1500
            Q = [((bx+px-560)*2.1+540, y+py*2.1) for px, py in V]
            Q.append(Q[0])
            d.line("FFFFFF", 13, *part(Q, f), a=.9)
            d.oval("FFF0C0", *on(Q, f), 21)
