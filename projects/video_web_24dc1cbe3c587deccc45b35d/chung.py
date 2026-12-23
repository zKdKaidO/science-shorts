"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

JAC = "Ảnh: Jacques, CC BY 2.0"
LUA = "F7A8C4"
SONG = "FFC46B"
SOI = "FFE98A"


def phong(d, u, san=1600):
    d.rect("2E4A40/223A34/13221F", 0, 0, 1080, 1920)
    glow(d, "8FC8A8", 760, 1000, 620, .16)
    if san:
        d.rect("4A3A2C/2A2018", 0, san, 1080, 1920-san)
        d.rect("7A624A", 0, san, 1080, 7, a=.8)


def rem(d, u, bien, x=540, y0=690, y1=1600, w=34, a=1., soi_=False, pha=0., c=LUA):
    """Tấm lụa nhìn nghiêng, treo dọc. bien là biên độ rung."""
    P = [(x+bien*sin(pi*i/30)*sin(u*9+pha)*(1+.25*sin(i*.5)), mix(y0, y1, i/30)) for i in range(31)]
    d.line("0E1A18", w+12, *P, a=.6*a)
    d.line(tone(c, -.25), w, *P, a=a)
    d.line(c, w*.62, *[(px-w*.10, py) for px, py in P], a=a)
    d.line("FFF0E0", w*.16, *[(px-w*.26, py) for px, py in P], a=.8*a)
    rrect(d, "0E1A18", x-90, y0-24, 180, 34, 12, a=a)
    rrect(d, "D8A860", x-82, y0-19, 164, 24, 9, a=a)
    if soi_:
        for i in range(2, 30, 2):
            px, py = P[i]
            d.line(SOI, 9, (px-w*.44, py-12), (px+w*.44, py+12), a=a)
    return P


def dan(d, x, y, s=1., nhan_=0., a=1.):
    """Đoạn bàn phím đàn nhìn hơi nghiêng, một phím được nhấn."""
    with d.group(x, y, 0, s):
        rrect(d, "0A0E0E", -190, -150, 380, 150, 16, a=a)
        rrect(d, "3A2A22/22160F", -182, -142, 364, 134, 12, a=a)
        rrect(d, "0A0E0E", -190, -12, 380, 206, 10, a=a)
        for i in range(5):
            n = 16*nhan_ if i == 2 else 0
            c = blend("F6F2EA", SONG, nhan_) if i == 2 else "F6F2EA"
            d.rect(c, -180+73*i, -4+n, 68, 186-n*.3, a=a)
            d.rect(tone(c, -.3), -180+73*i, 172+n*.6, 68, 12, a=a)
        for i in (0, 1, 3):
            d.rect("12181A", -130+73*i, -4, 42, 112, a=a)


def song(d, x, y, u, t0=0., v=430, n=4, chu=.62, qmo=.95, R=900, a=1., c=SONG, w=13, huong=0., r0=60, toi=1e9):
    """Các đợt sóng tròn lan từ (x, y) theo một hướng."""
    for i in range(int(R/(v*chu))+2):
        r = r0+((u-t0) % chu)*v+i*v*chu
        if u-t0 < (r-r0)/v or r > R or r > toi:
            continue
        d.line(c, w, *arc(x, y, r, huong-qmo, huong+qmo, n=30), a=a*(1-r/R)**.7)


def micro(d, x, y, s=1., a=1., c="C7D6DC"):
    with d.group(x, y, 0, s):
        d.line("0A0E0E", 22, (0, 60), (0, 260), a=a)
        d.line("8A9AA0", 11, (0, 60), (0, 260), a=a)
        d.shape("0A0E0E", (-80, 280), (-60, 250), (60, 250), (80, 280), a=a)
        rrect(d, "0A0E0E", -44, -64, 88, 132, 42, a=a)
        rrect(d, c, -36, -56, 72, 116, 35, a=a)
        for i in range(4):
            d.line(tone(c, -.4), 5, (-28, -28+22*i), (28, -28+22*i), a=a)


def tai_nghe(d, x, y, s=1., a=1.):
    """Tai người nhìn nghiêng, hướng trái."""
    with d.group(x, y, 0, s):
        P = smooth([(30, -120), (-50, -110), (-86, -40), (-66, 30), (-40, 76), (-10, 122), (34, 112), (40, 60), (70, 10), (84, -60), (30, -120)], 6)
        d.shape("2A1A14", *[(px*1.08, py*1.06) for px, py in P], a=a)
        d.shape("F2B48C", *P, a=a)
        d.line("A8684A", 11, *smooth([(42, -78), (-24, -78), (-48, -30), (-30, 20), (-8, 60)], 6), a=a)
        d.line("A8684A", 11, *smooth([(34, -30), (2, -34), (-10, 0), (12, 22)], 6), a=a)


def ghe(d, x, y, s=1., a=1., c="E8B070"):
    with d.group(x, y, 0, s):
        for q in (-70, 70):
            d.line("1A120C", 24, (q, 0), (q*1.1, 150), a=a)
            d.line(c, 14, (q, 0), (q*1.1, 146), a=a)
        rrect(d, "1A120C", -100, -24, 200, 48, 18, a=a)
        rrect(d, c, -92, -16, 184, 32, 13, a=a)
        rrect(d, "1A120C", 52, -230, 46, 230, 18, a=a)
        rrect(d, tone(c, -.1), 59, -223, 32, 218, 13, a=a)
