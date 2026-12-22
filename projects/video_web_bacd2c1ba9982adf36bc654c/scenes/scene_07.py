from ..chung import *


def khung7(img, add, u, D):
    ngoai, so, dung, muoi, bot = at(7, "lớp ngoài"), at(7, "hai mươi"), at(7, "Bạn đừng"), at(7, "một lượng"), at(7, "bớt đi")
    X, Y, W, H = 430, 690, 430, 870
    r = 5/29*ease(u, bot-.2, bot+1.0)
    h = H*(1-r)
    with vector_layer(img) as d:
        d.rect("0F1A3A/0B1328/060A16", 0, 0, 1080, 1920)
        glow(d, "3E9FD0", 640, 1500, 640, .30)
        d.rect("1E7FA8/0B2E52", X, Y+h, W, 1920-Y-h, a=.9)
        for i in range(14):
            y = Y+h+30+rnd(i)*300
            x = X+rnd(i, 1)*(W-70)+12*sin(u+i)
            d.line("9FF0FF", 4, (x, y), (x+26, y-7, x+54, y), a=.4)
        bang(d, X, Y, W, h, u, am=.12)
        m = ease(u, muoi-.2, muoi+1.4)
        for i in range(70):
            f = ease(u, muoi-.2+.02*i, muoi+.7+.02*i)
            if f > 0:
                yy = Y+30+rnd(i, 1)*(h-60)
                x, y = X+20+rnd(i)*(W-40), mix(Y-240, yy, f)
                s = 6+5*rnd(i, 2)
                d.shape("FFFFFF", (x-s, y), (x, y-s), (x+s, y), (x, y+s), a=.95*min(1, f*3))
                d.shape("B9D6E6", (x, y-s), (x+s, y), (x, y+s), a=.7*min(1, f*3))
        # sóng ấm đi qua, đổi dáng khi có muối
        for i in range(3):
            q = (u*.35+i/3) % 1
            y0 = mix(Y+h-20, Y+60, q)
            song_am(d, u, X+100+115*i, y0, max(Y-60, y0-170), mix(22, 11, m), mix(120, 70, m), .8*sin(pi*q), 8, "FFE3C0")
        k = ease(u, so-.9, so+.2)
        if k > 0:
            yb = Y+H*k
            d.line("FFFFFF", 11, (330, Y), (330, yb))
            for i in range(30):
                yy = Y+H*i/29
                if yy <= yb+1:
                    d.line("FFFFFF", 7 if i % 5 == 0 else 4, (330, yy), (330+(46 if i % 5 == 0 else 24), yy))
        if r > 0:
            dash(d, "FFFFFF", 7, (X-20, Y+H), (X+W+60, Y+H))
            d.line(AM, 11, (X+W+36, Y+H), (X+W+36, Y+h))
            arr(d, AM, 11, (X+W+36, Y+H), (X+W+36, Y+h))
        b = win(u, dung, muoi, .4)
        with d.group(X+W/2, Y+20+60*sin(u*2)*0, 0, 1):
            d.line("C7D3DE", 14, (0, -110), (0, H-60), a=.8*b)
            for i in range(26):
                d.line("FFB070", 8, (-22, i*30+(u*40) % 30), (22, i*30-16+(u*40) % 30), a=.8*b)
            d.shape("FFB070/E0652E", (-26, H-64), (26, H-64), (0, H-14), a=b)
    lab(img, "≈ 29 km", 190, 1120, 62, "FFFFFF", ease(u, so-.1, so+.3), black=True)
    lab(img, "≈ 5 km", 965, 1610, 48, AM, ease(u, bot+.3, bot+.8), black=True)
