from ..chung import *


def khung6(img, add, u, D):
    khac, cat, phang, gap, hai, may, dung = at(6, "mà mỗi khối"), at(6, "Cắt một"), at(6, "lúc còn"), at(6, "đến lúc gấp"), at(6, "hai mép"), at(6, "Máy tính"), at(6, "có thể gấp")
    g = ease(u, cat-.4, cat+.3)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                dai(d, u, y0=1160, f=1, lac_=3, day=False, khoa=0)
                i = int((u*1.6) % 8)
                e = ease(u, khac, khac+.3)
                for j in (i, i+1):
                    x = 540+(j-4)*112
                    ring(d, KHOA, 9, x, 1160+92*sin(j*.85+.4), 118, a=e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                f = ease(u, gap-.2, hai+.3)
                sua = ease(u, may+.8, dung+.6)
                m = mix(1.98, 1.0, f)
                y = 1180
                for i, x in enumerate((285, 795)):
                    sai = i == 1
                    ho = .55*f*(1-sua) if sai else 0
                    if f <= 0:
                        # miếng phẳng: ba cánh hình thoi quanh một đỉnh
                        for k in range(3):
                            q = tau*k/3-pi/2+(.16 if sai and k == 2 else 0)
                            w = tau/6-(.10 if sai and k == 2 else 0)
                            P = [(x, y), (x+150*cos(q-w), y+150*sin(q-w)), (x+215*cos(q), y+215*sin(q)), (x+150*cos(q+w), y+150*sin(q+w))]
                            v = ease(u, cat-.1+.25*k, cat+.5+.25*k)
                            d.shape(NHOM, *P, a=.9*v)
                            d.line("2A1A26", 5, *P, P[0], a=v)
                            dash(d, "6A7480", 5, P[0], P[2], a=v)
                    else:
                        kieng(d, x, y, 225, m, .9, ho=ho, khoa=sua if sai else ease(f, .8, 1))
                    if sai and f > .6 and sua < 1:
                        e = ease(u, hai-.3, hai+.2)*(1-sua)
                        p = chieu3((.52, .28, -.45), .9)
                        ring(d, "FF8A7A", 13, x+20, y-40, 125+9*sin(u*7), a=e)
                k = ease(u, may-.2, may+.4)
                if k > 0:
                    y0 = 1500
                    rrect(d, "1A0E18", 250, y0, 580, 250, 26, a=k)
                    rrect(d, "2E4A58", 264, y0+14, 552, 222, 16, a=k)
                    t = sua
                    P = [(330, y0+190), (560, y0+190)]
                    q = mix(-.62, -.95, t)
                    d.line(NHOM, 13, *P, a=k)
                    d.line(blend("FF8A7A", KHOA, t), 13, (330, y0+190), (330+230*cos(q), y0+190+190*sin(q)), a=k)
                    dash(d, KHOA, 6, (330, y0+190), (330+230*cos(-.95), y0+190+190*sin(-.95)), a=k)
                    d.line(KHOA, 6, *arc(330, y0+190, 84, 0, q), a=k)
                    d.line(KHOA, 22, (640, y0+130), (685, y0+175), (765, y0+70), a=ease(t, .8, 1))
