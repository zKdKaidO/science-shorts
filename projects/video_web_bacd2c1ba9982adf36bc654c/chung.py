"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

JON = "Ảnh: NASA/JPL/SwRI/MSSS, Björn Jónsson, CC BY 3.0"
SCH = "Ảnh: NASA/JPL/SwRI/MSSS, Paul Schenk, CC BY 3.0"
VIBA = "Ảnh: NASA-JPL/SwRI/Univ. Leicester"
AM = "FF9A5C"
LANH = "BFEAFF"


def sao(d, u, n=90, y1=1920):
    d.rect("0A1026/070B1A/03050C", 0, 0, 1080, 1920)
    glow(d, "2B4A86", 250, 380, 700, .30)
    for i in range(n):
        x, y = rnd(i)*1080, rnd(i, 1)*y1
        d.oval("FFFFFF", x, y, 1.4+2.2*rnd(i, 2)**3, a=(.35+.5*rnd(i, 3))*(.7+.3*sin(u*1.5+i*2)))


def moc(d, x, y, r):
    """Sao Mộc phía xa."""
    glow(d, "FFCB8A", x, y, r*1.7, .30)
    d.oval("F0C79A/D8A273/8A5B40", x, y, r)
    for i, (t, c) in enumerate(((-.55, "B67A52"), (-.28, "F6DDB8"), (-.05, "A9663F"), (.22, "F3D2A4"), (.46, "B98058"))):
        w = r*sqrt(1-t*t)
        d.oval(c, x, y+t*r, w*.985, r*.075, a=.65)
    d.oval("C4553A", x+r*.35, y+r*.30, r*.16, r*.09, a=.8)
    d.oval("03050C", x+r*.42, y+r*.3, r*1.05, a=.35, k=3)


def bang(d, x0, y0, w, h, u=0., a=1., day="2B6E9C", am=0., nut=True):
    """Cột băng trong mờ. am trộn màu ấm vào phần đáy."""
    if h <= 2:
        return
    top, giua = "F2FCFF", "8CCBEA"
    d.rect(top+"/"+blend(giua, "D9A79A", am)+"/"+blend(day, AM, am), x0, y0, w, h, a=a)
    if nut:
        for i in range(max(3, int(w/90))):
            x = x0+w*(i+.5+.5*rnd(i))/max(3, int(w/90))
            P = [(min(x0+w-4, max(x0+4, x+14*sin(j*1.7+i*2))), y0+h*j/9) for j in range(10)]
            d.line("FFFFFF", 4, *P, a=.20*a)
        for i in range(int(w*h/14000)):
            d.oval("FFFFFF", x0+8+rnd(i, 5)*(w-16), y0+rnd(i, 6)*h, 3+5*rnd(i, 7), a=.22*a)
    d.rect("FFFFFF", x0, y0, w, 10, a=.9*a)


def juno(d, x, y, r=0., s=1., nghieng=1.):
    """Tàu Juno: thân lục giác, ba cánh pin dài."""
    with d.group(x, y, 0, s, s*nghieng):
        for i in range(3):
            with d.group(0, 0, r+i*tau/3+.5):
                d.line("9FB3C8", 7, (30, 0), (76, 0))
                for j in range(4):
                    q = 78+j*62
                    d.shape("1B2C55", (q, -27), (q+58, -27), (q+58, 27), (q, 27))
                    d.shape("3E63B0/274682", (q+4, -23), (q+54, -23), (q+54, 23), (q+4, 23))
                    d.line("8FB4F0", 2, (q+29, -23), (q+29, 23), a=.7)
                    d.line("8FB4F0", 2, (q+4, 0), (q+54, 0), a=.7)
        P = [(56*cos(r+i*tau/6), 56*sin(r+i*tau/6)) for i in range(6)]
        d.shape("6A5A34", *P)
        P = [(48*cos(r+i*tau/6), 48*sin(r+i*tau/6)) for i in range(6)]
        d.shape("FFE1A0/D9A650/8A6426", *P)
        d.oval("F4F6FA/C9D3E0/8796AA", 0, 0, 33)
        d.oval("FFFFFF", -8, -9, 11, a=.7)
        d.oval("55657A", 0, 0, 6)


def song_am(d, u, x, y0, y1, bien=12, wl=46, a=1., w=6, c=AM, v=90., tat=0.):
    """Sóng ấm đi thẳng từ dưới (y0) lên trên (y1). tat là phần mờ dần khi lên cao."""
    if y0-y1 < 12:
        return
    n = max(6, int((y0-y1)/7))
    P = [(x+bien*sin((mix(y0, y1, i/n)+u*v)/wl*tau), mix(y0, y1, i/n)) for i in range(n+1)]
    if tat <= 0:
        d.line(c, w, *P, a=a)
    else:
        m = 6
        for j in range(m):
            q = P[j*n//m:(j+1)*n//m+1]
            if len(q) > 1:
                d.line(c, w, *q, a=a*max(0, 1-tat*(j+.5)/m))
