from ..chung import *


def khung3(img, add, u, D):
    dh, sang, troi_, chieu, giu, neu, re = at(3, "chiếc đồng hồ"), at(3, "Giả sử"), at(3, "Mặt Trời"), at(3, "Chiều nay"), at(3, "bạn có còn"), at(3, "Nếu cứ"), at(3, "rẽ đi")
    g = ease(u, chieu-.3, chieu+1.0)
    with vector_layer(img) as d:
        d.rect(blend("F2D59C", "F0B77E", g)+"/"+blend("E3BE80", "D98F5E", g), 0, 0, 1080, 1920)
        for i in range(90):
            d.oval("B98A52", rnd(i)*1080, rnd(i, 1)*1920, 3+3*rnd(i, 2), a=.35)
        # biển bên trái
        P = [(250+26*sin(y*.006+u*.9)+14*sin(y*.017), y) for y in range(-20, 1960, 40)]
        d.shape(blend("3FA0AE", "3F7F9C", g), (-10, -20), *P, (-10, 1940))
        for k in range(3):
            d.line("FFFFFF", 9-2*k, *[(x-34*k-8*sin(u*1.3+k), y) for x, y in P], a=.8-.25*k)
        mo_tren(d, 800, .72, "0B2A36")
        # nhà ở cuối lối
        with d.group(660, 770):
            d.shape("7A2F22", (-92, 0), (0, -74), (92, 0))
            d.shape("F07A5C/C24E38", (-84, -4), (0, -68), (84, -4))
            d.rect("FFF3DC/E8CFA4", -66, -2, 132, 86)
            rrect(d, "8A5632", -18, 26, 36, 58, 5)
            d.rect("7FC4D8", -52, 18, 26, 26)
            d.rect("7FC4D8", 28, 18, 26, 26)
        # dấu chân thẳng về nhà
        X0 = 660
        di = ease(u, sang, troi_+1.2)
        cong = ease(u, neu, re+1.2)
        sun = mix2((150, 1010), (960, 1010), g)
        n = 11
        for i in range(n):
            f = i/n
            if f > max(.10, di):
                break
            y = 1660-70*i
            s = 1 if i % 2 else -1
            a = 1-.75*ease(u, neu, neu+.8)*(i > 3)
            shx = (X0-sun[0])/810*46
            d.oval("8A5A2E", X0+s*27+shx, y+6, 34, 11, a=.30*a)
            with d.group(X0+s*27, y):
                d.oval("9A6A38", 0, 0, 15, 24, a=a)
                d.oval("9A6A38", 0, 26, 12, 12, a=a)
        if cong > 0:
            # cố giữ nắng bên trái thì phải quay lưng lại nhà
            Q = smooth([(660, 1450), (680, 1330), (770, 1250), (880, 1300), (905, 1430), (900, 1620), (890, 1760)], 8)
            m = 13
            for i in range(m):
                f = i/(m-1)
                if f > cong:
                    break
                x, y = on(Q, f*.97)
                x2, y2 = on(Q, f*.97+.02)
                q = atan2(y2-y, x2-x)
                s = 1 if i % 2 else -1
                with d.group(x-s*25*sin(q), y+s*25*cos(q), q+pi/2):
                    d.oval("B23A2A", 0, 0, 15, 24)
                    d.oval("B23A2A", 0, 26, 12, 12)
        a = ease(u, troi_-.3, troi_+.3)
        mat_troi(d, *sun, 66, a, u)
        dash(d, "FFFFFF", 6, (sun[0]+(100 if g < .5 else -100), sun[1]+20), (X0+(-60 if g < .5 else 60), 1090), a=a*win(u, troi_, neu, .4)*abs(1-2*g))
        k = pop(u, dh-.05)
        gio = mix(8, 8.6, ease(u, 0, chieu)) if g <= 0 else mix(8.6, 16.5, g)
        if k > 0:
            dong_ho(d, 860, 1500 if cong <= 0 else mix(1500, 860, ease(u, neu-.6, neu+.1)), 118*k*(1-.25*ease(u, neu-.6, neu)), gio)
