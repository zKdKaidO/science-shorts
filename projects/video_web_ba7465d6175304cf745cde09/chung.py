"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

XANH, DO, TR = "9BE870", "FF6A4A", "F2F6FA"


def troi(d, u=0, dat=None):
    bg(d, "14305A/2C5C94/6FA0C8" if dat else "0E2244/1D4478/3A72A8", [("8FC4EC", 540, 1100, 760, .22)])
    for i in range(7):
        x = (rnd(i)*1500-u*(14+10*rnd(i, 2))) % 1500-200
        y = 700+i*120
        d.oval("FFFFFF", x, y, 190+60*rnd(i, 1), 20, a=.13, k=3)
    if dat:
        d.rect("4E7A52/2C4A3A", 0, dat, 1080, 1920-dat)
        d.line("8CB07C", 7, (0, dat), (1080, dat))


def x59(d, c="F2F6FA"):
    """X-59 nhìn ngang, mũi bên trái, dài 900."""
    B = [(-450, 0), (-300, -16), (-150, -30), (-100, -46), (-50, -48), (60, -44), (150, -58), (220, -84), (330, -84), (400, -46), (440, -14), (436, 8), (300, 26), (60, 26), (-150, 18), (-450, 0)]
    d.shape("0C1830", (300, -70), (392, -202), (452, -202), (436, -30))
    d.shape(c, (308, -66), (396, -192), (442, -192), (426, -30))
    d.line("0C1830", 14, *B)
    d.shape("FFFFFF/D8E2EC/9FB2C6", *B)
    d.shape("22345A", (-40, 14), (330, 18), (420, 34), (40, 32))
    d.oval("2A3A54", 205, -62, 13, 22)
    d.line("22345A", 8, (-440, 4), (-150, 16), (60, 22))
    d.shape("1B3A66", (-112, -40), (-70, -42), (-66, -24), (-118, -22))
    d.shape("9CD4F4", (-106, -37), (-75, -38), (-72, -28), (-110, -26))


def cu(d):
    """Máy bay kiểu cũ: mũi ngắn, vòm kính cao, cửa hút dưới bụng."""
    B = [(-330, 0), (-230, -28), (-190, -34), (-150, -84), (-90, -92), (-30, -52), (180, -46), (330, -22), (330, 14), (150, 34), (40, 74), (-60, 78), (-90, 30), (-230, 18), (-330, 0)]
    d.shape("0C1830", (190, -40), (276, -186), (342, -186), (330, -14))
    d.shape("C8D2DE", (198, -40), (282, -176), (332, -176), (320, -14))
    d.line("0C1830", 14, *B)
    d.shape("E6ECF4/B4C0CE/7C8EA4", *B)
    d.shape("9CD4F4", (-172, -44), (-140, -78), (-92, -84), (-50, -52))
    d.shape("3A4A64", (-20, 8), (240, 12), (300, 30), (30, 28))


def kim(d, x, y, r, v):
    d.oval("0C1830", x, y, r*1.12)
    d.oval("F4F1E4/D8D4C0", x, y, r)
    for i in range(13):
        t = pi*(1.15-1.3*i/12)
        d.line("2A3450", r*.035, (x+r*.86*cos(t), y-r*.86*sin(t)), (x+r*(.68 if i % 3 == 0 else .76)*cos(t), y-r*(.68 if i % 3 == 0 else .76)*sin(t)))
    t = pi*(1.15-1.3*(.5+.5*v))
    d.line(DO, r*.06, (x-r*.16*cos(t), y+r*.16*sin(t)), (x+r*.74*cos(t), y-r*.74*sin(t)))
    d.oval("2A3450", x, y, r*.09)


def may_do(d, x, y, s=1, v=0):
    with d.group(x, y, 0, s):
        d.line("0C1830", 22, (0, 80), (-60, 250))
        d.line("0C1830", 22, (0, 80), (60, 250))
        kim(d, 0, 0, 110, v)


def nguoi(d):
    shade(d, 0, 4, 90, 18, .4)
    for c, g in (("0C1830", 12), ("F2B48C", 0)):
        d.oval(c, 0, -262, 44+g/2, 50+g/2)
    d.shape("3A2A2A", (-46, -270), (-40, -330, 40, -330, 46, -270), (30, -292), (-20, -296))
    d.line("0C1830", 46, (-22, -110), (-26, -10))
    d.line("0C1830", 46, (22, -110), (26, -10))
    d.line("34507C", 34, (-22, -110), (-26, -10))
    d.line("34507C", 34, (22, -110), (26, -10))
    rrect(d, "0C1830", -58, -214, 116, 126, 40)
    rrect(d, "F0C050", -51, -207, 102, 112, 34)
    d.oval("E09A74", 40, -258, 13, 18)


