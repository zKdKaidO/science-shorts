from ..chung import *


def khung8(img, add, u, D):
    am, tong, may, hung, yeu = at(8, "lớp băng ấm"), at(8, "tổng đường"), at(8, "Chiếc máy")-.1, at(8, "nó chỉ"), at(8, "hơi ấm rất")
    if u >= may:
        anh(img, "eu5.jpg", u, may-1, D+2, SCH, focus=(.55, .6), zoom=(1.18, 1.02))
        with vector_layer(img) as d:
            mo_tren(d, 1000, .8)
            x, y = 540+40*sin(u*.5), 890
            k = ease(u, hung-.3, hung+1)
            for i in range(9):
                q = (u*.22+rnd(i)) % 1
                x0 = 90+112*i
                y0, y1 = 1640-60*rnd(i, 1), y+70
                P = [(mix(x0, x, t**1.8)+12*sin(t*16-u*4+i)*(1-t), mix(y0, y1, t)) for t in [j/40 for j in range(41)]]
                d.line(AM, 5, *part(P, max(.03, k)), a=(.35+.35*ease(u, yeu, yeu+1))*k)
                for z in (0, .33, .66):
                    t = (q+z) % 1
                    if t < k:
                        glow(d, "FFD9B0", *on(P, t), 34, .9*k*sin(pi*t))
            juno(d, x, y, u*.5, 1.05, .8)
        return
    X, Y, W = 330, 690, 420
    h1 = 430
    g = ease(u, am-.6, am+.8)
    h2 = 330*g
    with vector_layer(img) as d:
        d.rect("0F1A3A/0B1328/060A16", 0, 0, 1080, 1920)
        yb = Y+h1+h2
        d.rect("1E7FA8/0B2E52", X, yb, W, 1930-yb)
        if h2 > 2:
            d.rect("E8B49A/F08A5A/C25A3C", X, Y+h1, W, h2+2)
            for c in range(2):
                for s in range(3):
                    cx, cy = X+W*(.27+.46*c), Y+h1+h2/2
                    q = u*.5*(1 if c else -1)
                    R = (W*.21-26*s, h2*.40-28*s)
                    if min(R) > 6:
                        P = arc(cx, cy, R[0], 0, tau, R[1], 60)
                        d.line("FFE3C8", 5, *P, a=.35)
                        for z in range(3):
                            t = q+z*tau/3+s
                            d.line("FFF6E8", 9, *arc(cx, cy, R[0], t, t+.5, R[1], 10), a=.8)
        bang(d, X, Y, W, h1, u)
        k = ease(u, tong-.2, tong+1.0)
        d.line("FFFFFF", 10, (X-60, Y), (X-60, Y+h1))
        d.line("FFFFFF", 10, (X-86, Y), (X-34, Y))
        d.line("FFFFFF", 10, (X-86, Y+h1), (X-34, Y+h1))
        if k > 0:
            y = mix(Y+h1, yb, k)
            d.line(AM, 14, (X-60, Y+h1), (X-60, y))
            d.line(AM, 12, (X-90, y), (X-30, y))
