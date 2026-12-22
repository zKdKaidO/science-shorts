from ..chung import *


def khung6(img, add, u, D):
    muoi, cat, ion_, chen, het, tan, pt = at(6, "lần này"), at(6, "Trong nước muối"), at(6, "có sẵn"), at(6, "Chúng có"), at(6, "cả mạng"), at(6, "Các thành phần"), at(6, "phân tán")
    if u < cat-.1:
        if u > muoi-.1:
            anh(img, "muoi.jpg", u, muoi-1.1, cat+1, STAN, focus=(.42, .5), zoom=(1.0, 1.08))
            with vector_layer(img) as d:
                mo_tren(d, 700, .62, "121A3A")
            return
        with vector_layer(img) as d:
            phong(d, u)
            y = mix(620, 1190, ease(u, .1, 1.5))
            tam(d, 540, y, 330, 360, u, 1, .5)
            coc(d, 540, 760, 640, 780, u)
        return
    M = mang()
    with vector_layer(img) as d:
        d.rect("2E4C7C/22386A/161F45", 0, 0, 1080, 1920)
        glow(d, "7FB8E8", 540, 1160, 700, .22)
        lan = np.interp(u, [chen, het+.8], [1.15, -.1])
        for i, (x, y, c, r) in enumerate(M):
            q = hypot((x-540)/420, (y-1160)/400)
            f = max(0, u-np.interp(lan, [-.1, 1.15], [het+.8, chen])) if False else 0
            t0 = np.interp(1.15-q, [0, 1.25], [chen, het+.8])
            f = ease(u, t0, t0+2.6)
            ang = atan2(y-1160+.1, x-540+.1)
            R = (110+190*rnd(i))*f
            X = min(1010, max(70, x+R*cos(ang)*.5+(rnd(i, 5)-.5)*240*f+14*f*sin(u*1.2+i)))
            Y = min(1780, max(700, y+R*sin(ang)*1.1+(rnd(i, 6)-.5)*260*f+14*f*cos(u+i)))
            soi(d, X, Y, r+(rnd(i, 7)-.5)*3*f, 1-.12*f, c, u*(.3+.7*f), i)
        for i in range(5):
            for j in range(5):
                for dx, dy in ((1, 0), (0, 1)):
                    if i+dx > 4 or j+dy > 4:
                        continue
                    X, Y = 170+185*(i+dx/2), 830+165*(j+dy/2)
                    q = hypot((X-540)/420, (Y-1160)/400)
                    t0 = np.interp(1.15-q, [0, 1.25], [chen, het+.8])
                    noi(d, X, Y, 1-ease(u, t0-.2, t0+.25))
        n = 34
        for i in range(n):
            c = DUONG if i % 2 else AM
            s = -1 if rnd(i, 9) < .5 else 1
            f = ease(u, ion_-.3+1.2*rnd(i), chen+1.4+2.0*rnd(i))
            tx, ty = 110+860*rnd(i, 1), 720+1040*rnd(i, 2)
            X = mix(540+s*(620+200*rnd(i, 3)), tx, f)+16*sin(u*1.7+i)
            Y = ty+16*cos(u*1.4+i*2)
            ion(d, X, Y, c, 1, ease(u, ion_-.4, ion_))