def tai_cho(d, x, y, u, a=1):
    for i in range(2):
        t = (u*.7+i/2) % 1
        ring(d, XANH, 7, x, y, 40+70*t, a=a*(1-t))


def duong_bang(d, x, y, w, h, u=0):
    """Đường băng nhìn thẳng, cắt trong khung."""
    d.rect("7FB4E0/C8E0F0", x-w/2, y-h/2, w, h*.45)
    d.rect("B89A6A/8C6E48", x-w/2, y-h*.05, w, h*.55)
    d.shape("4A4E58", (x-w*.03, y-h*.05), (x+w*.03, y-h*.05), (x+w*.30, y+h/2), (x-w*.30, y+h/2))
    for i in range(5):
        t = ((i+u*.6) % 5)/5
        k0, k1 = t**2, min(1, (t+.09)**2)
        d.line("FFFFFF", 3+w*.02*k0, (x, y-h*.05+h*.55*k0), (x, y-h*.05+h*.55*k1))
    d.line("FFFFFF", 4, (x-w*.03, y-h*.05), (x-w*.29, y+h/2), a=.8)
    d.line("FFFFFF", 4, (x+w*.03, y-h*.05), (x+w*.29, y+h/2), a=.8)


def hud(d, x, y, w, h, u, a=1):
    d.line(XANH, 6, (x-w*.12, y-h*.12), (x-w*.04, y-h*.12), (x, y-h*.06), (x+w*.04, y-h*.12), (x+w*.12, y-h*.12), a=a)
    for i in (-1, 1):
        d.line(XANH, 5, (x+i*w*.34, y-h*.3), (x+i*w*.34, y+h*.3), a=a)
        for j in range(7):
            yy = y-h*.3+h*.6*(((j+u*.4) % 7)/7)
            d.line(XANH, 5, (x+i*w*.34, yy), (x+i*w*.30, yy), a=a)


def buong(d, u, trai=0, phai=0, bat=1):
    """Buồng lái nhìn từ ghế ngồi."""
    d.rect("26324A/141C2E", 0, 0, 1080, 1920)
    for sg, e in ((-1, trai), (1, phai)):
        P = [(540+sg*x, y) for x, y in ((372, 720), (560, 640), (560, 1200), (372, 1130))]
        d.line("0A101C", 26, *P, P[0])
        d.shape("5FA4DC/BFE0F4", *P)
        d.oval("FFFFFF", 540+sg*470, 1000+14*sin(u+sg), 120, 24, a=.5, k=3)
        d.line(XANH, 12, *P, P[0], a=e)
    rrect(d, "0A101C", 192, 680, 696, 500, 40)
    d.rect("0C141E", 220, 708, 640, 444)
    if bat > 0:
        h = 444*bat
        duong_bang(d, 540, 930, 640, h, u)
        if bat > .95:
            hud(d, 540, 930, 640, 444, u)
    d.shape("0E1626", (0, 1260), (300, 1220), (780, 1220), (1080, 1260), (1080, 1920), (0, 1920))
    for i, x in enumerate((230, 560)):
        rrect(d, "05080E", x-10, 1290, 300, 260, 24)
        rrect(d, "10284A", x+4, 1304, 272, 232, 16)
        for j in range(5):
            w = 60+150*rnd(j+i*7)+30*sin(u*1.3+j+i)
            d.line((XANH, "6FC8FF")[(i+j) % 2], 11, (x+34, 1340+j*40), (x+34+w, 1340+j*40), a=.85)
    d.line("05080E", 54, (540, 1920), (540, 1690))
    rrect(d, "05080E", 440, 1610, 200, 100, 40)


def song_xien(d, X0, y0, y1, dich, u, a=1, c="FFFFFF", w=8, k=1.0, xong=1):
    """Các mặt sóng xiên về sau. X0: gốc trên thân, dich: chỗ tới dưới đất."""
    for i, (x0, x1) in enumerate(zip(X0, dich)):
        P = [(mix(x0, x1, s**1.15), mix(y0, y1, s)) for s in [j/16 for j in range(17)]]
        d.line(c, w, *part(P, xong), a=a)
        t = (u*.45+i*.13) % 1
        if t < xong:
            d.oval(XANH if c == "FFFFFF" else c, *on(P, t), 10, a=a)
