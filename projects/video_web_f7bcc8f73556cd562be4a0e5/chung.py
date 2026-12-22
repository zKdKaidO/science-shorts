"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

CAM, VANG, LANH, DOM, KEM = "FF7A3A", "FFD06A", "7AC8E8", "2A0C12", "FFF0D0"
TRANH = "Tranh: NASA, ESA, CSA, R. Crawford (STScI)"


def nen(d, u=0, sao=True):
    bg(d, "1E0A14/34101A/5A1C1A", [("C83A20", 540, 1250, 720, .20)])
    if sao:
        for i in range(44):
            d.oval("FFE8D8", 1080*rnd(i), 620+1240*rnd(i, 1), 2+3*rnd(i, 2), a=.5*(.5+.5*sin(u*1.7+i)))


@lru_cache(None)
def _nut(i):
    return smooth([(cos(tau*j/9+i)*(.55+.45*rnd(i*9+j)), sin(tau*j/9+i)*(.55+.45*rnd(i*9+j, 1))) for j in range(9)]+[(cos(i)*(.55+.45*rnd(i*9)), sin(i)*(.55+.45*rnd(i*9, 1)))], 4)


def hanh(d, x, y, R, u, khi=0., am=0., r=0.):
    """Hành tinh, phía trái được chiếu sáng. khi: độ dày lớp khí, am: mức nhiệt chia sang phía tối."""
    with d.group(x, y, r):
        if khi > 0:
            for i in range(9):
                d.oval("FFC8A0", 0, 0, R*(1+.30*khi*(1-i/9)), a=.055*min(1, khi*2))
            ring(d, "FFE0C0", 6, 0, 0, R*(1+.30*khi), a=.35*min(1, khi*2))
        glow(d, CAM, -R*.35, 0, R*1.5, .35)
        d.oval("12060A", 0, 0, R+8)
        d.oval("3A1016", 0, 0, R)
        if am > 0:
            d.oval("A83A20", 0, 0, R, a=.75*am)
        for i in range(15):
            q = .80*R*sqrt(rnd(i, 4))
            b = tau*rnd(i, 5)
            d.line("FF5A28", 5, *[(q*cos(b)+R*.16*px, q*sin(b)+R*.16*py) for px, py in _nut(i)], a=.55)
        n = 24
        for i in range(n):
            t = i/n
            w = R*(.28-1.05*t)
            P = [(R*cos(b)*(1 if cos(b) < 0 else 0), R*sin(b)) for b in [pi/2+pi*j/30 for j in range(31)]]
            Q = [(w*cos(b)*1., R*sin(b)) for b in [pi*1.5-pi*j/30 for j in range(31)]]
            d.shape(blend("FFE0A0", "FF6A30", t) if am <= 0 else blend(blend("FFE0A0", "FF6A30", t), "F08A48", am*.7), *P, *Q, a=.085)


def sao_(d, x, y, R, u):
    glow(d, VANG, x, y, R*2.1, .7)
    glow(d, "FFFFFF", x, y, R*1.3, .5)
    d.oval("FFF6DC/FFD27A", x, y, R)


def giay(d, x, y, c, k=1., r=0.):
    if k <= 0:
        return
    with d.group(x, y, 0, k):
        rrect(d, "12060A", -176, -72, 352, 152, 14, a=.5)
        rrect(d, c, -170, -78, 340, 148, 10)
        d.rect(tone(c, .25), -44, -100, 88, 40, a=.85)


def dinh(img, x, y, s, k, c="3A1016"):
    if k > .6 and 150 < x < 930:
        lab(img, s, x, y, 58, c, ease(k, .6, 1.), box=None, black=True)


def thuoc(d, x, y0, y1, muc, c=CAM, a=1):
    """Cột nhiệt: đáy y0, đỉnh y1, muc trong 0…1."""
    rrect(d, "12060A", x-46, y1-46, 92, y0-y1+60, 46, a=a)
    rrect(d, "5A2A2C", x-34, y1-34, 68, y0-y1+40, 34, a=a)
    d.oval("12060A", x, y0+40, 92, a=a)
    d.oval(c, x, y0+40, 78, a=a)
    h = (y0-y1)*muc
    d.rect(tone(c, .25)+"/"+c, x-22, y0-h, 44, h+20, a=a)
    for i in range(10):
        y = mix(y0-10, y1, i/9)
        d.line(KEM, 5, (x+50, y), (x+76, y), a=.6*a)


def bong(d, x, y, R, sang=1., c=VANG):
    glow(d, c, x, y-R*.3, R*2.3, .75*sang)
    rrect(d, "12060A", x-R*.42, y+R*.72, R*.84, R*.66, R*.12)
    for i in range(3):
        d.line("A89A94", R*.11, (x-R*.34, y+R*(.88+.17*i)), (x+R*.34, y+R*(.88+.17*i)))
    d.shape("12060A", *arc(x, y-R*.12, R*1.06, pi*.78, pi*2.22), (x+R*.40, y+R*.84), (x-R*.40, y+R*.84))
    d.shape(tone(c, .55), *arc(x, y-R*.12, R*.96, pi*.78, pi*2.22), (x+R*.32, y+R*.76), (x-R*.32, y+R*.76))
    d.line(CAM, R*.09, (x-R*.2, y+R*.6), (x-R*.25, y), (x-R*.08, y+R*.12), (x, y-R*.06), (x+R*.08, y+R*.12), (x+R*.25, y), (x+R*.2, y+R*.6))


def mat_lava(d, u, tan):
    d.rect("FF9A3A/E84A1C", 0, 0, 1080, 1920)
    for i in range(18):
        glow(d, "FFE08A", 1080*rnd(i), 700+1200*rnd(i, 1), 150+60*sin(u*1.3+i), .45)
    for j in range(8):
        z = j/7
        y = mix(690, 1900, z**1.5)
        s = mix(60, 235, z)
        for i in range(-1, 9):
            x = 60+i*s*1.75+(j % 2)*s*.85+22*sin(u*.5+j)
            if -s < x < 1080+s:
                k = 1-tan*(.35+.4*rnd(i+20, j))
                Q = [(x+px*s*k, y+py*s*.42*k) for px, py in _nut(i+j*11+20)]
                d.line("FFD27A", 16, *Q, a=.5)
                d.shape("4A1A18/22080E", *Q)
    d.rect("1E0A14/6A1E1A", 0, 0, 1080, 660)
    d.line("FFB060", 12, *[(x, 660+10*sin(x*.02)) for x in range(0, 1100, 20)], a=.9)
    for i in range(26):
        t = (u*.25+rnd(i, 6)) % 1
        d.oval("FFD27A", 1080*rnd(i, 7)+30*sin(u+i), 1700-1050*t, 6*(1-t)+2, a=1-t)
