from ..chung import *


def khung6(img, add, u, D):
    muon, neu, luot, chi, nhin = at(6, "Muốn gió"), at(6, "bị đậy"), at(6, "gió chỉ"), at(6, "Chi tiết"), at(6, "nhìn lên")
    g = ease(u, neu-.3, neu+1.1)
    mo = ease(u, nhin-.2, nhin+1.2)
    Y, M = 1560, 900
    yen = 1-g+g*mo
    with vector_layer(img) as d:
        troi(d, u, 930)
        nuoc(d, u, M, Y+30, bien=10*max(.03, yen))
        for j in range(4):
            for i in range(7):
                r = (30-6.5*j)*yen
                x = i*170+30+j*20
                y = M+90+j*125
                if r > 1:
                    q = u*4.2-x*.02
                    ring(d, "DFFBF4", 3, x, y, r, a=.35)
                    d.oval("FFFFFF", x+r*cos(q), y+r*sin(q), 7, a=.8)
        if g > 0:
            L = 1110*g
            R = L-1110*mo*.62
            d.shape("FFFFFF/CFE6E8/90BAC4", (-20, M-34), (R, M-34), (R-14, M+44), (R-70, M+66), (-20, M+62), a=.98)
            d.line("FFFFFF", 7, (-20, M-32), (R, M-32))
            for i in range(12):
                x = 95*i+20
                if x+40 < R:
                    d.line("8DB4BE", 4, (x, M-26), (x+24, M+12), (x+6, M+54), a=.65)
        gio(d, u, M-60, ease(u, muon-.5, muon+.3), 7, v=560)
        w = win(u, luot, chi, .4)
        for i in range(3):
            arr(d, "FFFFFF", 12, (120+300*i+20*sin(u*3), M-86), (300+300*i+20*sin(u*3), M-86), a=w)
        day_cat(d, Y, 100, 32)
        for i in range(26):
            x = rnd(i)*1080+30*sin(u*2.6)*yen
            d.oval("FFE2B8", x, Y-34-16*rnd(i, 1)*abs(cos(u*2.6))*yen, 5, a=.85)
        c = ease(u, chi, chi+.6)
        for i in range(12):
            glow(d, NUOC, 100*i, Y-26, 50, .55*c)
        k = ease(u, nhin-.7, nhin+.7)
        if k > 0:
            top = mix(Y-40, M+10, k)
            d.shape("DFFFF6", (700, Y-30), (760, Y-30), (mix(760, 1010, k), top), (mix(700, 520, k), top), a=.30)
            arr(d, "FFFFFF", 14, (735, Y-60), (760, M+90), f=k)
