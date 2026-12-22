from ..chung import *


def khung4(img, add, u, D):
    toi, vat, bang_, vi, sau_ = at(4, "tối đến"), at(4, "Vật chất"), at(4, "lớp băng lạnh"), at(4, "Và có"), at(4, "ở dưới sâu")
    n = ease(u, toi-.6, toi+1.4)
    g = ease(u, bang_-.4, bang_+.7)
    Y = 1060
    with vector_layer(img) as d:
        d.rect(blend("F2A56A", "141B3A", n)+"/"+blend("FFD79A", "2B3560", n)+"/"+blend("C9764A", "0D1226", n), 0, 0, 1080, 1920)
        sy = mix(700, 1500, n)
        glow(d, "FFE9B0", 820, sy, 420, .8*(1-n))
        d.oval("FFF6D8", 820, sy, 74, a=1-.9*n)
        if n > .3:
            for i in range(50):
                d.oval("FFFFFF", rnd(i)*1080, rnd(i, 1)*1000, 2+2*rnd(i, 2), a=(n-.3)*.9*(.6+.4*sin(u*2+i)))
        # tường gạch
        if g < 1:
            d.rect("4A231C", 0, Y, 1080, 900)
            for r in range(13):
                for c in range(8):
                    x = c*158-(79 if r % 2 else 0)
                    k = rnd(r*9+c)
                    m = blend(blend("C4603C", "D9784A", k), "7A3A3A", .55*n)
                    d.shape(m, (x+5, Y+6+r*68), (x+152, Y+6+r*68), (x+152, Y+66+r*68), (x+5, Y+66+r*68))
                    d.line("FFD0A0", 4, (x+7, Y+9+r*68), (x+150, Y+9+r*68), a=.35*(1-.6*n))
            glow(d, AM, 540, Y+120, 640, .40*n)
        if g > 0:
            bang(d, 0, Y, 1080, 870, a=g)
            for i in range(4):
                d.line("FFFFFF", 4, (0, Y+190+190*i), (360, Y+175+190*i, 700, Y+215+190*i, 1080, Y+190+190*i), a=.22*g)
        # hơi ấm: từ mặt tường, rồi từ nhiều độ sâu trong băng
        a1 = ease(u, toi+.6, toi+1.6)*(1-ease(u, vi-.3, vi+.3))
        for i in range(6):
            f = (u*.42+i*.37) % 1
            x = 110+172*i
            song_am(d, u, x, Y-10-170*f, Y-150-170*f, 14, 60, a1*sin(pi*f)*.95, 8)
        a2 = ease(u, vi-.2, vi+.6)
        if a2 > 0:
            # sóng ngắn tắt trong băng, sóng dài lên được từ sâu
            for i in range(3):
                x = 170+130*i
                song_am(d, u, x, Y+300, mix(Y+300, Y+96, a2), 9, 30, .95*a2, 6, "D9541E", 80, tat=1.0)
            k = ease(u, sau_-.5, sau_+1.4)
            for i in range(3):
                x = 640+150*i
                y0 = Y+640
                glow(d, AM, x, y0, 90, .8*a2)
                song_am(d, u, x, y0, mix(y0, Y-240, max(.12*a2, k)), 26, 150, .95*a2, 11, AM, 110)
