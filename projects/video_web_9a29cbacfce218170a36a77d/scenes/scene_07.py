from ..chung import *


def khung7(img, add, u, D):
    sang_, tach, mau_, nho, neu, coi, noi = at(7, "làm phần"), at(7, "rồi tách"), at(7, "Mẩu vừa"), at(7, "Bạn còn nhớ"), at(7, "Nếu kẻ"), at(7, "con sên có thể"), at(7, "để đi nơi")
    X, Y = 470, 1230
    t = ease(u, tach, tach+.9)
    di = ease(u, tach+.4, mau_+2.2)
    xa = ease(u, coi-.4, D+.4)
    with vector_layer(img) as d:
        bien(d, u, .16)
        # thân sên: gốc ngón đuôi số 4 ở (-286, 0)
        s = mix(1.15, .82, di)
        ax = mix(X+40+286*1.15, mix(800, 860, xa), di)
        ay = mix(Y, mix(1060, 830, xa), di)
        toi = mix(1, .75, ease(u, neu, neu+1))
        sen(d, ax, ay, -.10*di-.3*xa, s, u, .75+.2*sin(u*1.8), toi, than_=1, uon=.35+.5*di, thieu=4)
        k = ease(u, sang_-.1, sang_+.6)
        px, py = mix(X, X-40, t), Y+18*t+8*sin(u*.9)*t
        ngon(d, px+36, py, pi+.25*sin(u*.8)*t, 1.2, 1, 0)
        n = 1+.25*win(u, nho, neu, .3)*sin(u*6)
        sang(d, px-14, py, 23*n, k)
        if di > .1:
            P = [(mix(px+110, ax-250*s, i/14), mix(py, ay+30, i/14)-40*sin(pi*i/14)) for i in range(15)]
            dashp(d, "9FD8E8", 7, P, a=.7*ease(u, coi-.2, coi+.3), on=1, off=1)
        f = ease(u, neu-.3, coi+1.5)
        if f > 0:
            cx, cy = mix(-520, 60, f), 1330-20*f
            with d.group(cx, cy, -.12, 1.05):
                a = .96
                d.shape("0A141E", (-460, -30), (-300, -190, -60, -190, 150, -70), (236, -30), (160, 0), (240, 50), (120, 120, -120, 190, -460, 70), a=a)
                d.shape("2E4658/182634", (-460, -24), (-300, -180, -60, -180, 146, -66), (224, -30), (150, 0), (228, 48), (116, 112, -120, 180, -460, 64), a=a)
                d.shape("0A141E", (224, -30), (130, -4), (228, 48), a=a)
                for i in range(6):
                    q = 146+13*i
                    d.shape("E8F4F2", (q, -22+i*-1.5), (q+11, -24-i*1.5), (q+7, -2-i*2), a=a)
                    d.shape("E8F4F2", (q, 10+i*5), (q+11, 14+i*5), (q+5, -7+i*4), a=a)
                d.oval("0A141E", 58, -72, 33, a=a)
                d.oval("E8F4C0", 58, -72, 26, a=a)
                d.oval("0A141E", 68, -70, 13, a=a)
                d.shape("0A141E", (-110, -150), (-170, -250), (-250, -160), a=a)
                for i in range(3):
                    d.line("0A141E", 6, (-60-26*i, -50), (-80-26*i, 0, -60-26*i, 50), a=a)
            hoi(d, 250, 1010, 1.15*pop(u, neu+.7), 1, "FFE6A0")
