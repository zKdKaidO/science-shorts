from ..chung import *


def khung5(img, add, u, D):
    nhung, chua, vi, to, can, bao = at(5, "Nhưng một con"), at(5, "Mình chưa"), at(5, "vì một"), at(5, "chưa chắc"), at(5, "Cần đo"), at(5, "bao nhiêu điện")
    if u < chua-.2:
        anh(img, "b2.jpg", u, -1, chua+1, STO, focus=(.46, .5), zoom=(1.0, 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 720, .72, "0E2A20")
            k = ease(u, at(5, "mang sẵn")-.1, at(5, "mang sẵn")+.6)
            if k > 0:
                for i, (x, y) in enumerate(((330, 900), (470, 1010), (600, 940), (700, 1080), (520, 1150), (390, 1060))):
                    dau_(d, x, y+6*sin(u*2+i), 26*pop(u, at(5, "mang sẵn")-.1+.10*i)+.1, True)
        return
    g = ease(u, can-.3, can+.4)
    with vector_layer(img) as d:
        vuon(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                for x0, w in ((40, 620), (690, 350)):
                    rrect(d, "0E3A2C", x0, 800, w, 720, 40, a=.45)
                thuoc(d, 350, 1010, 0, .66, 1, 1)
                for i in range(6):
                    b = ease(u, vi+.6+.1*i, vi+1.0+.1*i)
                    vun(d, 130+88*i, mix(1440, 1040, b*b), .2*sin(i*2), 1.0, i)
                k = pop(u, to-.5)
                if k > 0:
                    buom(d, 870, 1080, .42*k, .5+.5*sin(u*7))
                    for i in range(3):
                        hat(d, 810+56*i, 1420, 15, k)
                    hoi(d, 870, 1270, .85*pop(u, to), 1)
        if g > 0:
            with d.group(1150*(1-g), 0):
                f = ease(u, can, bao+.4)
                x = mix(1250, 540, f)
                X, Y = 540, 1110
                d.line("22384A", 26, (X, Y+250), (X, 1500))
                ring(d, "22384A", 40, X, Y, 150, 262, a0=-pi/2, f=.5)
                ring(d, "C8D8E4", 26, X, Y, 150, 262, a0=-pi/2, f=.5)
                buom(d, x, Y, .62, sin(u*16))
                for i, (dx, dy) in enumerate(((-60, -14), (-10, 26), (40, -20), (84, 22))):
                    dau_(d, x+dx, Y+dy, 17, True)
                ring(d, "22384A", 40, X, Y, 150, 262, a0=pi/2, f=.5)
                ring(d, "C8D8E4", 26, X, Y, 150, 262, a0=pi/2, f=.5)
                rrect(d, "22384A", 300, 1490, 480, 260, 36)
                rrect(d, "F4F8F0", 322, 1512, 436, 216, 24)
                C0 = (540, 1700)
                for i in range(9):
                    q = -pi+pi*.15+pi*.7*i/8
                    d.line("22384A", 7, (C0[0]+150*cos(q), C0[1]+150*sin(q)), (C0[0]+124*cos(q), C0[1]+124*sin(q)))
                q = -pi+pi*.15+pi*.7*(.06+.52*ease(u, bao-.3, bao+.5)+.02*sin(u*9))
                d.line("E8453A", 11, C0, (C0[0]+138*cos(q), C0[1]+138*sin(q)))
                d.oval("22384A", *C0, 17)
