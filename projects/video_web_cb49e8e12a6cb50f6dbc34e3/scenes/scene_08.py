from ..chung import *


def khung8(img, add, u, D):
    hoi, chi, dieu, noi, nhung, ngoai = at(8, "Lần này"), at(8, "mình sẽ chỉ"), at(8, "Điều đã"), at(8, "nơi vừa kịp"), at(8, "Những phân tử"), at(8, "ở ngoài đó")
    g = ease(u, chi-.3, chi+.6)
    h = ease(u, nhung-.3, nhung+.6)
    X, Y = 540, 1200
    Q = (X+215, Y-150)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                bien_(d, u, 1600)
                giong(d, 540, 1535, .5, choc(u, 1))
                f = .8+.2*sin(u*11)
                w = ((u-hoi)*.55) % 1 if u > hoi else 1
                vanh(d, 540, 1000, 440*w, 128*w, f*min(1, w*4), 18)
                tua(d, 540, 1100, .82, f)
                ngam(d, 540, 1190, 1000, 1000, .45)
        if g > 0 and h < 1:
            with d.group(Q[0]+1150*(1-g), Q[1], 0, 1+.9*h, anchor=Q):
                a = 1-h
                kinh(d, X, Y, 460, a)
                t = (u-noi) % 2.4 if u > noi-.2 else -1
                r = 440*(t+.2)/1.5
                if 6 < r < 440:
                    vanh(d, X, Y, r, r, (1-ease(r, 380, 440))*a, 20)
                    hit = exp(-((r-262)/26)**2)
                    if hit > .05:
                        glow(d, "FFFFFF", *Q, 150, hit*a)
                cham(d, *Q, u, 1-h, 1.15)
                ring(d, NGOC, 9, *Q, 62+4*sin(u*5), a=ease(u, chi+.4, chi+.9)*a)
        if h > 0:
            # mép vòng: phân tử đứng yên, sáng khi xung đi qua
            C = (540, 2150)
            t = ((u-nhung)*.62) % 1.35
            for j in range(4):
                for i in range(9):
                    r = 640+185*j
                    b = -pi/2+(i-4+.5*(j % 2))*178/r
                    x, y = C[0]+r*cos(b), C[1]+r*sin(b)
                    if not -80 < x < 1160:
                        continue
                    q = t*980-(r-560)
                    s = min(1, max(0, q/40))*exp(-max(0, q-60)/170) if q > 0 else 0
                    if u > ngoai and j == 3:
                        s = max(s, .85*ease(u, ngoai, ngoai+.5))
                    nito(d, x, y, b+pi/2+.3*sin(i*3+j), .70*h, s)
            r = 560+t*980
            if r < 1330:
                P = arc(*C, r, -pi/2-.62, -pi/2+.62, n=30)
                d.line("E0F2FF", 9, *P, a=.6*h*(1-ease(r, 1230, 1330)))
