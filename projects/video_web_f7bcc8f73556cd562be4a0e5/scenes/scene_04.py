from ..chung import *


def khung4(img, add, u, D):
    vong, giam, phan, voi, sau, ngay, mat = at(4, "vòng ra sau"), at(4, "Máy đo"), at(4, "Phần vừa mất"), at(4, "Với hành tinh"), at(4, "đưa nó ra sau"), at(4, "Ngay trước"), at(4, "phía được sao")
    g = ease(u, voi-.3, voi+.5)
    with vector_layer(img) as d:
        nen(d, u, sao=g > 0)
        def quy(p, R, den):
            """p: 0 bên trái, .5 khuất sau, 1 bên phải."""
            return 540-430*cos(pi*p), 1010-70*sin(pi*p)
        def do_(p, a, v0, v1):
            rrect(d, "12060A", 60, 1370, 960, 300, 30, a=.85*a)
            P = []
            for i in range(121):
                t = i/120
                if t > p:
                    break
                v = 1-ease(t, v0, v1)+ease(t, 1-v1, 1-v0)
                P.append((100+880*t, 1450+110*(1-v)+3*sin(i*2.1)))
            if len(P) > 1:
                d.line(VANG, 12, *P, a=a)
                d.oval("FFFFFF", *P[-1], 15, a=a)
            return P
        if g < 1:
            with d.group(-1150*g, 0):
                p = .06+.44*ease(u, .1, giam+.2)
                x, y = quy(p, 0, 1)
                dashp(d, KEM, 6, [quy(i/40, 0, 1) for i in range(41)], a=.5)
                bong(d, x, y, 66, .45, "FFB868")
                bong(d, 540, 1010, 190, 1.)
                do_(p, 1, .297, .407)
                e = ease(u, phan-.2, phan+.3)
                if e > 0:
                    dash(d, KEM, 7, (100, 1450), (600, 1450), a=e)
                    arr(d, CAM, 12, (640, 1450), (640, 1560), e, 1, head=36)
                    d.oval("FFB868", 760, 1505, 46, a=e)
                    glow(d, "FFB868", 760, 1505, 110, .7*e)
        if g > 0:
            with d.group(1150*(1-g), 0):
                p = .05+.175*ease(u, voi, ngay+.3)
                p += .275*ease(u, D-.9, D) if mat+1.4 < D-.9 else 0
                dashp(d, KEM, 6, [quy(i/40, 0, 0) for i in range(41)], a=.6)
                x, y = quy(p, 0, 0)
                R = 82
                f = ease(p, .05, .21)
                d.oval("12060A", x, y, R+7)
                d.oval("3A1016", x, y, R)
                # phần được chiếu nhìn thấy: từ nửa vành tới tròn đầy
                w = mix(.0, -1., f)
                P = [(x+R*cos(b), y+R*sin(b)) for b in [-pi/2+pi*j/24 for j in range(25)]]
                Q = [(x+R*w*cos(b), y+R*sin(b)) for b in [pi/2-pi*j/24 for j in range(25)]]
                d.shape("FFC070", *P, *Q)
                sao_(d, 540, 1010, 235, u)
                do_(p, 1, .235, .384)
                e = ease(u, mat-.2, mat+.3)
                if e > 0 and p < .24:
                    ring(d, LANH, 11, x, y, R+30+5*sin(u*6), a=e)
