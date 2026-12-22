"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

NOAA = "Ảnh: NOAA"
KHAN = "Ảnh: Christin Khan, NOAA"
WELLES = "Ảnh: Whit Welles, CC BY 3.0"
BOT = "DFFBF4"
NGOC = "3FC7B0"
CAM = "FFB070"


def bien(d, u, sau=0., s=1.):
    """Mặt biển nhìn thẳng từ trên xuống, gợn sóng ngắn trôi chéo."""
    d.rect("0F4A63/0A3550/06213A", 0, 0, 1080, 1920)
    glow(d, "2B8AA0", 760, 420, 900, .35)
    glow(d, "031427", 240, 1700, 900, .5)
    for i in range(110):
        x = (rnd(i)*1240+u*(10+8*rnd(i, 1))) % 1240-80
        y = (rnd(i, 2)*2000+u*6) % 2000-40
        w = (26+60*rnd(i, 3))*s
        d.line("8FD6E0", 3*s, (x, y), (x+w*.5, y-9*s, x+w, y+2*s), a=(.10+.16*rnd(i, 4))*(1-sau)*(.6+.4*sin(u*1.3+i)))


def ve_bot(d, x, y, r, a=1., i=0):
    """Một cụm bọt nổi: nền ngọc lục, lõi trắng."""
    d.oval(NGOC, x, y, r*2.1, a=.34*a, k=3)
    for k in range(7):
        q = k*2.4+i
        p = r*(.25+.75*rnd(i, k))
        rr = r*(.26+.30*rnd(i, k+9))
        d.oval("A8EFE2", x+p*cos(q), y+p*sin(q), rr, a=.50*a)
        d.oval("FFFFFF", x+p*cos(q)-rr*.2, y+p*sin(q)-rr*.25, rr*.62, a=.75*a)


def vong_bot(d, cx, cy, R, a0, a1, n=30, r=26, u=0., a=1., ry=None):
    """Các cụm bọt nằm trên cung từ a0 tới a1."""
    for i in range(n):
        q = i/n*tau
        lo, hi = min(a0, a1), max(a0, a1)
        for z in (q-tau, q, q+tau):
            if lo <= z <= hi:
                e = min(1, abs(a1-z)*2.2+.12)
                w = 1+.05*sin(u*1.6+i)
                ve_bot(d, cx+R*w*cos(z)+8*sin(i*3), cy+(ry or R)*w*sin(z)+8*cos(i*5), r*(.45+.55*e)*(.8+.4*rnd(i, 7)), a*min(1, e*1.6), i)


def ca_con(d, cx, cy, R, u, n=70, a=1., s=1.):
    """Đàn cá bạc xoay quanh giữa."""
    for i in range(n):
        q = rnd(i)*tau+u*(.5+.35*rnd(i, 1))
        p = R*sqrt(rnd(i, 2))*(1+.06*sin(u*2+i))
        x, y = cx+p*cos(q), cy+p*sin(q)*.95
        t = q+pi/2+.5*sin(u*2+i)+.5
        c = "F3FCFF" if i % 3 else "9FD0DA"
        l = (13+7*rnd(i, 3))*s
        d.oval("04182A", x+4, y+7, l*.8, l*.35, a=.35*a)
        d.shape(c, (x+l*cos(t), y+l*sin(t)), (x-l*.35*sin(t), y+l*.35*cos(t)), (x-l*cos(t), y-l*sin(t)), (x+l*.35*sin(t), y-l*.35*cos(t)), a=a)
        d.line(c, 3*s, (x-l*cos(t), y-l*sin(t)), (x-l*1.45*cos(t+.3), y-l*1.45*sin(t+.3)), a=a)


