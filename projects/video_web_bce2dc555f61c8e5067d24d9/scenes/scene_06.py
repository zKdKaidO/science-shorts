from ..chung import *


def khung6(img, add, u, D):
    cat = at(6, "Khi con vật")-.12
    ngh, nuoc, tinh, nua, con = at(6, "đặt vây"), at(6, "nước tác"), at(6, "Theo tính"), at(6, "gần một"), at(6, "Phần còn")
    if u < cat+.3:
        anh(img, "nhay.jpg", u, -1, cat+.3, WELLES, focus=(.36, .5), zoom=(1.02, 1.14))
    if u < cat:
        return
    C = (1010, 1060)
    R = 520
    with vector_layer(img) as d:
        bien(d, u, .5)
        ngn = ease(u, ngh, ngh+1)
        q = pi+.55+.03*sin(u)
        dashp(d, "BFF5F0", 6, arc(*C, R, pi-.75, pi+1.25), a=.45)
        # dòng nước chạy ngược hướng bơi, quanh vây thì lệch ra ngoài
        for i in range(9):
            rr = R-300+75*i
            for k in range(6):
                z = pi+1.3-((u*.5+k/6+rnd(i)*.4) % 1)*2.1
                P = [(C[0]+(rr+40*ngn*exp(-((z-.03*j-pi-.3)/.25)**2)*(1 if i > 3 else -.3))*cos(z-.03*j), C[1]+(rr+40*ngn*exp(-((z-.03*j-pi-.3)/.25)**2)*(1 if i > 3 else -.3))*sin(z-.03*j)) for j in range(5)]
                d.line("BFF5F0", 4, *P, a=.34*sin(pi*((u*.5+k/6+rnd(i)*.4) % 1)))
        P = voi(d, *C, R, q, 1.12, 1, vay=ngn, sang=ngn*(1-.35*ease(u, con, con+.6)))
        z = q-.29
        f = ease(u, nuoc, nuoc+.8)
        for g_ in (-1, 1):
            r0 = R+g_*165
            zz = z-.12
            p = (C[0]+r0*cos(zz), C[1]+r0*sin(zz))
            arr(d, CAM, 20, p, (C[0]+(r0-150)*cos(zz), C[1]+(r0-150)*sin(zz)), f=f)
        # vòng lực cần cho cú rẽ
        k = ease(u, tinh, tinh+.6)
        x, y, r = 800, 1390, 118
        d.oval("031427", x, y, r+36, a=.62*k)
        ring(d, "43687A", 34, x, y, r, a=k)
        h = .46*ease(u, nua-.4, nua+.9)
        ring(d, CAM, 34, x, y, r, a=k, f=h)
        c = ease(u, con, con+.8)
        if c > 0:
            ring(d, "7FD8CC", 34, x, y, r, a=.9*c, f=.52*c, a0=-pi/2+tau*.47)
            for i in (5, 6, 7):
                glow(d, "7FD8CC", *P[i], 110, .55*c)
        voi(d, x-20000, y, 20000, -.0031, .27, -1, a=k)
