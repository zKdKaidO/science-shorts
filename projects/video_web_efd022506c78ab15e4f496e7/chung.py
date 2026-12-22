"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

PRINCE = "Ảnh: Mike Prince, CC BY 2.0"
CHI = "FF7A66"
NANG = "FFD76A"
IRE = [(-10, 51.6), (-8.5, 51.6), (-6.4, 52.2), (-6.1, 53.3), (-5.5, 54.4), (-6.1, 55.2), (-7.4, 55.3), (-8.5, 54.4), (-10, 54.2), (-9.6, 53.3), (-10.3, 52.2)]
ANH_ = [(-5.6, 50.1), (-3.5, 50.3), (-1.2, 50.7), (1.3, 51.2), (.9, 51.6), (1.7, 52.7), (.3, 53), (-.1, 53.8), (-1.5, 55), (-2, 56), (-3.3, 56), (-2.1, 57.4), (-4, 57.6), (-3.1, 58.6), (-5, 58.6), (-5.8, 57.5), (-5.6, 56.3), (-4.8, 55.5), (-5, 54.8), (-3.2, 54.9), (-3, 53.7), (-4.5, 53.3), (-4.3, 52.7), (-5.2, 51.9), (-3.2, 51.4), (-4.2, 51.2)]
PHAP = [(-4.8, 48.4), (-1.6, 48.7), (-1.5, 49.7), (.2, 49.6), (1.6, 50.6), (2.6, 51), (2.6, 38), (-5, 38)]


def hai_do(d, u, luoi=True):
    d.rect("2F7E97/1F5F7C/123F5C", 0, 0, 1080, 1920)
    glow(d, "7FC9D2", 300, 500, 800, .22)
    if luoi:
        for i in range(8):
            d.line("BFE6EA", 2, (60+i*137, 0), (60+i*137, 1920), a=.13)
        for i in range(14):
            d.line("BFE6EA", 2, (0, 60+i*137), (1080, 60+i*137), a=.13)
    for i in range(70):
        x = (rnd(i)*1200+u*7) % 1200-60
        y = rnd(i, 1)*1900
        d.line("CFF0F0", 3, (x, y), (x+16, y-8, x+32, y), a=.20*(.6+.4*sin(u*1.4+i)))


def chim(d, x, y, r, s=1., u=0., vo=1., a=1., mau="1F2A36"):
    """Chim hải âu Manx nhìn từ trên: cánh dài hẹp, lưng sẫm. r là hướng mỏ."""
    f = .86+.14*sin(u*7)*vo
    with d.group(x, y, r, s):
        with d.group(10, 26):
            for g in (-1, 1):
                d.shape("04141F", (30, 0), (6, g*90*f, -26, g*170*f, -52, g*200*f), (-40, g*120*f, -26, g*50*f, -24, 0), a=.28*a)
        for g in (-1, 1):
            d.shape("F2F6F6", (36, g*4), (18, g*70*f, -10, g*150*f, -54, g*206*f), (-44, g*140*f, -34, g*60*f, -26, g*6), a=a)
            d.shape(mau, (32, g*3), (12, g*70*f, -16, g*150*f, -56, g*204*f), (-38, g*140*f, -26, g*60*f, -22, g*4), a=a)
            for i in range(4):
                d.line(tone(mau, .25), 3, (-8-8*i, g*(40+30*i)*f), (-28-7*i, g*(58+34*i)*f), a=.6*a)
        than(d, mau, [(70, 0), (30, 0), (-40, 0), (-84, 0)], (20, 42, 38, 20), a)
        than(d, tone(mau, .18), [(64, -3), (28, -4), (-36, -4)], (10, 22, 16), .7*a)
        d.shape(mau, (-70, -12), (-112, -22), (-104, 0), (-112, 22), (-70, 12), a=a)
        d.line("3E4A55", 7, (76, 0), (96, 2), a=a)
        d.oval("FFFFFF", 66, 7, 3, a=a)


def dao(d, x, y, s=1., a=1., to=True):
    with d.group(x, y, 0, s):
        d.oval("BFEFEA", 0, 4, 96, 78, a=.25*a)
        P = [(82, 0), (74, 44, 30, 62), (-10, 74, -66, 50), (-92, 20, -78, -24), (-52, -66, 4, -58), (62, -56, 82, 0)]
        d.shape("FFE9B0/E3C27E/B58B4E", *P, a=a)
        d.oval("8FAE6B", -8, -6, 50, 34, a=.9*a)
        d.oval("6E9458", -18, -12, 28, 18, a=.8*a)
        if to:
            d.oval("5A3B22", 14, 8, 24, 15, a=a)
            for i in range(9):
                q = i*tau/9
                d.line("A9753F", 4, (14+24*cos(q), 8+14*sin(q)), (14+20*cos(q+.9), 8+11*sin(q+.9)), a=a)
            d.oval("FFF8E8", 10, 6, 8, 10, a=a)


def mat_troi(d, x, y, r, a=1., u=0.):
    glow(d, NANG, x, y, r*3.4, .6*a)
    for i in range(12):
        q = i*tau/12+u*.12
        d.line("FFE7A0", r*.12, (x+r*1.25*cos(q), y+r*1.25*sin(q)), (x+r*1.6*cos(q), y+r*1.6*sin(q)), a=.85*a)
    d.oval("FFF6CF/FFD76A/FFB23E", x, y, r, a=a)


def dong_ho(d, x, y, r, gio, a=1., vien="FFE9B0", mat="FFFDF4"):
    """Đồng hồ kim. gio tính bằng giờ."""
    d.oval("051722", x+r*.05, y+r*.10, r*1.05, a=.4*a)
    d.oval(tone(vien, -.45), x, y, r*1.03, a=a)
    d.oval(vien, x, y, r*.97, a=a)
    d.oval(mat, x, y, r*.82, a=a)
    for i in range(12):
        q = i*tau/12
        d.line("33505E", r*(.055 if i % 3 == 0 else .03), (x+r*.70*sin(q), y-r*.70*cos(q)), (x+r*.60*sin(q), y-r*.60*cos(q)), a=a)
    h, m = gio/12*tau, (gio % 1)*tau
    d.line("1F2A36", r*.095, (x, y), (x+r*.42*sin(h), y-r*.42*cos(h)), a=a)
    d.line("1F2A36", r*.06, (x, y), (x+r*.62*sin(m), y-r*.62*cos(m)), a=a)
    d.oval(CHI, x, y, r*.08, a=a)


def ban_do(lon, lat):
    return (lon+24)*41.5, 1500-(lat-48)*70


def lech(p, q, k=.20, n=40):
    """Đường bay thật: xuất phát xoay thêm theo chiều kim đồng hồ rồi cong về đích."""
    vx, vy = q[0]-p[0], q[1]-p[1]
    return [(p[0]+vx*t-vy*k*sin(pi*t), p[1]+vy*t+vx*k*sin(pi*t)) for t in [i/n for i in range(n+1)]]
