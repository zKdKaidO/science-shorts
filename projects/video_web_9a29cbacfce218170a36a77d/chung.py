"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

MAX = "Ảnh: Maxence, CC BY 2.0"
XANH = "6FF3FF"


def bien(d, u, k=0.):
    """Nước biển sâu. k tăng thì sáng hơn."""
    d.rect(blend("050B18", "123A58", k)+"/"+blend("040814", "0C2840", k)+"/"+blend("02040A", "061524", k), 0, 0, 1080, 1920)
    for i in range(70):
        x = (rnd(i)*1140+u*(4+7*rnd(i, 3))) % 1140-30
        y = (rnd(i, 1)*1960+u*(9+8*rnd(i, 4))) % 1960-20
        d.oval("CFE8F2", x, y, 1.5+2.4*rnd(i, 2), a=(.14+.30*k)*(.6+.4*sin(u+i)))


def sang(d, x, y, r=18, a=1., u=0.):
    """Đốm phát quang."""
    stamp(d, sang_goc, x, y, r/10, 0, a=a)


def sang_goc(d):
    x, y, r, a = 0, 0, 10., 1.
    d.oval(XANH, x, y, r*5.5, a=.22*a, k=3)
    d.oval(XANH, x, y, r*2.6, a=.45*a, k=3)
    d.oval("B8FBFF", x, y, r, a=.95*a)
    d.oval("FFFFFF", x, y, r*.5, a=a)


def ngon(d, x, y, r, s, a=1., sg=0.):
    """Một ngón đuôi, gốc ở (x, y), chỉ về hướng r."""
    with d.group(x, y, r, s):
        than(d, "D98A6A", [(0, 0), (26, 3), (52, -2), (78, 2)], (17, 15, 12, 7), .85*a)
        than(d, "FFE2D0", [(0, -2), (26, 1), (52, -4), (74, 0)], (8, 7, 5, 3), .8*a)
    if sg > 0:
        for t in (.25, .55, .85):
            sang(d, x+78*s*t*cos(r), y+78*s*t*sin(r), 9*s, sg*a)


def sen(d, x, y, r=0., s=1., u=0., mo=1., a=1., sg=0., than_=1., uon=.0, thieu=-1, dem=0.):
    """Bathydevius nhìn nghiêng, mũ hướng +x. mo là độ mở mũ, sg là độ phát sáng, than_ là độ hiện thân."""
    B = lambda px: uon*46*sin(px*.012-u*2.4)
    with d.group(x, y, r, s):
        t = than_*a
        H = 62+104*mo
        L = 205-34*(1-mo)
        if t > .01:
            d.oval("FFB59A", 20, 0, 300, 210, a=.10*t, k=3)
            # mái chèo đuôi có dãy ngón
            y1 = B(-190)
            d.shape("E8A890/B86A58", (-70, B(-70)-26), (-140, B(-140)-60, -210, y1-104, -262, y1-92), (-296, y1-40, -296, y1+40, -262, y1+92), (-210, y1+104, -140, B(-140)+60, -70, B(-70)+26), a=.50*t)
            for i in range(6):
                q = (i-2.5)*.26
                d.line("FFE2D0", 3, (-90, B(-90)+8*(i-2.5)), (-190, y1+22*(i-2.5), -262, y1+34*(i-2.5)), a=.55*t)
        for i in range(9):
            q = (i-4)/4
            if i == thieu:
                continue
            y1 = B(-190)
            bx, by = -262-24*(1-q*q), y1+88*q
            rr = pi-q*.85+.10*sin(u*2+i)
            if t > .01:
                ngon(d, bx, by, rr, .82, .85*t)
            if sg > 0:
                for f in (.3, .75):
                    sang(d, bx+64*f*cos(rr), by+64*f*sin(rr), 8, sg*(.75+.25*sin(u*3+i)))
        if t > .01:
            P = [(-150, B(-150)), (-80, B(-80)), (0, B(0)), (70, B(70))]
            than(d, "D98A72", P, (44, 92, 104, 84), .50*t)
            than(d, "FFD8C4", [(p, q-14) for p, q in P], (18, 44, 50, 40), .35*t)
            # nội tạng cam đỏ nhìn xuyên qua
            than(d, "C8402E", [(-60, B(-60)+4), (-10, B(-10)+8), (34, B(34)+2)], (24, 52, 30), .85*t)
            than(d, "FF9A5A", [(-46, B(-46)-2), (-8, B(-8)), (24, B(24)-4)], (9, 20, 10), .85*t)
            # mũ trùm
            d.shape("FFD0BC/C87A68", (50, B(50)-40), (84, -H*.95, 140, -H*1.12, L, -H), (L+26, -H*.4, L+26, H*.4, L, H), (140, H*1.12, 84, H*.95, 50, B(50)+40), a=.42*t)
            d.shape("5A2A30", (L-4, -H*.93), (L+20, -H*.4, L+20, H*.4, L-4, H*.93), (L-34, H*.45, L-34, -H*.45, L-4, -H*.93), a=.45*t)
            ring(d, "FFF0E4", 7, L-4, 0, 23, H*.97, a=.9*t)
            for i in range(5):
                q = (i-2)/2.4
                d.line("FFE8DA", 3, (62, B(60)+24*q), (120, H*1.02*q, L-6, H*.92*q), a=.6*t)
            d.line("FFFFFF", 7, (92, -H*.74), (130, -H*.93, 170, -H*.92), a=.75*t)
        if sg > 0:
            n = 13
            for i in range(n):
                q = tau*i/n
                sang(d, L-4+23*cos(q), H*.97*sin(q), 8, sg*(.7+.3*sin(u*3.3+i*2)))
            for i in range(10):
                q = rnd(i)*2-1
                X = 84+rnd(i, 1)*(L-110)
                sang(d, X, H*.9*q*(X/L), 6, sg*(.55+.45*sin(u*2.6+i*3)))
            for i in range(5):
                sang(d, -120+42*i, B(-120+42*i)+(24 if i % 2 else -24), 5.5, sg*(.5+.5*sin(u*2.2+i)))


