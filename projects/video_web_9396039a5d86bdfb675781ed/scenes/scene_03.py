from ..chung import *


def khung3(img, add, u, D):
    cat_, nc, lac, hat, phai, trai, cu = at(3, "đổ một"), at(3, "thêm nước"), at(3, "đưa một đầu"), at(3, "một hạt cát"), at(3, "về bên phải"), at(3, "về phía trái"), at(3, "Cứ nhìn")
    # góc nghiêng khay: khớp hai lần đọc "phải", "trái", sau đó đều đặn
    T = [0, lac, lac+.9, lac+1.8, hat+.4, phai+.5, trai+.4, cu+.6]
    V = [0, 0, .8, -.8, 0, 1., -1., 1.]
    if u < cu+.6:
        i = max(j for j in range(len(T)) if T[j] <= u)
        n = mix(V[i], V[min(i+1, 7)], ease(u, T[i], T[min(i+1, 7)]) if i < 7 else 0)
    else:
        n = cos((u-cu-.6)*2.2)
    with vector_layer(img) as d:
        d.rect("3D2B3A/5E3E44/2A1B28", 0, 0, 1080, 1920)
        glow(d, "FFCE9A", 540, 900, 760, .38)
        d.rect("7A4B3C/4A2A26", 0, 1300, 1080, 620)
        d.line("C98A68", 5, (0, 1300), (1080, 1300), a=.7)
        shade(d, 540, 1318, 470, 40, .6)
        with d.group(540, 1262, .055*n, 1, anchor=(540, 1262)):
            x0, x1, y0, y1 = 96, 984, 830, 1262
            k = ease(u, nc, nc+1.4)
            c = ease(u, cat_-.2, cat_+.8)
            if k > 0:
                yy = mix(1200, 960, k)
                P = [(x, yy-n*34*(x-540)/440+5*sin(x*.02-u*4)*k) for x in range(x0+10, x1, 12)]
                d.shape("8FD8D2/4DA3A6/2C7580", *P, (x1-6, y1-10), (x0+10, y1-10), a=.86)
                d.line("F2FFFA", 6, *P, a=.95)
                if k < 1:
                    d.line("BFF0EA", 22, (200, 640), (206, yy), a=.8*(1-ease(u, nc+1.1, nc+1.4)))
            Q = [(x, y1-52*c-4*sin(x*.03)-3*sin(x*.011+1)) for x in range(x0+10, x1, 14)]
            if c > 0:
                d.shape("F0C48C/C98F55/9A6238", *Q, (x1-6, y1-6), (x0+10, y1-6))
            if c < 1:
                for i in range(40):
                    f = (u*1.6+rnd(i)) % 1
                    d.oval("F0C48C", 540+300*(rnd(i, 1)-.5)*2, mix(640, y1-50, f*f), 5, a=win(u, cat_-.3, cat_+.9, .3))
            for i in range(90):
                d.oval("A8713F", x0+20+rnd(i)*860, y1-44*c+rnd(i, 1)*32*c, 3, a=.6*c)
            # hạt sẫm trượt theo nước
            h = ease(u, hat-.3, hat+.2)
            hx_ = 540+150*n
            if h > 0:
                if u > phai:
                    d.line("5A2418", 6, (390, y1-66), (690, y1-66), a=.35*ease(u, phai, trai))
                d.oval("2A0F12", hx_, y1-64, 15, a=h)
                d.oval("8A3A32", hx_-3, y1-68, 8, a=h)
                ring(d, NUOC, 6, hx_, y1-64, 40, a=h)
            # thành khay trong suốt
            d.rect("FFFFFF", x0-8, y0, 16, y1-y0+6, a=.55)
            d.rect("FFFFFF", x1-8, y0, 16, y1-y0+6, a=.55)
            d.rect("FFFFFF", x0-8, y1-8, x1-x0+16, 16, a=.6)
            d.rect("FFFFFF", x0+22, y0+20, 10, 330, a=.25)
        a = ease(u, hat, hat+.4)
        if a > 0:
            # mũi tên theo chiều nước
            s = 1 if n > 0 else -1
            m = abs(n)
            arr(d, NUOC, 16, (540-s*110, 760), (540+s*150, 760), f=m, a=a*m)
