"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

ANGIE = "Ảnh: Angie from Sawara, CC BY 2.0"
KINH = "7FE0D4"
CAM = "FFB45C"


def san(d, u, chan=1010):
    """Sân nắng chiều: trời ấm và nền gạch."""
    d.rect("8A4A3C/B8684A/D89A66", 0, 0, 1080, chan)
    glow(d, "FFD9A0", 820, chan-60, 520, .40)
    d.shape("5E6A44", (0, chan), (0, chan-90), (160, chan-150, 260, chan-60), (420, chan-110, 560, chan-50), (760, chan-120, 900, chan-60), (1000, chan-100, 1080, chan-70), (1080, chan), a=.85)
    d.rect("B98862/8E6248/5E3E30", 0, chan, 1080, 1920-chan)
    for i in range(9):
        y = chan+(1920-chan)*(i/9)**1.6
        d.line("6E4838", 3, (0, y), (1080, y), a=.5)
    for i in range(-8, 9):
        d.line("6E4838", 3, (540+i*70, chan), (540+i*330, 1920), a=.4)


@lru_cache(None)
def vien8(n=44):
    """Đường viền hình số tám, hai tâm ở ±1, bán kính .86."""
    P = []
    r, c = .86, 1.
    q0 = .62
    for i in range(n):
        q = -pi+q0+(tau-2*q0)*i/(n-1)
        P.append((c+r*cos(q), r*sin(q)))
    for i in range(n):
        q = q0+(tau-2*q0)*i/(n-1)
        P.append((-c+r*cos(q), r*sin(q)))
    return tuple(P)


def gach(d, x, y, r=0., s=70, h=62, c=KINH, a=1., lop=7, dep=.52, chot=True, nong=0, sang=0.):
    """Viên gạch kính nhìn chéo từ trên. (x, y) là tâm mặt đáy, h là bề cao, nong là số lớp trên còn nóng."""
    if r == 0 and sang <= 0 and s == int(s) and h == int(h):
        stamp(d, gach_goc, x, y, 1, 0, a=a, args=(s, h, c, lop, dep, chot, nong))
        return
    gach_ve(d, x, y, r, s, h, c, a, lop, dep, chot, nong, sang)


def gach_goc(d, s, h, c, lop, dep, chot, nong):
    gach_ve(d, 0, 0, 0., s, h, c, 1., lop, dep, chot, nong, 0.)


def gach_ve(d, x, y, r, s, h, c, a, lop, dep, chot, nong, sang):
    V = [(px*cos(r)-py*sin(r), (px*sin(r)+py*cos(r))*dep) for px, py in vien8()]
    V = [(px*s, py*s) for px, py in V]
    d.oval("2A1A14", x+6, y+8, s*(1+.86*abs(cos(r))), s*dep*(1+.9*abs(sin(r))), a=.35*a, k=2)
    for i in range(lop+1):
        yy = y-h*i/lop
        P = [(x+px, yy+py) for px, py in V]
        k = i/lop
        cc = blend(tone(c, -.35), tone(c, .15), k)
        if nong and i > lop-nong:
            cc = blend(cc, "FF7A2A", 1-(lop-i)/nong*.8)
        d.shape(cc, *P, a=(.34 if i < lop else .62)*a)
        d.line(tone(cc, -.30), 3.2, *P, P[0], a=.75*a)
        if i == lop:
            d.line(tone(cc, .65), max(3, s*.055), *P, P[0], a=.95*a)
    yt = y-h
    if chot:
        for g in (-1, 1):
            cx, cy = x+g*s*cos(r), yt+g*s*sin(r)*dep
            q = s*.36
            hh = s*.20
            d.oval(tone(c, -.40), cx, cy, q*1.06, q*dep*1.06, a=.9*a)
            d.rect(tone(c, -.15), cx-q, cy-hh, 2*q, hh, a=.8*a)
            d.oval(tone(c, -.15), cx, cy, q, q*dep, a=.9*a)
            d.oval(tone(c, .55), cx, cy-hh, q, q*dep, a=.95*a)
            if sang > 0:
                ring(d, CAM, s*.10, cx, cy-hh, q*1.25, q*dep*1.25, a=sang*a)


def so8(d, x, y, r, s, c, a=1., vien_="2A1A14", ghim=True):
    """Mảnh hình số tám nhìn thẳng từ trên."""
    with d.group(x, y, r, s):
        P = vien8()
        d.shape(vien_, *[(px*1.05, py*1.07) for px, py in P], a=.8*a)
        d.shape(c, *P, a=a)
        d.line(tone(c, .5), .06, *P, P[0], a=.8*a)
        if ghim:
            for g in (-1, 1):
                d.oval(tone(c, -.35), g, 0, .34, a=a)
                d.oval(tone(c, .45), g-.03, -.03, .27, a=a)


def tuong_thang(d, x0, y0, n, hang, s=58, h=48, a=1., bo=(), cam=(3, 4), dx=0.):
    """Tường thẳng, xếp lệch nửa viên theo hàng."""
    for j in range(hang):
        for i in range(n):
            if (i, j) in bo:
                continue
            gach(d, x0+i*4*s*.5*2*.5*2/1*.5+(s if j % 2 else 0)*1.0, y0-j*h, 0, s, h, CAM if (i, j) == cam else KINH, a, 4)


def cung(i, n, C, R, a0, a1, dep=.52):
    q = mix(a0, a1, (i+.5)/n)
    return C[0]+R*cos(q), C[1]+R*sin(q)*dep, q+pi/2