def voi(d, cx, cy, R, q, s=1., chieu=1, vay=0., a=1., sang=0., mau=("20394A", "3E6074", "7FA3B3"), tay=1.):
    """Cá voi nhìn từ trên, thân cong theo đường tròn tâm (cx, cy). q là góc của mõm, vay là độ nghiêng vây."""
    L = 430*s
    dam, giua, nhat = mau
    P = []
    for i in range(10):
        z = q-chieu*(i/9)*L/R
        P.append((cx+R*cos(z), cy+R*sin(z)))
    t = lambda i: atan2(P[max(i-1, 0)][1]-P[min(i+1, 9)][1], P[max(i-1, 0)][0]-P[min(i+1, 9)][0])
    d.line("020C16", 90*s, *[(p[0]+26*s, p[1]+40*s) for p in P[1:8]], a=.28*a)
    # đuôi
    h = t(9)
    ex, ey = P[9]
    with d.group(ex, ey, h, s):
        for g in (-1, 1):
            d.shape(dam, (14, 0), (-10, g*20, -30, g*74, -62, g*92), (-50, g*50, -44, g*18, -36, 0), a=a)
            d.shape(giua, (6, g*4), (-14, g*22, -32, g*64, -54, g*80), (-46, g*46, -40, g*18, -32, g*4), a=.8*a)
    # hai vây ngực rất dài
    bx, by = P[3]
    h = t(3)
    with d.group(bx, by, h, s):
        for g in (-1, 1):
            rong = mix(1, .62, vay)
            c = blend("C9DDE2" if tay > .5 else giua, "FFCFA0", sang)
            w = [(20, g*34), (20-36*tay, g*(34+58*tay)), (20-86*tay, g*(34+112*tay)), (20-148*tay, g*(34+142*tay))]
            than(d, dam, w, (46*rong, 44*rong, 34*rong, 12), a)
            than(d, c, w, (32*rong, 32*rong, 23*rong, 6), a*.95)
            for i in range(4):
                z = w[1][0]+(w[3][0]-w[1][0])*i/3+16*rong, w[1][1]+(w[3][1]-w[1][1])*i/3
                d.oval(c, *z, 8*(1-.12*i), a=a)
    W = [s*v for v in (44, 86, 104, 106, 100, 86, 66, 46, 30, 20)]
    than(d, dam, P, [w+8*s for w in W], a, 5)
    than(d, giua, P, W, a, 5)
    than(d, nhat, P[1:8], [w*.36 for w in W[1:8]], a*.35, 5)
    h = t(0)
    with d.group(*P[0], h, s):
        for i in range(9):
            d.oval(nhat, -10-(i % 3)*24, -22+22*(i//3), 5, a=.8*a)
    with d.group(*P[2], t(2), s):
        d.oval("0E202C", 14, -7, 9, 4, a=a)
        d.oval("0E202C", 14, 7, 9, 4, a=a)
    with d.group(*P[6], t(6), s):
        d.shape(dam, (24, 0), (-6, -11), (-22, 0), (-6, 11), a=a)
    return P


def duoi_nuoc(d, u, mat=600):
    d.rect("3F8C9E/2A7488", 0, 0, 1080, mat)
    d.rect("2E9AAA/0D5470/04213A", 0, mat, 1080, 1920-mat)
    for i in range(7):
        x = 90+170*i+30*sin(u*.4+i)
        d.shape("BFF5F0", (x, mat), (x+70, mat), (x+190-60*i*.3, 1920), (x-60-40*i*.3, 1920), a=.05+.03*sin(u*.7+i*2))
    P = [(x, mat+9*sin(x*.012+u*1.5)+5*sin(x*.031-u*2)) for x in range(-20, 1120, 40)]
    d.line("F4FFFF", 7, *P, a=.85)


def voi_ngang(d, x, y, r=0., s=1., lat=1., ha=0., a=1.):
    """Cá voi nhìn ngang, mõm hướng phải. lat < 0 thì quay trái, ha là độ há miệng."""
    with d.group(x, y, r, s*lat, s):
        than(d, "14303F", [(-120, 0), (-300, 16), (-430, -14)], (120, 62, 24), a)
        d.shape("1B3A4B", (-420, -14), (-470, -40, -520, -84, -560, -82), (-530, -40, -520, -14, -470, 0), (-520, 24, -540, 40, -556, 62), (-500, 50, -450, 24, -420, 2), a=a)
        d.shape("5B8093/31566A/1B3A4B", (-330, -16), (-240, -78, -60, -104, 90, -84), (170, -70, 214, -40-60*ha, 236, -14-90*ha), (190, 6-60*ha), (120, 18), (-120, 66), (-260, 40), a=a)
        d.shape("E4EFEF/A9C4C9", (-190, 46), (-60, 86, 60, 96+60*ha, 150, 66+80*ha), (196, 40+80*ha, 226, 14+70*ha, 232, 0+50*ha), (150, 20+10*ha), (0, 32), (-120, 40), a=a)
        for i in range(6):
            d.line("6E929B", 3, (-120+10*i, 52+4*i), (0, 66+i*4+16*ha, 90, 62+i*3+40*ha, 190-6*i, 24+i*5+52*ha), a=.7*a)
        if ha > .05:
            d.shape("D98A80/7A3A40", (120, 16), (194, 4-60*ha), (226, -16-76*ha), (222, 8+52*ha), (150, 22+16*ha), a=a)
        d.shape("4B7083", (-70, -88), (-104, -118, -124, -116, -136, -104), (-150, -84), a=a)
        d.oval("0B1A22", 118, 4-16*ha, 8, 7, a=a)
        d.oval("FFFFFF", 120, 1-16*ha, 2.5, a=a)
        for i in range(6):
            d.oval("7FA0AE", 110+20*i, -62+7*i-30*ha*(i/6), 6, a=a)
        than(d, "14303F", [(40, 48), (0, 130), (-90, 190), (-170, 206)], (50, 50, 36, 10), a)
        than(d, "D8E7E8", [(38, 50), (0, 128), (-86, 184), (-160, 200)], (32, 34, 24, 6), a)
