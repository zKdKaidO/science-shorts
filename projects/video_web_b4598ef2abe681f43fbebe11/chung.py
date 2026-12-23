"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

TIM, VANG, DUONG, AM, BIEN = "C9B4FF", "FFD36A", "FF8A6A", "6AC0FF", "3FA8D8"


def nen(d, u=0, sao=True):
    bg(d, "14143A/1E2A62/27508A", [("7A6AE0", 540, 1100, 720, .20)])
    if sao:
        for i in range(36):
            d.oval("FFFFFF", 1080*rnd(i), 620+700*rnd(i, 1), 2+3*rnd(i, 2), a=.55*(.5+.5*sin(u*1.8+i)))


def vt(d):
    """Vệ tinh thân dài có cần đo phía sau."""
    d.line("0A0C28", 14, (100, 0), (300, 0))
    d.line("D8DCF4", 7, (100, 0), (300, 0))
    d.oval("0A0C28", 300, 0, 24)
    d.oval(TIM, 300, 0, 16)
    d.shape("0A0C28", (-150, 44), (-110, -46), (110, -46), (110, 44))
    d.shape("5A7AD8/2C3C8C", (-134, 34), (-102, -36), (100, -36), (100, 34))
    d.line("BFD0FF", 5, (-116, -4), (100, -4))
    for i in range(5):
        d.line("BFD0FF", 4, (-80+38*i, -36), (-84+38*i, 34), a=.7)


def trieu(t):
    return .82*sin(tau*t/12.4*2.2)+.18*sin(tau*t/6.2*2.2+.6)


def giay(d, y, h=250, a=1):
    rrect(d, "0A0C28", 52, y-h/2-8, 976, h+16, 22, a=a)
    rrect(d, "F2EEFA", 60, y-h/2, 960, h, 16, a=a)
    for i in range(1, 16):
        d.line("CFC8E4", 3, (60+60*i, y-h/2+8), (60+60*i, y+h/2-8), a=a)
    d.line("A8A0C8", 4, (70, y), (1010, y), a=a)


def ghi(d, y, u, c, f=1, bien=88, a=1, nh=0., chay=.8):
    P = []
    for i in range(121):
        x = 84+912*i/120
        t = i*.10+u*chay
        v = trieu(t)
        if nh:
            v = v*.42+nh*(sin(i*2.13+1.7*sin(i*.7))*.6+sin(i*3.7+floor(u*chay*10)*0)*.5)
        P.append((x, y-bien*v))
    Q = part(P, f)
    d.line(c, 11, *Q, a=a)
    d.oval(c, *Q[-1], 17, a=a)


def dat(d, x, y, R, cat=False):
    glow(d, "7AB8FF", x, y, R*1.35, .35)
    d.oval("0A0C28", x, y, R+8)
    d.oval("4A98E0/2C64B8/1C3C80", x, y, R)
    for px, py, rx, ry in ((-.42, -.34, .36, .22), (-.30, .28, .20, .32), (.36, -.12, .28, .38), (.52, .44, .16, .10)):
        d.oval("6AC07A", x+px*R, y+py*R, rx*R*.9, ry*R*.9, a=.95)
    if cat:
        d.shape("0A0C28", (x, y), *arc(x, y, R+2, -1.15, .75))
        d.shape("8A5A4A", (x, y), *arc(x, y, R-8, -1.13, .73))
        d.shape("C87848", (x, y), *arc(x, y, R*.92, -1.13, .73))
        d.shape("FFB040", (x, y), *arc(x, y, R*.55, -1.13, .73))
        d.shape("FFF0B0", (x, y), *arc(x, y, R*.22, -1.13, .73))


def duong_suc(d, x, y, R, u, a=1, f=1):
    for sg in (-1, 1):
        for L in (1.55, 2.15, 2.9):
            P = []
            for i in range(41):
                th = mix(.62, pi-.62, i/40)
                r = R*L*sin(th)**2
                if r < R*1.0:
                    continue
                P.append((x+sg*r*sin(th), y-r*cos(th)))
            if len(P) > 3:
                P = P[::-1]     # đi ra gần cực nam địa lý, vào gần cực bắc
                d.line(VANG, 8, *part(P, f), a=.75*a)
                for q in range(2):
                    t = (u*.16+q/2+L) % 1
                    if t < f:
                        d.oval("FFFFFF", *on(P, t), 10, a=a)


def hat(d, x, y, dau, r=34, a=1):
    c = DUONG if dau > 0 else AM
    d.oval("0A0C28", x, y, r+6, a=a)
    d.oval(tone(c, .3)+"/"+c, x, y, r, a=a)
    d.line("FFFFFF", r*.24, (x-r*.5, y), (x+r*.5, y), a=a)
    if dau > 0:
        d.line("FFFFFF", r*.24, (x, y-r*.5), (x, y+r*.5), a=a)


def P3(x, y, z):
    """Khối nước nhìn xiên: x theo dòng, y ra xa, z lên."""
    return (540+330*x+150*y, 1330-190*y-250*z+26*x)


def khoi(d, u, chieu=1., a=1):
    T = [P3(*p) for p in ((-1.15, -1, .45), (1.15, -1, .45), (1.15, 1, .45), (-1.15, 1, .45))]
    B = [P3(*p) for p in ((-1.15, -1, -.45), (1.15, -1, -.45))]
    R = P3(1.15, 1, -.45)
    d.shape("0E3A70", T[1], T[2], R, B[1], a=a)
    d.shape("2A80C0/12407C", T[0], T[1], B[1], B[0], a=a)
    d.shape("54BCE4", *T, a=.92*a)
    for i in range(24):
        y = -0.9+1.8*rnd(i, 1)
        x = -1.1+(rnd(i)*2.2+u*.42*chieu) % 2.2
        p, q = P3(x, y, .45), P3(min(1.12, x+.22), y, .45)
        d.line("E8FAFF", 6, p, q, a=.5*a)
    d.line("E8FAFF", 7, *T, T[0], a=.5*a)


def tu(d, u, a=1, f=1):
    """Từ trường nền hướng xuống xuyên qua khối nước."""
    for x in (-.8, 0., .8):
        for y in (-.55, .55):
            p, q = P3(x, y, 1.45), P3(x, y, -1.15)
            d.line(VANG, 9, p, mix2(p, q, f*.44), a=a)
            if f > .9:
                m = mix2(p, q, .56)
                d.line(VANG, 9, m, q, a=.35*a)
                arr(d, VANG, 11, mix2(p, q, .2), mix2(p, q, .40), 1, a)