def ham_ca(d, mo, u=0., a=1.):
    """Nhìn từ trong miệng cá: hai hàm răng ở mép trên và mép dưới vùng hình."""
    for g in (-1, 1):
        y0 = 1180+g*mix(210, 520, mo)
        P = [(-20, y0+g*150), (180, y0+g*40, 380, y0, 540, y0), (700, y0, 900, y0+g*40, 1100, y0+g*150), (1100, y0+g*900), (-20, y0+g*900)]
        if g < 0:
            P = [(-20, y0-150), (180, y0-40, 380, y0, 540, y0), (700, y0, 900, y0-40, 1100, y0-150), (1100, -20), (-20, -20)]
        d.shape("241A26" if g > 0 else "1A121C", *P, a=a)
        for i in range(9):
            x = 70+118*i
            yy = y0+g*(150*((x-540)/560)**2-6)
            h = 92+46*rnd(i, g+3)
            d.shape("E8F4F2/8FA8AC", (x-24, yy+g*8), (x+24, yy+g*8), (x+3, yy-g*h), a=a)


def tau_lan(d, x, y, s=1., den=1., r=0., a=1.):
    with d.group(x, y, r, s):
        if den > 0:
            for i in range(5):
                k = .5+.12*i
                d.shape("FFE6A0", (76, 6), (900, -330*k), (900, 330*k), (76, 26), a=.050*den*a)
        rrect(d, "0A0E14", -120, -74, 200, 60, 20, a=a)
        rrect(d, "FFC23E/E08A1E", -114, -68, 188, 48, 16, a=a)
        rrect(d, "0A0E14", -108, -20, 176, 92, 12, a=a)
        rrect(d, "56636E/303A44", -102, -14, 164, 80, 9, a=a)
        for i in range(3):
            d.line("0A0E14", 6, (-60+46*i, -14), (-60+46*i, 66), a=a)
        d.oval("0A0E14", 70, 16, 24, a=a)
        d.oval("FFF6D0" if den > .3 else "56636E", 74, 16, 17, a=a)
        d.line("56636E", 9, (54, 60), (104, 74), (128, 56), a=a)
        d.line("FFC23E", 5, (-20, -74), (-26, -400, -10, -800, -20, -1200), a=.7*a)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
