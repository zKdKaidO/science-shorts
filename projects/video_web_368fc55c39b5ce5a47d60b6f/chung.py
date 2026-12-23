"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

DEN = "6DF08A"
VANG = "FFC94A"
LAM = "4FB8F0"
CX, CY, RI, RO = 540, 1400, 270, 400


def xuong(d, u, ban=1480):
    d.rect("3A3230/2A2422/16120F", 0, 0, 1080, 1920)
    glow(d, "B07A4A", 540, 880, 760, .24)
    d.rect("5A4636/2E2219", 0, ban, 1080, 1920-ban)
    d.rect("8A6A4C", 0, ban, 1080, 7, a=.8)


def vom(d, a=1., vien=0., day=0., u=0., x=CX, y=CY, s=1., rung_=0.):
    """Vòm ghép từ nhiều khối, day là mức điện đã nạp 0..1."""
    n = 11
    with d.group(x, y, 0, s):
        d.oval("08060A", 0, 88, 470, 34, a=.5*a, k=1)
        for g in (-1, 1):
            rrect(d, "4A4440", g*335-105, 4, 210, 78, 10, a=a)
            rrect(d, "8E8880/6A645E", g*335-98, 8, 196, 62, 8, a=a)
        for i in range(n):
            q0, q1 = pi+pi*i/n+.010, pi+pi*(i+1)/n-.010
            j = rung_*3*sin(u*40+i)
            P = arc(0, j, RO, q0, q1, n=8)+arc(0, j, RI, q1, q0, n=8)
            t = min(1, max(0, day*1.15-abs(i-5)/40))
            d.shape("26221F", *arc(0, j, RO+5, q0-.004, q1+.004, n=8), *arc(0, j, RI-5, q1+.004, q0-.004, n=8), a=a)
            c = ("B9B2A8", "A9A299", "C2BBB0")[i % 3]
            d.shape(tone(c, .15)+"/"+c+"/"+tone(c, -.25), *P, a=a)
            if t > 0:
                d.shape(VANG, *P, a=.42*t*a)
            for k in range(5):
                q = mix(q0, q1, .15+.7*rnd(i, k))
                r = mix(RI+18, RO-18, rnd(i, k+9))
                d.oval("4A4440", r*cos(q), j+r*sin(q), 4+4*rnd(k, i), a=.55*a)
            d.line("FFFFFF", 4, *arc(0, j, RO-7, q0+.02, q1-.02, n=6), a=.35*a)
        if vien > 0:
            d.line(VANG, 12, *arc(0, 0, RO+10, pi, tau, n=60), a=vien*a)
            d.line(VANG, 12, *arc(0, 0, RI-10, pi, tau, n=60), a=vien*a)


def den(d, sang, u=0., x=CX, y=1290, s=1., a=1.):
    with d.group(x, y, 0, s):
        if sang > 0:
            d.oval(DEN, 0, 0, 230, a=.40*sang*a, k=3)
            d.oval(DEN, 0, 0, 110, a=.55*sang*a, k=3)
        c = blend("3E5A48", DEN, sang)
        d.shape("101A14", (-34, 38), (-34, -14), (-34, -58, 34, -58, 34, -14), (34, 38), a=a)
        d.shape(tone(c, .3)+"/"+c, (-28, 34), (-28, -12), (-28, -50, 28, -50, 28, -12), (28, 34), a=a)
        rrect(d, tone(c, -.35), -38, 30, 76, 16, 6, a=a)
        d.oval("FFFFFF", -11, -20, 7, 13, a=(.35+.5*sang)*a)
        if sang > .3:
            for i in range(8):
                q = i*tau/8+.39
                d.line(DEN, 7, (78*cos(q), -8+78*sin(q)), (102*cos(q), -8+102*sin(q)), a=sang*a)


DAY1 = tuple(smooth([(520, 1335), (516, 1410), (440, 1450), (330, 1440), (250, 1430)], 8))
DAY2 = tuple(smooth([(560, 1335), (564, 1410), (640, 1450), (750, 1440), (830, 1430)], 8))


def day_dien(d, a=1., f=0., c=VANG):
    for P, m in ((DAY1, "E0604A"), (DAY2, "5AA0E0")):
        d.line("0C0A0A", 17, *P, a=a)
        d.line(m, 10, *P, a=a)
        if f > 0:
            d.line(c, 15, *part(P, f), a=a)
            d.oval("FFF6D0", *on(P, f), 17, a=a)


def can(d, x, y, s=1., a=1.):
    """Quả cân, (x, y) là giữa đáy."""
    with d.group(x, y, 0, s):
        d.shape("0E0C0C", (-78, 0), (-64, -96), (64, -96), (78, 0), a=a)
        d.shape("7F8C9A/55616E/38424C", (-71, -5), (-58, -90), (58, -90), (71, -5), a=a)
        ring(d, "0E0C0C", 22, 0, -110, 26, a=a)
        ring(d, "8A97A5", 13, 0, -110, 26, a=a)
        d.line("C9D6E2", 6, (-52, -78), (-62, -18), a=.7*a)


def cho_can(i):
    return ((540, 978), (392, 978), (688, 978), (466, 846), (614, 846))[i]


def tam_ke(d, a=1.):
    rrect(d, "2A1F16", 290, 974, 500, 26, 8, a=a)
    rrect(d, "A8794A", 294, 976, 492, 18, 6, a=a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("120E0C", 28, *P, a=.6*a)
        d.oval("120E0C", 0, 56, 17, a=.6*a)
        d.line(c, 17, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)


def nhanh():
    """Nhánh carbon trong mặt cắt, trải từ mép trái vào sâu."""
    return (((-20, 900), (150, 880), (300, 930), (460, 880), (640, 920), (820, 870), (1000, 910)),
            ((-20, 1180), (170, 1210), (330, 1160), (520, 1200), (700, 1150), (880, 1200), (1030, 1170)),
            ((-20, 1480), (180, 1450), (350, 1500), (540, 1450), (720, 1500), (900, 1450), (1020, 1490)),
            ((300, 930), (340, 1030), (300, 1100)), ((640, 920), (620, 1010), (690, 1070)), ((820, 870), (870, 970), (840, 1060)),
            ((170, 1210), (130, 1300), (190, 1370)), ((520, 1200), (480, 1290), (540, 1360)), ((880, 1200), (930, 1290), (890, 1370)),
            ((350, 1500), (320, 1590), (390, 1660)), ((720, 1500), (760, 1600), (700, 1680)), ((180, 1450), (120, 1560), (170, 1650)), ((900, 1450), (950, 1560), (900, 1650)))


NHANH = tuple(tuple(smooth(P, 8)) for P in nhanh())


def xi_mang(d, u):
    d.rect("2A2422/16120F", 0, 0, 1080, 1920)
    d.rect("857D74/6E675F/544E48", 0, 760, 1080, 1000)
    for i in range(70):
        d.oval(("9A9187", "615A53", "A79E93")[i % 3], rnd(i)*1080, 780+960*rnd(i, 1), 12+26*rnd(i, 2), 9+20*rnd(i, 3), a=.45)
    d.rect("C2B9AC", 0, 756, 1080, 8, a=.8)
    d.rect("2E2A27", 0, 1752, 1080, 10, a=.8)


def e_(d, x, y, s=1., a=1.):
    d.oval("6A4A08", x, y, 19*s, a=a)
    d.oval("FFE79A", x, y, 15*s, a=a)
    d.line("4A3408", 5*s, (x-7*s, y), (x+7*s, y), a=a)
