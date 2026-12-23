from ..chung import *


def khung2(img, add, u, D):
    lan, lay, sang, dung, dau = at(2, "Mà lần"), at(2, "lấy xuống"), at(2, "chuyển sang"), at(2, "dựng lại"), at(2, "Bạn sẽ")
    if u < lan-.1:
        anh(img, "gach.jpg", u, -1, lan+1, ANGIE, focus=(.5, .5), zoom=(1.0, 1.1))
        with vector_layer(img) as d:
            mo_tren(d, 720, .72, "2A1620")
        return
    with vector_layer(img) as d:
        san(d, u, 760)
        s, h = 58, 50
        X0, Y0 = 135, 1080
        C, R = (540, 1900), 430
        n = 6
        f = ease(u, dung-.5, dung+.5)
        P = [(C[0]+R*cos(mix(pi*1.10, pi*1.90, i/40)), 1690+R*.52*sin(mix(pi*1.10, pi*1.90, i/40))) for i in range(41)]
        d.line("FFE6B8", 74, *P, a=.16*f)
        dashp(d, "FFE6B8", 9, P, a=f, on=2, off=1, f=f)
        cam = (2, 4)
        for j in range(5):
            for i in range(4):
                if (i, j) == cam:
                    continue
                gach(d, X0+i*4*s+(2*s if j % 2 else 0)-20, Y0-j*h, 0, s, h, KINH, 1, 4)
        x0, y0 = X0+cam[0]*4*s-20, Y0-cam[1]*h
        q = pi*1.17
        x1, y1 = C[0]+R*cos(q), 1690+R*.52*sin(q)
        k1 = ease(u, lay-.2, lay+.6)
        k2 = ease(u, sang, dung+.4)
        x = mix(x0, x1, k2)
        y = mix(y0-120*k1, y1, k2)-140*sin(pi*k2)
        gach(d, x, y, -.55*k2, s, h, CAM, 1, 5, sang=ease(u, lay-.3, lay))
        k = win(u, dau, D+1, .3)
        if k > 0:
            for i in range(3):
                xx = X0+(i+.5)*4*s-20
                arr(d, "FFFFFF", 14, (xx, 770-26*abs(sin(u*3+i))), (xx, 850-26*abs(sin(u*3+i))), a=k)
