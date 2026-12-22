"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

from functools import lru_cache
NUOC = "9FE8DC"
CAM = "FFB27A"
XE = "Ảnh: NASA/JPL-Caltech/MSSS, Andrea Luck, CC BY 2.0"


def gon(x, wl=90., h=26., lech=0.):
    """Mặt gợn: đỉnh nhọn, rãnh tròn. lech > 0 thì sườn khuất gió dốc hơn."""
    t = (x/wl) % 1
    if lech:
        c = .5+.5*lech
        t = .5*t/c if t < c else .5+.5*(t-c)/(1-c)
    return h*(1-abs(sin(pi*t)))


def day_cat(d, y, wl=90., h=26., a=1., lech=0., mau="D98A55/A9582F/5B2A1A", x0=-20, x1=1100, cao=900, pha=0., vach=True):
    """Lớp cát hay đá có mặt gợn, y là mức đáy rãnh."""
    X = np.arange(x0, x1+8, 8)
    P = [(float(x), y-gon(x+pha, wl, h, lech)) for x in X]
    d.shape(mau, *P, (x1, y+cao), (x0, y+cao), a=a)
    d.line("FFD3A0", 5, *P, a=.75*a)
    if vach:
        for i in range(1, 7):
            Q = [(px, py*(1-.1*i)+(y)*.1*i+i*26) for px, py in P]
            d.line("6E3420", 3, *Q, a=(.42-.05*i)*a)
        for i in range(60):
            d.oval("FFD3A0", rnd(i)*(x1-x0)+x0, y+18+rnd(i, 1)*240, 2.5+2*rnd(i, 2), a=.35*a)


def troi(d, u, y=900):
    d.rect("70422F/B37850/E2B685", 0, 0, 1080, y)
    glow(d, "FFF1D0", 900, y-150, 420, .5)
    d.oval("FFFBEA", 900, y-150, 34)
    for i, c in enumerate(("B98058", "A06A48")):
        P = [(x, y-60+40*i-50*abs(sin(x*.0031+i*1.7))-22*sin(x*.011+i)) for x in range(-20, 1110, 30)]
        d.shape(c, *P, (1110, y+20), (-20, y+20), a=.75)


def gio(d, u, y, a=1., n=5, c="FFFFFF", v=520, cao=130):
    """Các vệt gió ngắn chạy sang phải."""
    for i in range(n):
        x = (u*v*(.8+.4*rnd(i))+i*420) % 1700-400
        yy = y-cao*rnd(i, 1)
        P = [(x+18*j, yy+10*sin(j*.5+i)) for j in range(16)]
        d.line(c, 5, *P, a=.55*a)


def mat_nuoc(u, x, bien=9.):
    return bien*(sin(x*.045-u*4.2)+.55*sin(x*.083-u*6+1)+.3*sin(x*.021-u*2))


def nuoc(d, u, y, day, a=1., bien=9., x0=-20, x1=1100, mau="7FC3BE/3C8086/1D4A56"):
    P = [(x, y+mat_nuoc(u, x, bien)) for x in range(int(x0), int(x1)+14, 14)]
    d.shape(mau, *P, (P[-1][0], day), (P[0][0], day), a=a)
    d.line("F2FFFA", 5, *P, a=.9*a)
    return P


@lru_cache(1)
def tang():
    def f(X, Z):
        w = X+.10*np.sin(Z*1.7)+.05*np.sin(Z*4+X)
        s = 1-np.abs(np.sin(np.pi*w/.46))
        r = np.random.default_rng(4).normal(0, .0035, X.shape)
        nut = np.exp(-((Z-.5*np.sin(X*1.3)+.2)/.014)**2)*.05
        return .060*s*(1+.18*np.sin(Z*2.3+X))+.02*np.sin(X*.7+Z*.8)+r-nut
    return mat_luoi(f, 260, 130, 5.4, 4.2, .55)


def mat_truoc(d, cam, z=2.1):
    """Mặt cắt phía trước của tảng đá: các lớp trầm tích chạy theo gợn."""
    def f(x):
        w = x+.10*sin(z*1.7)+.05*sin(z*4+x)
        return .060*(1-abs(sin(pi*w/.46)))*(1+.18*sin(z*2.3+x))+.02*sin(x*.7+z*.8)
    X = [-2.7+i*.03 for i in range(181)]
    def hang(k, g):
        return [cam.p((x, f(x)*g-k, z))[:2] for x in X]
    T = hang(0, 1)
    B = hang(.55, 0)
    d.shape("A56A45/6E3F2A/351C14", *T, *B[::-1])
    for i in range(1, 11):
        d.line("3E2016" if i % 2 else "D59A6A", 4, *hang(i*.045, max(0, 1-i*.12)), a=.42)
    d.line("F0C295", 5, *T, a=.8)


def tang_da(img, cam, mau=(.36, .17, .10)):
    m = Mesh3D(cam)
    with lighting(m, "nang_trua"):
        m.draw(tang(), color=mau)
    m.flush(img)
