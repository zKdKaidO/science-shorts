"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

STJ = "Ảnh: James St. John, CC BY 2.0"
BONG = "FF7F66"
CAT = "FFD166"
DO = "E8253A"
W_, H_ = 180, 118
X0, Y0 = -40, 820


def bac(x):
    """Độ cao mặt bậc tại x."""
    return Y0+H_*max(0, floor((x-X0)/W_))


def nen(d, u, c="4A5E9A/3A4478/23264E"):
    d.rect(c, 0, 0, 1080, 1920)
    glow(d, "9FB8F0", 300, 700, 700, .22)


def thang(d, n=5):
    """Cầu thang đi xuống từ trái sang phải, n bậc rồi tới sàn."""
    san_ = Y0+H_*n
    d.rect("2E5A66/1E3C48", 0, san_, 1080, 1920-san_)
    for i in range(n):
        x, y = X0+W_*i, Y0+H_*i
        d.rect("2F8A8C/22686E/184A54", x, y, W_, 1920-y)
        d.rect("8FE0D0", x, y, W_+8, 20)
        d.rect("5FC0B4", x, y+20, W_+4, 8)
        d.rect("123A44", x+W_-9, y+20, 9, H_, a=.45)
    d.rect("5FC0B4", X0+W_*n, san_, 1080, 10, a=.8)


def bong_vi_tri(t, T=.62):
    """Quả bóng nảy mỗi nhịp xuống một bậc. Trả x, y, độ bẹt."""
    i = floor(t/T)
    f = t/T-i
    x = X0+W_*(i+.5+f)
    y0, y1 = bac(X0+W_*(i+.5)), bac(X0+W_*(i+1.5))
    y = y0+(y1-y0)*f-4*150*f*(1-f)
    b = max(0, 1-min(f, 1-f)/.10)
    return x, y, b


def qua_bong(d, x, y, r, b=0., q=0., cham=True, a=1.):
    """Bóng cao su, đáy ở y. b là độ bẹt."""
    rx, ry = r*(1+.16*b), r*(1-.20*b)
    d.oval("0A1420", x, y+5, rx*.9, 11, a=.35*a, k=1)
    with d.group(x, y-ry):
        d.oval(tone(BONG, -.5), 0, 0, rx, ry, a=a)
        d.oval(tone(BONG, .22)+"/"+BONG+"/"+tone(BONG, -.3), -.03*r, -.04*r, rx*.94, ry*.94, a=a)
        if cham:
            for i, (px, py) in enumerate(((0, 0), (.36, -.16), (-.22, .32), (-.30, -.26))):
                X, Y = px*cos(q)-py*sin(q), px*sin(q)+py*cos(q)
                d.oval("FFFFFF" if i else "8A0A1E", X*rx, Y*ry, r*(.085 if i else .16), a=a)
                if not i:
                    d.oval(DO, X*rx, Y*ry, r*.13, a=a)
        d.oval("FFFFFF", -rx*.42, -ry*.50, r*.15, r*.10, a=.8*a)


def hat_cat(d, x, y, r, i=0, c=None, a=1.):
    c = c or ("FFD166", "F0B848", "FFE29A", "E0A23C")[i % 4]
    q = rnd(i)*tau
    P = [(x+r*(1+.22*rnd(i, k+2))*cos(q+k*tau/6), y+r*(1+.22*rnd(i, k+2))*sin(q+k*tau/6)) for k in range(6)]
    d.shape(c, *P, a=a)


def dong_cat(d, t, n=260, r=9, v=250, xmax=1200, keo=1.6):
    """Nắm cát tràn xuống cầu thang. Trả vị trí vài hạt để theo dõi."""
    out = []
    for i in range(n):
        tt = t-keo*rnd(i)*rnd(i, 7)
        if tt <= 0:
            continue
        vv = v*(.55+.75*rnd(i, 1))
        x = 40+50*rnd(i, 2)+vv*tt*(1-.05*tt)
        dung = X0+W_*(1+int(5.2*rnd(i, 8)))-W_*rnd(i, 9)*.9 if rnd(i, 5) < .42 else 1e9
        x = min(x, dung)
        if x > xmax:
            continue
        yb = bac(x)
        # rơi khỏi mép bậc
        e = (x-X0) % W_
        rr = yb-H_*(1-min(1, e/70)**2) if x > X0+W_ and e < 70 and x < dung else yb
        nay = 26*abs(sin(tt*9+i*2))*rnd(i, 3)*(x < dung)
        lop = 13*rnd(i, 4)*(1 if x < dung else 2.0*(1-abs(2*rnd(i, 9)-1)))
        X, Y = x, rr-r-nay-lop
        hat_cat(d, X, Y, r*(.75+.5*rnd(i, 6)), i)
        out.append((X, Y))
    return out


