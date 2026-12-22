from ..chung import *


def khung5(img, add, u, D):
    bat, gan, doi, moi, noi, ghep = at(5, "từng kênh"), at(5, "tín hiệu chủ"), at(5, "Đổi sang"), at(5, "Mỗi kênh"), at(5, "với chỗ"), at(5, "Ghép các")
    X, Y, W, H = 520, 700, 420, 860
    t = [0, bat, doi, doi+1.3, doi+2.6, moi, moi+1.4, moi+2.8, ghep]
    v = [-1, 0, 1, 2, 3, 3, 4, 5, 5]
    i0 = max(j for j in range(len(t)) if t[j] <= u)
    kenh = v[i0]
    muot = mix(v[max(0, i0-1)], kenh, ease(u, t[i0], t[i0]+.45)) if i0 else -1
    g = ease(u, ghep-.1, ghep+.8)
    ten = lambda j: (Y+50+118*j, 60+22*j)
    with vector_layer(img) as d:
        d.rect("0F1A3A/0B1328/060A16", 0, 0, 1080, 1920)
        glow(d, "3E6FB0", 760, 1050, 640, .25)
        bang(d, X, Y, W, H, u, .92, am=.08)
        def dai(c, s, a, col=AM):
            for k in range(26):
                z = -2.4+4.8*k/25
                y = c+z*s
                if Y < y < Y+H-4.8*s/25-1:
                    b = exp(-z*z*.9)
                    d.rect(col, X, y, W, 4.8*s/25+1, a=a*b)
        if g < 1 and muot > -.99:
            c = mix(*(ten(floor(max(0, muot)))[0], ten(min(5, floor(max(0, muot))+1))[0]), max(0, muot)-floor(max(0, muot)))
            s = 60+22*max(0, muot)
            dai(c, s, .85*(1-g)*ease(u, bat, bat+.4))
            # điểm lấy trung bình: nhiều ở giữa, ít ở rìa
            m = ease(u, noi-1.6, noi)*(1-g)
            for k in range(7):
                z = (k-3)*.62
                y = c+z*s
                if Y+10 < y < Y+H-10:
                    arr(d, "FFFFFF", 4+7*exp(-z*z), (X-12, y), (X-12-120*exp(-z*z*.8), y), a=m)
            if m < .5:
                for k in range(3):
                    q = (u*.6+k/3) % 1
                    song_am(d, u, X+100+110*k, mix(c, Y-40, q), mix(c, Y-40, q)-60, 12, 50+8*muot, (1-2*m)*sin(pi*q)*ease(u, bat, bat+.5), 7, "FFF0D8")
        if g > 0:
            for j in range(6):
                f = ease(u, ghep+.18*j, ghep+.18*j+.5)
                dai(*ten(j), .34*f, ("FFE3A8", "FFCF8A", "FFB56C", "FF9A5C", "F47A4A", "E05A3C")[j])
            P = [(X+60+290*(k/20)**.85, Y+30+(H-70)*k/20) for k in range(21)]
            f = ease(u, ghep+.9, ghep+2.6)
            d.line("0B1328", 20, *part(P, f), a=.6*ease(u, ghep+.9, ghep+1.1))
            d.line("FFFFFF", 11, *part(P, f), a=ease(u, ghep+.9, ghep+1.1))
            if f > 0:
                d.oval("FFFFFF", *on(P, f), 17)
        # máy thu
        rrect(d, "04070F", 92, 806, 262, 700, 34, a=.7)
        rrect(d, "43597A/2A3B58/182338", 84, 796, 262, 700, 34)
        rrect(d, "0C1426", 112, 824, 206, 92, 16)
        for k in range(13):
            pass
        if muot > -.99:
            wl = 24+15*max(0, muot)
            d.line(AM, 6, *[(122+186*k/50, 870+26*sin((122+186*k/50+u*90)/wl*tau*.55)) for k in range(51)], a=ease(u, bat, bat+.3))
        for j in range(6):
            y = 974+84*j
            tren = max(0, 1-abs(muot-j)) if g < 1 and muot > -.99 else 0
            b = max(tren, g*ease(u, ghep+.18*j, ghep+.18*j+.4))
            rrect(d, "101A30", 118, y-26, 194, 52, 26)
            d.oval(blend("5B6E8C", "FFFFFF", b), 118+30+132*b, y, 20)
            glow(d, AM, 118+30+132*b, y, 56, .9*b)
            d.oval(blend("2B3B58", AM, b), 118+30+132*b, y, 13)
