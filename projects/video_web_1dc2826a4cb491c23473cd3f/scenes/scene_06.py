from ..chung import *


def khung6(img, add, u, D):
    luot, nhom, so, neu, hai, doi, khac = at(6, "Khi vệ tinh"), at(6, "nhóm dưới biển"), at(6, "rồi so với"), at(6, "Nếu cách tính"), at(6, "hai bên"), at(6, "Đợi lâu"), at(6, "một khối nước khác")
    tr = ease(u, doi-.2, khac+1)
    with vector_layer(img) as d:
        bg(d, "0A2448/2C7CA8/8CD0DC")
        k = ease(u, so-.3, so+.4)*(1-ease(u, doi-.5, doi))
        X = mix(1300, 540, ease(u, luot-.4, nhom))
        X = mix(X, -320, ease(u, doi-.3, doi+1.2))
        d.shape(NGOC, (X-10, 880), (X+10, 880), (X+200, 1440), (X-200, 1440), a=.22*ease(u, luot, luot+.6))
        with d.group(X, 790, -.05, .72):
            vt(d)
        song_bien(d, u, 1440, vet=mix(540, -420, tr))
        if tr > 0:
            for i in range(12):
                d.oval("8A7ADC", mix(1500, 540, tr)+(i-6)*52, 1500+30*sin(i*2), 120, 44, a=.16, k=3)
            for i in range(4):
                y = 1590+60*i
                arr(d, "FFFFFF", 12, (760+60*(i % 2), y), (560+60*(i % 2), y), a=win(u, doi, D+1, .4)*.8)
        with d.group(430, 1452, .014*sin(u*1.3), .84*ease(u, -.4, .4)):
            tau(d)
        y = mix(1200, 1370, ease(u, nhom, nhom+.9))
        e = ease(u, nhom-.2, nhom+.3)
        d.line("06283E", 14, (610, 1370), (800, 1190), a=e)
        with d.group(800, y-20, .03*sin(u*2)):
            if e > 0:
                may_do(d)
        if k > 0:
            f = ease(u, neu, hai+.6)
            rrect(d, "04101E", 70, 900, 940, 268, 36, a=.9*k)
            for c, lech, n in (("8CE8FF", (1-f), 0), (NGOC, 0, 1)):
                P = []
                for i in range(61):
                    t = i/60
                    v = pho(t, 1)+lech*(.10+.42*exp(-t*3))+.012*sin(t*40)*(n == 0)
                    P.append((110+860*t, 1142-196*v))
                d.line(c, 13, *P, a=k)
            e = ease(u, hai+.6, hai+1.)*k
            d.line("FFFFFF", 20, (850, 970), (886, 1010), (950, 930), a=e)
