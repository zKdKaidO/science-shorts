"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

DO, NGOC, SET, TIM = "FF4A66", "5CF0D0", "D8E8FF", "8A7AE8"


def nen(d, u=0, y=1920):
    bg(d, "060A1E/101A40/2A2C5C", [("5A3A7A", 540, 1300, 760, .22)])
    for i in range(60):
        d.oval("FFFFFF", 1080*rnd(i), y*.86*rnd(i, 1), 1.5+3*rnd(i, 2), a=.6*(.5+.5*sin(u*1.6+i)))


def bien_(d, u, y=1560):
    d.shape("1A2A58/0A1230", (0, y), (1080, y), (1080, 1920), (0, 1920))
    for i in range(16):
        x = (rnd(i)*1300+u*14) % 1300-110
        yy = y+30+rnd(i, 1)*300
        d.line("7A9AE0", 4, (x, yy), (x+90, yy), a=.22)


def choc(u, i=0, k=1.7):
    """Độ lóe của sét theo thời gian."""
    t = (u*k+i*.37) % 1
    return exp(-t*7)+.6*exp(-abs(t-.18)*26)


def giong(d, x, y, s, loe=0., tia=True):
    """Mây giông, đáy ở y."""
    with d.group(x, y, 0, s):
        if loe > .05:
            glow(d, SET, 0, -90, 420, .8*loe)
        for px, py, r in ((-250, -70, 86), (-150, -150, 110), (-20, -210, 130), (120, -170, 118), (240, -90, 92), (0, -80, 120), (-120, -60, 90), (130, -60, 90)):
            d.oval(blend("3A3E68", "C8D4FF", .75*loe*(1-abs(px)/420)), px, py, r)
        d.shape(blend("5A5E8C", "E8F0FF", .7*loe), (-360, -318), (-150, -352, 160, -352), (400, -312), (240, -286, -200, -288), a=.95)
        rrect(d, blend("2A2C50", "A8B8F0", .6*loe), -300, -60, 600, 62, 30)
        if tia and loe > .12:
            P = [(20, 0), (-14, 60), (22, 96), (-10, 160), (14, 190), (0, 250)]
            d.line(SET, 26, *P, a=.35*loe)
            d.line("FFFFFF", 9, *P, a=min(1, 1.6*loe))


@lru_cache(None)
def _tua():
    V = []
    for i in range(11):
        x = (i-5)*30+12*(rnd(i)-.5)
        h = 210-6.5*(i-5)**2
        V.append((x, h, tuple((x*(1+.10*j)+9*sin(j*1.3+i), j*h*.13) for j in range(9))))
    return V


def tua(d, x, y, s, a=1.):
    """Tua đỏ như sứa: chùm sáng ở trên, sợi rủ xuống."""
    if a <= .01:
        return
    with d.group(x, y, 0, s):
        glow(d, DO, 0, -40, 330, .75*a)
        for px, h, P in _tua():
            d.line(DO, 20, *P, a=.28*a)
            d.line("FF9AA8", 7, *P, a=.85*a)
            d.line(DO, 24, (px, 0), (px*1.18, -h*.62), a=.30*a)
            d.line("FFC0C8", 9, (px, 0), (px*1.18, -h*.62), a=.9*a)
        d.oval("FFD8DC", 0, -8, 170, 30, a=.55*a, k=3)


def vanh(d, x, y, rx, ry, a=1., w=22):
    if a <= .01 or rx < 4:
        return
    for a0 in (-pi/2, pi/2):
        ring(d, DO, w*2.4, x, y, rx, ry, a=.22*a, a0=a0)
        ring(d, DO, w, x, y, rx, ry, a=.55*a, a0=a0)
        ring(d, "FFB8C4", w*.35, x, y, rx, ry, a=.95*a, a0=a0)


def ngam(d, x, y, w, h, a=1.):
    """Khung ngắm máy quay, x y là tâm."""
    L, k = 70, 11
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = x+sx*w/2, y+sy*h/2
            d.line("060A1E", k+9, (px-sx*L, py), (px, py), (px, py-sy*L), a=.6*a)
            d.line("FFFFFF", k, (px-sx*L, py), (px, py), (px, py-sy*L), a=a)


def nito(d, x, y, r, s, sang=0.):
    with d.group(x, y, r, s):
        if sang > .02:
            glow(d, DO, 0, 0, 170, .9*sang)
        c = blend("5A6AB8", "FF7A8C", sang)
        d.oval("060A1E", -40, 0, 62)
        d.oval("060A1E", 40, 0, 62)
        d.oval(tone(c, .25)+"/"+c, -40, 0, 54)
        d.oval(tone(c, .25)+"/"+c, 40, 0, 54)
        for q in (-14, 0, 14):
            d.line("FFFFFF", 6, (-22, q), (22, q), a=.7)


def kinh(d, x, y, W, a=1.):
    """Tấm kính nhìn từ trên."""
    rrect(d, "060A1E", x-W-10, y-W-10, 2*W+20, 2*W+20, 40, a=a)
    rrect(d, "2A4A88/1A2E60", x-W, y-W, 2*W, 2*W, 32, a=a)
    for i in range(1, 8):
        q = -W+W*i/4
        d.line("6A9AE0", 3, (x+q, y-W+8), (x+q, y+W-8), a=.25*a)
        d.line("6A9AE0", 3, (x-W+8, y+q), (x+W-8, y+q), a=.25*a)
    d.line("FFFFFF", 14, (x-W+50, y-W*.35), (x-W*.35, y-W+50), a=.16*a)
    d.line("FFFFFF", 8, (x-W+50, y-W*.18), (x-W*.18, y-W+50), a=.13*a)


def cham(d, x, y, u, e=1., s=1.):
    if e > 0:
        glow(d, NGOC, x, y, 80*s, .6*min(1, e))
        d.oval("060A1E", x, y, 27*s*e)
        d.oval(NGOC, x, y, 20*s*e)


@lru_cache(None)
def luoi():
    V = []
    for i in range(400):
        r = 1.12*sqrt((i+.5)/400)
        b = i*2.39996
        V.append((r*cos(b), r*sin(b), r, rnd(i, 9)))
    return V