def tay(d, x, y, s=1., xoe=1., r=0., c="F2B48C", a=1.):
    """Bàn tay ngửa chìa ra từ mép dưới. xoe=1 các ngón mở rộng, xoe=0 khép và khum."""
    o = tone(c, -.55)
    with d.group(x, y, r, s):
        for lan in (0, 1):
            col = o if lan == 0 else c
            g = 0 if lan == 0 else -11
            d.shape(col, (-70+g*-.5, 330), (-74-g*.5, 170), (74+g*.5, 170), (70+g*.5, 330), a=a)
            for i in range(4):
                q = (i-1.5)*mix(.045, .25, xoe)
                bx = (i-1.5)*mix(41, 44, xoe)
                L = (118, 140, 134, 104)[i]*mix(.86, 1, xoe)
                P = [(bx, 20), (bx+L*.5*sin(q), 20-L*.55), (bx+L*sin(q)*1.05, 20-L)]
                than(d, col, P, (50+g, 46+g, 36+g), a, 4)
            q = mix(.35, .95, xoe)
            P = [(-62, 110), (-62-70*sin(q), 110-62*cos(q)), (-62-126*sin(q), 110-118*cos(q))]
            than(d, col, P, (62+g, 50+g, 38+g), a, 4)
            rrect(d, col, -92-g*.5, 0-g*.3, 184+g, 205+g*.4, 62, a=a)
        k = 1-xoe
        d.oval(tone(c, -.22), 0, 88, 66, 60, a=(.25+.45*k)*a)
        d.oval(tone(c, -.38), 0, 96, 44, 38, a=.5*k*a)
        for P in (((-58, 60), (-10, 84, 6, 120, 0, 172)), ((-40, 40), (0, 62, 40, 58, 66, 36))):
            d.line(tone(c, -.32), 5, *P, a=.7*a)


def nao(d, x, y, s=1., a=1., c="E8B4C0"):
    """Bộ não nhìn nghiêng, trán bên trái, vùng thị giác ở phía sau bên phải."""
    with d.group(x, y, 0, s):
        V = [(-330, 60), (-350, -80), (-280, -210), (-140, -285), (40, -300), (210, -250), (325, -130), (350, 10), (300, 115), (200, 150), (90, 140), (0, 180), (-120, 190), (-210, 130), (-290, 120)]
        P = smooth(V+[V[0]], 6)
        d.shape("2A1A34", *[(px*1.035, py*1.045) for px, py in P], a=a)
        d.shape("2A1A34", (110, 120), (190, 330), (120, 330), (30, 150), a=a)
        d.shape(tone(c, -.12), (112, 120), (176, 318), (132, 318), (46, 150), a=a)
        with d.group(215, 165):
            d.oval("2A1A34", 0, 0, 112, 74, a=a)
            d.oval(tone(c, -.18), 0, 0, 102, 64, a=a)
            for i in range(5):
                d.line(tone(c, -.45), 5, *arc(0, -40, 40+18*i, .35, pi-.35, 30+15*i), a=.8*a)
        d.shape(tone(c, .22)+"/"+c+"/"+tone(c, -.22), *P, a=a)
        for Q in ([(-300, -60), (-220, -110), (-180, -40), (-240, 20)], [(-190, -220), (-120, -160), (-150, -80), (-70, -50)], [(-20, -285), (-40, -190), (30, -140), (0, -60)], [(130, -270), (100, -180), (170, -120), (130, -40)], [(270, -190), (220, -120), (290, -60), (240, 20)], [(-260, 70), (-140, 50), (-20, 80), (110, 40), (220, 60)], [(-110, 130), (-20, 120), (60, 110)]):
            d.line(tone(c, -.42), 9, *smooth(Q, 7), a=.75*a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("14162E", 27, *P, a=.6*a)
        d.oval("14162E", 0, 56, 17, a=.6*a)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
