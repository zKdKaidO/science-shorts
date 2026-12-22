from ..chung import *


def khung3(img, add, u, D):
    ke_, mat, khoi, bot, con, cho = at(3, "hai chỗ kê"), at(3, "đây là mặt"), at(3, "một khối đặc"), at(3, "lần lượt"), at(3, "Những dải"), at(3, "nom hơi")
    with vector_layer(img) as d:
        ban_ve(d, u)
        ke(d, ease(u, ke_-.6, ke_))
        # khung bản thiết kế kẻ bằng bút trước khi có chỗ kê
        v = 1-ease(u, ke_-.5, ke_+.2)
        if v > 0:
            H = [(110, 985), (970, 985), (970, 1390), (110, 1390), (110, 985)]
            f = ease(u, -.9, ke_-.4)
            G = part([mix2(p, q, j/12) for p, q in zip(H, H[1:]) for j in range(12)]+[H[-1]], max(.03, f))
            dashp(d, "FFFFFF", 10, G, a=.9*v)
            but(d, *G[-1], .30, .80*max(.01, v))
        k = ease(u, mat-.1, mat+.6)
        if k > 0:
            d.line("0C2038", 40, (100, 985), (mix(100, 980, k), 985))
            d.line("FFFFFF", 28, (100, 985), (mix(100, 980, k), 985))
        f = ease(u, khoi-.3, khoi+.5)
        B = ease(u, con-.2, con+.4)
        if f > 0:
            # các ô lần lượt biến mất, ô xa đường lực đi trước
            n = 0
            pts = list(VOM)+[mix2(p, q, t) for p, q in NAN for t in (0, .33, .66, 1)]
            for j in range(9):
                for i in range(22):
                    x, y = 120+40*i, 1000+42*j
                    vy = np.interp(x+20, [p[0] for p in VOM], [p[1] for p in VOM])
                    if y > vy+40 or not 105 < x+20 < 975:
                        continue
                    kc = min(hypot(x+20-px, y+21-py) for px, py in pts)
                    t0 = mix(con-.3, bot, min(1, kc/95))+.25*rnd(i, j)
                    a = f*(1-ease(u, t0, t0+.35))
                    if a > 0:
                        z = 1-.5*(1-a/f)
                        d.rect("8FB4D8", x+20-20.5*z, y+21-21.5*z, 41*z, 43*z, a=a)
        if B > 0:
            cau(d, mix(34, 26, B), a=B)
        g = ease(u, con+.4, con+1.4)
        if g > 0:
            for x in range(170, 960, 124):
                arr(d, CAM, 12, (x, 770), (x, 955), a=g)
            for i, (p, q) in enumerate(NAN):
                t = (u*.7+i*.13) % 1
                d.oval(CAM, *mix2(q, p, t), 13, a=g)
            for i in range(8):
                t = (u*.35+i/4) % 1
                d.oval(CAM, *(on(VOM, .5-.5*t) if i < 4 else on(VOM, .5+.5*t)), 14, a=g)
