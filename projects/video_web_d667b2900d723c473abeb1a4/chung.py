"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

VANG, XANH, HONG = "FFCF70", "7FE3F0", "FF8E8E"
RB = "Ảnh: R. Brown/NIST"
BAN = 1420


def nen(d, ban=True, k=0.):
    bg(d, "2C2A58/54478A/8E6A9C", [("FFB98A", 540, 1300, 760, .20)])
    if ban:
        d.rect("5C3A34/2E1C22", 0, BAN, 1080, 1920-BAN)
        d.line("B4806A", 8, (0, BAN), (1080, BAN))


def mat_so(d):
    """Mặt đồng hồ, bán kính 200, chưa có kim."""
    d.line("1C1630", 34, (-90, 176), (-120, 236))
    d.line("1C1630", 34, (90, 176), (120, 236))
    d.line("D09A4C", 20, (-90, 176), (-118, 232))
    d.line("D09A4C", 20, (90, 176), (118, 232))
    d.oval("1C1630", 0, 0, 212)
    d.oval("FFE2A0/D09A4C/8A5A2C", 0, 0, 200)
    d.oval("5A3A24", 0, 0, 172)
    d.oval("FFF9EA/E8DCC8", 0, 0, 164)
    for i in range(60):
        t = i*tau/60
        r = 132 if i % 5 == 0 else 146
        d.line("3A2E4A", 9 if i % 5 == 0 else 3, (r*sin(t), -r*cos(t)), (155*sin(t), -155*cos(t)))


def dong(d, x, y, s, t, a=1, c=HONG):
    """Đồng hồ ở (x, y); y là chân đồng hồ. t tính bằng giây trên mặt số."""
    if a <= 0 or s <= 0:
        return
    y = y-240*s
    stamp(d, mat_so, x, y, s, a=a)
    with d.group(x, y, 0, s):
        for L, w, q, m in ((82, 17, t/43200, "2A2140"), (120, 11, t/3600, "2A2140")):
            r = tau*q
            d.line(m, w, (-18*sin(r), 18*cos(r)), (L*sin(r), -L*cos(r)), a=a)
        r = tau*(floor(t)+min(1, (t % 1)*7))/60
        d.line(c, 7, (-34*sin(r), 34*cos(r)), (138*sin(r), -138*cos(r)), a=a)
        d.oval(c, 0, 0, 13, a=a)


T0 = 36610.


def bia(d, x, y, w=330, h=14, a=1):
    d.rect("4A3420", x-w/2-3, y-h-3, w+6, h+5, a=a)
    d.rect("F0DDB0/C8A878", x-w/2, y-h, w, h, a=a)


def vach(d, x, y, L, du, w=34, a=1, c=VANG, sang=0.):
    """Vạch thời gian: phần chung và mẩu dư."""
    rrect(d, "1C1630", x-7, y-w/2-7, L+du+14, w+14, 18, a=a)
    rrect(d, c, x, y-w/2, max(4, L), w, 12, a=a)
    for i in range(1, int(L//44)+1):
        d.line("7A5A2A", 4, (x+44*i, y-w/2+6), (x+44*i, y+w/2-6), a=.7*a)
    if du > 1:
        if sang:
            glow(d, XANH, x+L+du/2, y, 90, .7*sang)
        rrect(d, XANH, x+L, y-w/2, du, w, 10, a=a)


def nguoi(d, ao="4A78B8"):
    d.oval("1C1630", 0, -232, 54, 58)
    d.oval("F2B48C", 0, -232, 46, 50)
    d.shape("3A2430", (-50, -236), (-46, -300, 46, -300, 50, -236), (30, -262), (-24, -268))
    d.shape("1C1630", (-84, 8), (-80, -170, 80, -170, 84, 8))
    d.shape(ao, (-74, 0), (-70, -160, 70, -160, 74, 0))


NUI = ((-20, 1640), (150, 1500), (270, 1390), (390, 1210), (500, 1060), (590, 930), (650, 1000), (740, 1130), (830, 1230), (930, 1400), (1100, 1560))


def nui(d, k=1., a=1.):
    P = [(x, 1700-(1700-y)*k) for x, y in NUI]
    d.shape("8C7AB8/5C4E8C/342E5C", *P, (1100, 1920), (-20, 1920), a=a)
    d.shape("4A4078", *[(x, 1700-(1700-y)*k) for x, y in ((590, 930), (650, 1000), (740, 1130), (830, 1230), (930, 1400), (1100, 1560))], (1100, 1920), (680, 1920), (620, 1300), a=.55*a)
    d.shape("F6F4FF", *[(x, 1700-(1700-y)*k) for x, y in ((520, 1032), (590, 930), (650, 1000), (690, 1058), (640, 1044), (600, 1090), (566, 1040))], a=a)
