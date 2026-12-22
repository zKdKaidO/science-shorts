"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

NGOC, CAM, DAM = "6FF2B0", "FF9A4A", "06283E"
SO = 210


def troi(d, u=0, bien_=None):
    bg(d, "0E3A66/2C7CA8/8CD0DC", [("C8F4F0", 540, 1000, 700, .18)])
    if bien_:
        song_bien(d, u, bien_)


def song_bien(d, u, y, vet=None):
    P = [(x, y+9*sin(x*.013+u*1.6)+5*sin(x*.031-u)) for x in range(-20, 1120, 20)]
    d.shape("1C8AA0/0C5478/06283E", *P, (1100, 1920), (-20, 1920))
    if vet is not None:
        for i in range(9):
            d.oval(NGOC, vet+(i-4)*62, y+70+26*sin(i*1.9), 130, 40, a=.16, k=3)
        for i in range(16):
            x = vet+(rnd(i)-.5)*560
            d.line(NGOC, 9, *[(x+q, y+30+130*rnd(i, 1)+8*sin(q*.05+u*1.3+i)) for q in range(0, 110, 12)], a=.6)
    d.line("E8FFFA", 9, *P, a=.8)
    for i in range(14):
        x = (rnd(i)*1300+u*22) % 1300-110
        yy = y+60+rnd(i, 1)*300
        d.line("E8FFFA", 5, (x, yy), (x+70, yy), a=.25)


def chai(d, day=.72, c="4FD0B8", a=1):
    """Chai nước, tâm giữa thân, cao khoảng 340."""
    V = [(-34, -170), (34, -170), (34, -118), (78, -70), (84, 150), (70, 168), (-70, 168), (-84, 150), (-78, -70), (-34, -118), (-34, -170)]
    d.shape("06283E", *[(x*1.10, y*1.045) for x, y in V], a=a)
    d.shape("DFF6F4", *V, a=.55*a)
    t = 168-230*day
    d.shape(tone(c, .3)+"/"+c+"/"+tone(c, -.3), (-81, t), (81, t), (84, 150), (70, 168), (-70, 168), (-84, 150), a=.95*a)
    d.line("FFFFFF", 12, (-56, -50), (-60, 120), a=.7*a)
    rrect(d, "06283E", -46, -206, 92, 46, 10, a=a)
    rrect(d, CAM, -38, -199, 76, 34, 7, a=a)


def tau(d):
    """Tàu khảo sát, mũi bên phải, mớn nước ở y = 0."""
    d.shape("06283E", (-262, -70), (300, -86), (226, 34), (-232, 34))
    d.shape("F07A3A/B84A20", (-250, -62), (280, -76), (216, 24), (-222, 24))
    d.line("FFFFFF", 9, (-246, -36), (262, -46))
    d.shape("06283E", (-190, -70), (-190, -186), (70, -186), (96, -70))
    d.shape("F4F8FA/C8D8E0", (-180, -70), (-180, -176), (62, -176), (84, -70))
    for i in range(5):
        d.rect("2A5C80", -160+46*i, -150, 30, 34)
    d.shape("06283E", (-110, -186), (-110, -250), (10, -250), (24, -186))
    d.shape("F4F8FA", (-101, -186), (-101, -241), (4, -241), (16, -186))
    d.line("06283E", 12, (-50, -250), (-50, -330))
    d.line("06283E", 9, (-86, -300), (-14, -300))


def vt(d, s=1):
    with d.group(0, 0, 0, s):
        rrect(d, "06283E", -70, -84, 140, 168, 18)
        rrect(d, "F0D890/B8924A", -60, -74, 120, 148, 12)
        rrect(d, "06283E", 66, -46, 250, 92, 8)
        d.rect("3A6AC8/244890", 74, -38, 234, 76)
        for i in range(1, 5):
            d.line("9CC0FF", 4, (74+47*i, -38), (74+47*i, 38), a=.7)
        rrect(d, "06283E", -44, 76, 88, 40, 10)
        d.oval("8CE8FF", 0, 112, 26, 15)


def mau_song(t):
    """Màu của bước sóng, t từ 0 (tử ngoại) tới 1 (hồng ngoại)."""
    if t < .10:
        return "5A4A86"
    if t > .82:
        return blend("7A2A34", "5A3A44", (t-.82)/.18)
    h = mix(.76, 0., (t-.10)/.72)
    r, g, b = colorsys.hsv_to_rgb(h, .72, 1.)
    return "%02x%02x%02x" % (int(r*255), int(g*255), int(b*255))


def pho(t, k=0):
    """Dạng phổ đi lên từ nước: 0 không có phù du, 1 nhiều phù du, 2 mẫu hơi khác."""
    v = .80*exp(-((t-.30)/.24)**2)+.12
    if k:
        v = v*(1-.72*exp(-((t-.26)/.075)**2))*(1-.30*exp(-((t-.70)/.04)**2))+.34*exp(-((t-.50)/.10)**2)
        if k == 2:
            v = v*(1-.34*exp(-((t-.40)/.035)**2))+.10*exp(-((t-.62)/.03)**2)
    return v


def phim_(d, x, y, w, h, F, a=1, n=SO, mo_=1.):
    """Hàng phím: chân ở y, F(t) cho độ cao."""
    for i in range(n):
        t = (i+.5)/n
        if abs(t-.5) > .5*mo_:
            continue
        d.rect(mau_song(t), x+w*i/n, y-h*F(t), w/n*.84, h*F(t), a=a)


def may_do(d):
    d.line("06283E", 14, (0, -170), (0, -60))
    rrect(d, "06283E", -30, -70, 60, 150, 16)
    rrect(d, "FFD45A", -22, -62, 44, 134, 10)
    d.oval("06283E", 0, 84, 22, 12)
    d.oval("8CE8FF", 0, 84, 14, 7)


def dong_ho(d, t):
    d.line("06283E", 96, (0, -230), (0, 230))
    d.line("B0603A", 76, (0, -226), (0, 226))
    d.oval("06283E", 0, 0, 142)
    d.oval("E8ECEE", 0, 0, 130)
    d.oval("0E3A66", 0, 0, 112)
    for i in range(12):
        b = tau_*i/12
        d.line("FFFFFF", 7, (92*cos(b), 92*sin(b)), (104*cos(b), 104*sin(b)))
    d.line("FFFFFF", 12, (0, 0), (50*cos(-.4), 50*sin(-.4)))
    d.line("FFFFFF", 8, (0, 0), (80*cos(-1.5), 80*sin(-1.5)))
    b = tau_*(floor(t)+min(1, (t % 1)*7))/60*3-1.2
    d.line(CAM, 6, (0, 0), (92*cos(b), 92*sin(b)))
    d.oval(CAM, 0, 0, 10)


tau_ = 2*pi
MANN = "Ảnh: NASA/Antonio Mannino"


def te_bao(d, i=0):
    d.oval("06283E", 0, 0, 62, 46)
    d.oval("8CF0A0/3FB870", 0, 0, 54, 38)
    for q in range(5):
        d.oval("1E8A50", 30*cos(q*1.25+i), 18*sin(q*1.25+i), 11, 8)
    d.oval("FFFFFF", -18, -14, 12, 7, a=.6)
