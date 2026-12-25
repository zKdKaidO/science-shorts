"""Máy chiếu phim nhựa. p là số vòng đĩa chốt, off là số ô phim đã kéo, góc theo radian."""
from .ve import *
from math import atan2, asin, sqrt, floor

BRASS = '7a5220/f9dc98/8c5b22'
BRASS2 = 'ffe9b0/c98f3c/5d3913'
STEEL = 'd6eef7/5e8fa8/1b3a4d'
IRON = '2f5364/1c3947/0e2029'
DARK = '0a1016'
AMBER = '59290b/c67a24/59290b'
RED = 'ff927a/e8372c/8b0f18'
CREAM = 'fff6df/f0dcb4/d9bb85'
N = 16                     # số tư thế trong một lần nảy
P, IW, IH, FW = 190, 210, 152, 350   # bước ô, ảnh, bề rộng phim (tỉ lệ phim 35 mm)
MX, MY, MW, MH = 205, 520, 670, 485  # khung hình trên tường


def cao(i):
    q = (i % N)/N
    q = 2*min(q, 1-q)
    return 1-q*q


# ── Quả bóng và dải phim ─────────────────────────────────────────────────────
def _bong_do(d, cham=1.):
    d.oval('4a0a12', 0, 0, 25.5)
    d.oval(RED, 0, 0, 24, k=2)
    d.oval('ff6b52/e02f28/8e1019', 0, 0, 24, a=.85)
    d.oval('ffd9c8', -3, -14, 11, 5, a=.35, k=3)
    if cham:
        d.oval('ffffff', 9, -5, 6.4*cham)


def qua_bong(d, x, y, s=1., nen=0., cham=1.):
    with d.group(x, y, s=s*(1+.08*nen), sy=s*(1-.11*nen), anchor=(0, 24 if nen else 0)):
        _bong_do(d, cham)


def _o_hinh(d, i):
    d.rect(CREAM, -IW/2, -IH/2, IW, IH)
    d.rect('b98a58/8a5d38', -IW/2, 52, IW, IH/2-52)
    d.rect('6d4428', -IW/2, 51, IW, 2.4)
    h = cao(i)
    d.oval('4b2c1c', 0, 58, 17+13*h, 5, a=.62-.4*h, k=3)
    nen = 1. if i % N == N//2 else 0.
    qua_bong(d, 0, 27-92*h+(24 if nen else 0), 1., nen)


def _o_mong(d, i):
    """Các mảng không chồng nhau, để cộng dồn đúng nhiều hình mờ."""
    y = 27-92*cao(i)
    d.shape(CREAM, (-IW/2, -IH/2), (IW/2, -IH/2), (IW/2, 52), (0, 52), *arc(0, y, 24, pi/2, pi/2-tau, 40), (0, 52), (-IW/2, 52))
    d.rect('b98a58/8a5d38', -IW/2, 52, IW, IH/2-52)
    d.shape('5a0b14', *ring(0, y, 23, 24.5, 0, tau, 40))
    d.shape('ff6b52/e02f28/8e1019', *arc(0, y, 23, 0, tau, 40))
    d.oval('ffffff', 9, y-5, 6.4)


def o_hinh(d, i, x, y, a=1.):
    stamp(d, _o_hinh if a >= 1 else _o_mong, x, y, a=a, args=(i % N,))


def _nen_phim(d):
    d.rect(AMBER, -FW/2, -P/2, FW, P, k=1)
    d.rect('2c1204', -IW/2-5, -IH/2-5, IW+10, IH+10, a=.85)
    for side in (-1, 1):
        for j in range(4):
            y = -P/2+P*(j+.5)/4
            d.shape('070b10', *rrect(side*141-15, y-10.5, 30, 21, 6))
            d.line('ffd08a', 1.6, (side*141-10, y+11), (side*141+10, y+11), a=.6)
        d.line('ffcf83', 2, (side*(FW/2-1), -P/2), (side*(FW/2-1), P/2), a=.7)


def phim(d, off, y0, y1, ve=None):
    """Dải phim trong mặt phẳng của nó. Ô i nằm ở y=(i-off)*P. ve(i): độ hiện của hình vẽ."""
    for i in range(floor(y0/P+off-.5), floor(y1/P+off+.5)+1):
        y = (i-off)*P
        stamp(d, _nen_phim, 0, y)
        a = 1. if ve is None else ve(i)
        if a < 1:
            d.rect('f3e6c8/dfcaa0', -IW/2, y-IH/2, IW, IH)
        o_hinh(d, i, 0, y, a)


# ── Bức tường ────────────────────────────────────────────────────────────────
def phong(d, sang=.5):
    d.rect('070a14/141d2b/090c13', 0, 0, 1080, 1920)
    d.oval('3a4a5e', 540, 760, 760, 620, a=.25+.25*sang, k=3)
    for side in (-1, 1):
        with d.group(540, 0, s=side, sy=1):
            for j in range(4):
                x = 372+j*46
                d.shape('5c1420/a52a34/3a0a14', (x, 470), (x+50, 470), (x+50, 1010, x+44, 1040), (x+6, 1040), (x, 1010, x, 1000), k=1)
            d.rect('240a10', 366, 470, 4, 560, a=.7)
    d.rect('8c5b22/ffe2a0/7a4d1c', 120, 474, 840, 11)
    for x in (120, 960):
        d.oval(BRASS2, x, 479, 13)


def _o_tb(ds):
    """Trung bình ánh sáng cộng dồn trong một khoảng nhìn: [(off, w)]."""
    s, out, gop = 0., [], {}
    for o, w in ds:
        o = round(o, 4)
        gop[o] = gop.get(o, 0)+w
    for o, w in sorted(gop.items(), key=lambda v: -v[1]):
        if w > 0:
            s += w
            out.append((o, w/s))
    return out, s


def man(d, ds, toi=0.):
    """ds: các (vị trí phim, trọng số sáng). toi: phần thời gian bị che."""
    x, y = MX+MW/2, MY+MH/2
    k = MW/IW
    d.rect('05070b', MX-16, MY-16, MW+32, MH+32)
    d.rect('d8cfba/a89d88', MX-6, MY-6, MW+12, MH+12, a=.18)
    d.rect('10151c', MX, MY, MW, MH)
    rows, s = _o_tb(ds)
    with hop(d, MX, MY, MW, MH), d.group(x, y, s=k):
        for off, a in rows:
            f = off-floor(off)
            for i in ((floor(off),) if f < 1e-6 else (floor(off), floor(off)+1)):
                yy = (i-off)*P
                for g in (-P/2, IH/2):
                    d.rect('0b0806', -IW/2, yy+g, IW, (P-IH)/2, a=a)
                o_hinh(d, i, 0, yy, a)
        if s <= 0:
            d.rect('0a0d12', -IW/2, -IH/2, IW, IH)
    if toi > 0:
        d.rect('06090e', MX, MY, MW, MH, a=toi)
    d.oval('fff2cf', x, y, 420, 330, a=.10*(1-toi), k=3)


# ── Cơ cấu chữ thập. Đơn vị: khoảng cách hai trục = 1 ───────────────────────
B = sqrt(.5)


def banh(p):
    """Góc bánh chữ thập (số phần tư vòng). Đứng yên khi chốt ở ngoài rãnh."""
    n = floor(p)
    f = (p-n-.5)*tau
    if f <= -pi/4:
        return float(n)
    if f >= pi/4:
        return n+1.
    return n+.5+atan2(B*sin(f), 1-B*cos(f))/(pi/2)


@lru_cache(None)
def _chu_thap():
    w, day, rl = .080, .285, .566
    dl = asin(w/B)
    g = np.arccos((1+B*B-rl*rl)/(2*B))
    pts = []
    for k in range(4):
        t = k*pi/2
        c, s = cos(t), sin(t)
        lo = [(day+w*cos(a), w*sin(a)) for a in np.linspace(-pi/2, -3*pi/2, 11)]
        lo = [(B*cos(dl), -w)]+lo+[(B*cos(dl), w)]
        pts += [(x*c-y*s, x*s+y*c) for x, y in lo]
        al = t+pi/4
        pts += arc(0, 0, B, t+dl, al-g, 5)[1:]
        cx, cy = cos(al), sin(al)
        a0 = atan2(B*sin(al-g)-cy, B*cos(al-g)-cx)
        a1 = atan2(B*sin(al+g)-cy, B*cos(al+g)-cx)
        while a1 > a0:
            a1 -= tau
        pts += arc(cx, cy, rl, a0, a1, 18)[1:]
        pts += arc(0, 0, B, al+g, t+pi/2-dl, 5)[1:-1]
    return [(float(x), float(y)) for x, y in pts]


def _ve_banh(d):
    q = _chu_thap()
    with d.group(.018, .03):
        d.shape('04090d', *q, a=.55)
    with d.group(.006, .012):
        d.shape('4b2d0e', *q)
    d.shape('fff0bd/dda44a/8a5520', *q)
    with d.group(s=.955):
        d.shape('b97d31/f6cf82/a86a26', *q)
    d.oval('6d431a', 0, 0, .205)
    d.oval(BRASS2, 0, 0, .185)
    d.oval('17252e', 0, 0, .085)
    d.oval(STEEL, 0, 0, .068)


def _ve_dia(d):
    d.oval('04090d', .02, .04, .87, a=.6, k=3)
    d.oval('0f2833', 0, 0, .822)
    d.oval('cfe9f3/4f8199/183848', 0, 0, .81)
    d.oval('8cb9cb/3d6b80/1d4152', 0, 0, .775)
    for i in range(5):
        d.shape('a7cfdf', *ring(0, 0, .60+i*.036, .604+i*.036), a=.22)


def _ve_khoa(d):
    pts = arc(0, 0, .55, .791, tau-.791, 56)
    c = arc(1, 0, .727, pi+.566, pi-.566, 24)
    q = pts+c
    with d.group(.014, .024):
        d.shape('04090d', *q, a=.5)
    d.shape('ffefb9/d79c43/7c4b1b', *q)
    with d.group(s=.93):
        d.shape('c58a3b/f3ca7c/a4672a', *q)
    d.oval('6d431a', 0, 0, .15)
    d.oval(STEEL, 0, 0, .125)
    d.oval('17252e', 0, 0, .05)


def _ve_chot(d):
    d.oval('04090d', .01, .02, .088, a=.6)
    d.oval('6e1a10', 0, 0, .070)
    d.oval('ffd0b0/ff6a3c/b02a14', 0, 0, .066)
    d.oval('fff4e4', -.018, -.022, .022, a=.85)


def co_cau(d, p, x, y, s, huong, banh_a=1., dx=0., dia=1.):
    """Tâm bánh chữ thập ở (x,y). huong: góc nhìn từ bánh sang trục đĩa."""
    with d.group(x, y, r=huong, s=s):
        f = -(p-.5)*tau              # đĩa quay ngược chiều kim đồng hồ
        stamp(d, _ve_dia, 1, 0, r=pi+f, a=dia)
        stamp(d, _ve_khoa, 1, 0, r=pi+f, a=dia)
        if banh_a > 0:
            stamp(d, _ve_banh, dx, 0, r=(banh(p)-.5)*pi/2, a=banh_a)
        with d.group(1, 0, r=pi+f):
            stamp(d, _ve_chot, B, 0, a=dia)


# ── Cả máy. Trục sâu của hình chiếu xiên đi về phía phải, hơi lên ──────────
AX, AY, KC = 440, 1400, 230       # tâm bánh, khoảng cách trục
HU = atan2(105, -205)
KX, KY = AX+KC*cos(HU), AY+KC*sin(HU)
S = 150/P
RS_ = 4*150/tau
ZX, ZY = .72, -.20
GX, GY = AX+RS_+ZX*198, 1150+ZY*198     # tâm cửa chiếu trên hình
CX, CY, CR = 888, 1222, 138             # trục cánh chắn
GOC_TIA = atan2(GY-CY+0., (900-CX)/ZX)


def _rang(d):
    for i in range(16):
        with d.group(r=(i+.5)*tau/16):
            d.shape('ffe3a1/9a6426', (RS_-3, -8), (RS_+11, -4), (RS_+11, 4), (RS_-3, 8))
    d.oval('5b3714', 0, 0, RS_+1)
    d.oval(BRASS2, 0, 0, RS_-1)
    d.oval('a56a29/f1c677/9a6028', 0, 0, RS_-12)
    for i in range(6):
        with d.group(r=i*tau/6):
            d.oval('23170c', 0, -56, 14)


def truc_rang(d, w, a=1.):
    for z in (300, 72):
        d.batch and None
        if z == 72:
            d.line(BRASS, 46, (AX+ZX*72, AY+ZY*72), (AX+ZX*300, AY+ZY*300), a=a)
            d.line('fff1c4', 5, (AX+ZX*72, AY+ZY*72-12), (AX+ZX*300, AY+ZY*300-12), a=.6*a)
        stamp(d, _rang, AX+ZX*z, AY+ZY*z, r=w*pi/2, a=a)
    d.line(STEEL, 26, (AX, AY), (AX+ZX*72, AY+ZY*72), a=a)


def mat_phim(d):
    return phang(d, ZX*S, ZY*S, 0, S, GX, GY)


def phim_may(d, off, tren=-1.05, duoi=4.5):
    """Phim đặt ngược đầu trong máy, thấu kính lật lại trên tường."""
    with hop(d, 0, 1022, 1080, 830), mat_phim(d), d.group(r=pi):
        phim(d, off, -duoi*P, -tren*P)


def _tam_cua(d):
    q = [(-195, -122), (195, -122), (195, 122), (-195, 122), (-195, -122),
         (-IW/2-4, -IH/2-4), (-IW/2-4, IH/2+4), (IW/2+4, IH/2+4), (IW/2+4, -IH/2-4), (-IW/2-4, -IH/2-4)]
    d.shape('c9e4ef/426b7e/152f3c', *q, a=.93)
    d.line('eefaff', 3, (-IW/2-4, -IH/2-4), (IW/2+4, -IH/2-4))
    d.line('0a1a22', 3, (-IW/2-4, IH/2+4), (IW/2+4, IH/2+4))
    for x in (-178, 178):
        for y in (-104, 104):
            d.oval(BRASS2, x, y, 8)


def den(d, sang=1.):
    x, y = 170, GY
    d.oval('ffd58a', x+20, y, 260, 190, a=.38*sang, k=3)
    d.shape('ffe9b4', (x+70, y-24), (GX-70, GY-48), (GX-70, GY+58), (x+70, y+24), a=.20*sang)
    d.shape('fff6da', (x+70, y-10), (GX-70, GY-26), (GX-70, GY+34), (x+70, y+10), a=.20*sang)
    d.shape('0b151b', *rrect(x-104, y-76, 176, 156, 22))
    d.shape('4f7688/284653/101f28', *rrect(x-100, y-72, 168, 148, 20))
    for i in range(5):
        d.rect('09141a', x-82+i*24, y-60, 9, 34, a=.8)
    d.oval('8a5a24', x+62, y, 22, 46)
    d.oval('fffbe6/ffd77e/e79a35' if sang > .2 else '776a50/3b3428', x+66, y, 16, 38, k=2)


def kinh(d):
    y = GY
    d.shape(IRON, (790, y-44), (872, y-34), (872, y+34), (790, y+44))
    d.shape(BRASS, (790, y-50), (806, y-50), (806, y+50), (790, y+50))
    d.line('ffeec0', 3, (792, y-46), (804, y-46))
    d.line('9cc7d8', 4, (808, y-30), (870, y-24), a=.6)
    d.oval('0b1b24', 872, y, 14, 34)
    d.oval('e8fbff/6fb1cc/1e4a5f', 874, y, 10, 28)


def tia(d, sang):
    if sang > 0:
        d.shape('ffedbd', (884, GY-12), (884, GY+12), (MX+MW-6, MY+MH+14), (MX+6, MY+MH+14), a=.13*sang)
        d.shape('ffedbd', (884, GY-12), (884, GY+12), (MX+MW-6, MY+MH+14), (MX+190, MY+MH+14), a=.10*sang)
        d.oval('fff3cf', 886, GY, 60, 60, a=.75*sang, k=3)


def anh_sang(p, canh, lech=0.):
    """0..1: phần chùm sáng còn lọt qua cánh ở pha p. canh: 0 không có, 1 một cánh, 2 cánh kép."""
    if not canh:
        return 1.
    f = (p+lech) % 1
    a = 1-(1-E(abs(f-.5), .137, .163))
    if canh > 1:
        g = min(f, 1-f)
        a = min(a, mix(1., E(g, .112, .138), canh-1))
    return a


def canh_chan(d, p, canh, lech=0., a=1.):
    with phang(d, ZX, ZY, 0, 1, CX, CY):
        ang = GOC_TIA-tau*(p+lech-.5)
        d.oval('7ea6b6', 0, 0, CR+3, a=.18*a)
        d.shape('d7eef6', *ring(0, 0, CR, CR+4), a=.55*a)
        for i, (hw, k) in enumerate(((.150, 1.), (.125, min(1., max(0., canh-1))))):
            if k <= 0:
                continue
            c = ang+i*pi
            q = arc(0, 0, CR, c-hw*tau, c+hw*tau, 20)+arc(0, 0, 26, c+hw*tau*.7, c-hw*tau*.7, 6)
            with d.group(5, 5):
                d.shape('03070a', *q, a=.45*a*k)
            d.shape('3c4f5a/18262e/070d11', *q, a=a*k)
            d.line('c9e2ec', 3.4, *arc(0, 0, CR-1, c-hw*tau, c+hw*tau, 20), a=.9*a*k)
        d.oval(BRASS2, 0, 0, 25, a=a)
        d.oval('1b2a33', 0, 0, 10, a=a)


def day_dai(d, a=1.):
    dx, dy = CX-KX, CY-KY
    L = hypot(dx, dy)
    nx, ny = -dy/L*27, dx/L*27
    for s in (-1, 1):
        d.line('0b0a0a', 11, (KX+s*nx, KY+s*ny), (CX+s*nx, CY+s*ny), a=.8*a)
        d.line('8c5a3a', 6, (KX+s*nx, KY+s*ny), (CX+s*nx, CY+s*ny), a=a)


def tam_nen(d):
    q = rrect(56, 1040, 968, 800, 46)
    with d.group(8, 16):
        d.shape('020509', *q, a=.6)
    d.shape('35596a/1d3a48/0d1e27', *q)
    d.shape('6f9bad', *(rrect(56, 1040, 968, 800, 46)+[(56+968-46, 1040)]+list(reversed(rrect(60, 1044, 960, 792, 43)))[:]), a=.0)
    d.line('8fbccd', 3, (100, 1042), (980, 1042), a=.55)
    for x in (92, 988):
        for y in (1078, 1802):
            d.oval('0a171e', x+2, y+3, 15)
            d.oval(BRASS2, x, y, 13)
            d.line('5d3913', 3, (x-8, y+5), (x+8, y-5))


def may(d, p, off=None, canh=0, lech=0., co=1., rang=1., canh_a=1., sang=1., tia_a=None, zoom=1., tam=(540, 1400), keo=None, guong=0.):
    """off=None thì phim đi theo bánh. zoom giữ máy trong nửa dưới."""
    w = banh(p)
    off = w if off is None else off
    guong = float(guong)
    L = anh_sang(p, canh, lech)*sang if tia_a is None else tia_a
    with hop(d, 0, 1010, 1080, 910), d.group(*tam, s=zoom, anchor=tam):
        stamp(d, tam_nen, 0, 0)
        if canh and canh_a > 0:
            day_dai(d, canh_a*co)
        den(d, sang)
        if guong > 0:
            d.line('59290b', 16, (292, 1672), (430, 1700, 560, 1760, GX-60, 1850), a=guong)
            d.line('c67a24', 4, (292, 1668), (430, 1696, 560, 1756, GX-60, 1846), a=guong)
            cuon(d, 285, 1480, 192, -off*.42, .85)
        if rang > 0:
            truc_rang(d, w, rang)
        phim_may(d, off)
        with mat_phim(d):
            stamp(d, _tam_cua, 0, 0)
            d.rect('fff0c0', -IW/2, -IH/2, IW, IH, a=.13*sang)
        kinh(d)
        if co > 0:
            co_cau(d, p, AX, AY, KC, HU, co, 0., co)
        tia_l = L
        if canh and canh_a > 0:
            canh_chan(d, p, canh, lech, canh_a)
        d.oval('fff3cf', 886, GY, 46, 46, a=.8*tia_l, k=3)
        if keo is not None:
            d.oval('0c0f12', GX+122, GY-24+keo, 30, 46, a=.6)
            d.shape(BRASS, *rrect(GX+90, GY-70+keo, 50, 90, 16), k=1)
    tia(d, L)


def ban_tay(d, x, y, s=1., r=0., a=1.):
    """Bàn tay che đèn, vào từ mép phải."""
    with d.group(x, y, r=r, s=s):
        for dx, c, g in ((5, '05080c', 5), (0, '7c4630', 3), (0, 'f0b48f', 0)):
            for (px, py), (qx, qy), w in (((0, -46), (-128, -58), 34), ((0, -14), (-146, -18), 36),
                                          ((0, 18), (-136, 20), 35), ((0, 48), (-108, 54), 31), ((30, -62), (-28, -122), 36)):
                w += 2*g
                d.line(c, w, (px+dx, py+dx), (qx+dx, qy+dx), a=a)
                d.oval(c, qx+dx, qy+dx, w/2, a=a)
            d.shape(c, *rrect(-22-g+dx, -72-g+dx, 116+2*g, 146+2*g, 44), a=a)
            d.shape(c, (60, -52-g), (420, -64-g), (420, 70+g), (60, 58+g), a=a)
        d.shape('24405a/3a6a8f/1a3046', (170, -78), (440, -90), (440, 92), (170, 82), a=a)
        for y0 in (-32, 2, 34):
            d.line('b87a5a', 3, (-14, y0), (-100, y0-2), a=.55*a)


def moc(u, *keys):
    """Nội suy đơn điệu có đạo hàm liên tục qua các mốc (giây, giá trị)."""
    t = [k[0] for k in keys]
    v = [k[1] for k in keys]
    if u <= t[0]:
        return v[0]
    if u >= t[-1]:
        return v[-1]
    n = len(t)
    h = [t[i+1]-t[i] for i in range(n-1)]
    s = [(v[i+1]-v[i])/h[i] for i in range(n-1)]
    m = [s[0]]+[0 if s[i-1]*s[i] <= 0 else 2*s[i-1]*s[i]/(s[i-1]+s[i]) for i in range(1, n-1)]+[s[-1]]
    i = next(j for j in range(n-1) if u < t[j+1])
    q = (u-t[i])/h[i]
    return ((1+2*q)*(1-q)**2*v[i]+q*(1-q)**2*h[i]*m[i]+q*q*(3-2*q)*v[i+1]-q*q*(1-q)*h[i]*m[i+1])


# ── Các khung ────────────────────────────────────────────────────────────────
def shot1(img, u, D):
    k = 1
    t2, t3 = T(k, 'Sang ô thứ hai'), T(k, 'Cứ thế')
    tl, tk = T(k, 'chiếu đèn'), T(k, 'kéo thật nhanh')
    th = T(k, 'Bạn nhìn thấy')
    zoom = E(u, t2-.5, t2+.9)
    ra = E(u, tl-1.3, tl)
    with vector_layer(img) as d:
        phong(d, .3)
        if ra < 1:
            # Bàn vẽ: ô phim lớn, bút kéo nét đỏ rồi chấm trắng.
            s = mix(3.3, 1.72, zoom)
            off0 = 3
            cu = 3+(moc(u, (t2-.4, 0), (t2+1., .5), (t3+.1, .75), (t3+2.6, 7.), (tl-1.2, 7.4)))
            with hop(d, 0, 487, 1080, 1433), d.group(540, mix(1010, 1130, zoom)+ra*900, s=s, r=-.03*(1-zoom)):
                with d.group(9, 14):
                    d.rect('010308', -FW/2, -P*4, FW, P*8, a=.5)

                def hien(i):
                    if i <= off0:
                        return float(i == off0)
                    if i == off0+1:
                        return E(u, t2+.7, t2+1.5)
                    return E(u, t3+.1+.3*(i-off0-2), t3+.45+.3*(i-off0-2))
                n0, n1 = 3-P*0, 0
                phim(d, cu, -P*4.2, P*4.2, lambda i: 0. if i == off0 and u < 2.6 else hien(i))
                if u < 2.6:
                    # vẽ quả bóng ở ô đầu
                    y = 27-92*cao(3)
                    q = E(u, .05, 1.15)
                    d.rect('b98a58/8a5d38', -IW/2, 52, IW, IH/2-52)
                    d.rect('6d4428', -IW/2, 51, IW, 2.4)
                    if q > 0:
                        d.line('c3261f', 4, *arc(0, y, 23, -pi/2, -pi/2+tau*max(.02, q), 40))
                    f = E(u, .9, 1.7)
                    if f > 0:
                        with cat(d, (-30, y+26-56*f), (30, y+26-56*f), (30, y+30), (-30, y+30)):
                            qua_bong(d, 0, y, 1., 0, 0)
                    tc = T(k, 'chấm lên')
                    c = E(u, tc+.45, tc+.75)
                    if c > 0:
                        d.oval('ffffff', 9, y-5, 6.4*c)
                    if u < tc:
                        a = -pi/2+tau*q
                        bx, by = 23*cos(a), y+23*sin(a)
                    else:
                        z = E(u, tc, tc+.45)
                        bx, by = mix(0, 9, z), mix(y-23, y-5, z)
                    lui = E(u, tc+.85, tc+1.3)
                    with d.group(bx+90*lui, by-80*lui, r=.62):
                        d.shape('2a1a10', (0, 0), (-4, -13), (4, -13))
                        d.shape('ffd9a0/c08a4e/7b4f28', (-4, -13), (-6, -24), (6, -24), (4, -13), k=1)
                        d.shape('9ad3e6/3f86a5/1c4c63', (-6, -24), (-6, -110), (6, -110), (6, -24), k=1)
        if ra > 0:
            v = 0 if u < tk else (u-tk)
            off = 3+1.2*E(v, 0, .5)*v+4.2*max(0, v-.35)**1.35 if v else 3.
            tb = E(u, tk+.1, tk+.9)
            sang = E(u, tl-.1, tl+.35)
            n = 18
            ds = [(off-.95*tb*(1-j/(n-1)), sang) for j in range(n)] if tb > 0 else [(off, sang)]
            with d.group(0, (1-ra)*1000):
                may(d, .1, off, co=0, rang=0, sang=sang, keo=36*sin(off*9) if v else 0., guong=1.)
            if ra > .5:
                a = E(ra, .5, 1)
                if sang > 0:
                    man(d, ds, 1-sang)
                else:
                    man(d, [], 1-a)
            if u > th:
                a = E(u, th+.1, th+.6)
                # khoanh vệt sáng dọc của chấm trắng
                x = MX+MW/2+9*MW/IW
                d.line('ffe27a', 5, *arc(x, MY+MH/2, 62, 0, tau, 48, ry=205), a=a*.95)


def buoc(u, t0, nhip, n):
    """Kéo tay: đi 45% nhịp rồi dừng."""
    q = 0.
    for i in range(n):
        q += E(u, t0+i*nhip, t0+(i+.45)*nhip)
    return q


def shot2(img, u, D):
    k = 2
    td, t1, tr = T(k, 'Mình dừng tay'), T(k, 'Thử kéo đúng'), T(k, 'kéo tiếp')
    tb, tm = T(k, 'Quả bóng bắt đầu'), T(k, 'Muốn cho')
    t24, tt = T(k, 'hai mươi bốn'), T(k, 'Tay mình')
    v = max(0, td+.25-u)
    off = 20-3.0*v-.0*v
    if u > t1:
        off = 20+E(u, t1+.15, t1+1.)+E(u, tr+.05, tr+.75)+buoc(u, tb, .62, 5)
    if u > tm:
        x = u-tm
        r = 1.2+4.*E(u, tm, t24)
        q = 1.25*x+3.6*max(0, x-1.6)**1.25
        n = floor(q)
        off = 27+n+E(q-n, 0, .6)+(.13*sin(5.1*n)+.09*sin(u*21))*E(u, tm+1, t24)*(1-E(u, tt+.3, tt+.7))
        if u > tt+.35:
            q0 = 1.25*(tt+.35-tm)+3.6*max(0, tt+.35-tm-1.6)**1.25
            off = min(off, 27+floor(q0)+.62)
    wob = E(u, td-.1, td+.3)
    dv = 1e-3
    speed = 0
    cua = .9*(1-wob) if u < td+.3 else 0.
    with vector_layer(img) as d:
        phong(d, .6)
        kx = 0.
        may(d, .1, off, co=0, rang=0, keo=26*sin(off*tau), guong=1.)
        n = 14
        if cua:
            ds = [(off-cua*(1-j/(n-1)), 1) for j in range(n)]
        else:
            # Vệt khi đang kéo tay: cộng ánh sáng 1/12 s vừa qua.
            ds = [(off, 1)]
            if u > t1:
                tr_ = _toc_do2(u, t1, tr, tb, tm, t24, tt)
                if tr_ > .02:
                    m = 9
                    ds = [(off-tr_*(1-j/(m-1)), 1) for j in range(m)]
        man(d, ds)
        if u > td+.3 and u < t1:
            a = fade(u, td+.35, t1+.1, .3)
            x, y = MX+MW/2+9*MW/IW, MY+MH/2+(27-92*cao(20)-5)*MW/IW
            d.line('ffe27a', 5, *arc(x, y, 46, 0, tau, 40), a=a)
        if u > tm:
            a = E(u, tm+.4, tm+.8)
            q = E(u, tm+.6, t24+.5)
            # một giây chia 24 vạch
            for i in range(24):
                an = -pi/2+tau*i/24
                on = i < 24*q
                with d.group(905, 1590, r=an+pi/2, s=.95):
                    d.rect('ffd477' if on else '4b6a78', -5, -124, 10, 34, a=a)
            d.oval('0b1a22', 905, 1590, 78, a=.85*a)
    if u > t24:
        nhan(img, '24', 905, 1580, 80, (255, 226, 150), E(u, t24, t24+.2))
        nhan(img, 'ô mỗi giây', 905, 1634, 26, (214, 232, 240), E(u, t24, t24+.2))


def _toc_do2(u, t1, tr, tb, tm, t24, tt):
    def f(x):
        if x > tm:
            y = x-tm
            q = 1.25*y+3.6*max(0, y-1.6)**1.25
            return 27+floor(q)+E(q-floor(q), 0, .6)
        return 20+E(x, t1+.15, t1+1.)+E(x, tr+.05, tr+.75)+buoc(x, tb, .62, 5)
    if u > tt+.35:
        return 0.
    return min(.9, max(0., f(u)-f(u-.1)))


def dong_co(d, a=1.):
    d.shape('020509', *rrect(-250, -235, 500, 500, 90), a=.5*a)
    d.shape('4c7486/284957/122832', *rrect(-240, -240, 480, 480, 84), a=a)
    for i in range(9):
        d.rect('0c1c24', -200+i*46, -250, 16, 30, a=.9*a)
        d.rect('0c1c24', -200+i*46, 222, 16, 30, a=.9*a)
    d.oval('0d1f28', 0, 0, 204, a=a)
    d.oval('6c98aa/2f5363/173340', 0, 0, 196, a=a)
    for i in range(4):
        with d.group(r=pi/4+i*pi/2):
            d.oval(BRASS2, 0, -168, 15, a=a)


LX, LY, LK = 742, 1090, 420       # góc nhìn cận: tâm bánh, khoảng cách trục


def shot3(img, u, D):
    k = 3
    tq, tc = T(k, 'cứ quay đều'), T(k, 'một cái chốt')
    tb, tn = T(k, 'một bánh xe'), T(k, 'Chốt vừa')
    r = .22
    p = 1.383+r*(u-tn-.55)
    p = p if u < tn+.55 else 1.383+.035*(u-tn-.55)
    with vector_layer(img) as d:
        phong3(d)
        x0, y0 = LX-LK, LY
        lui = E(u, tb-1.3, tb-.1)
        ox = (540-x0)*(1-lui)
        with d.group(ox, 0):
            with d.group(x0, y0, s=1.):
                stamp(d, dong_co, 0, 0, 1.24)
            dia = E(u, tc-2.2, tc-1.5)
            # trục trần quay đều
            with d.group(x0, y0, r=-(p-.5)*tau, s=1.25):
                d.oval('0b171d', 0, 0, 74, a=1-dia)
                d.oval(STEEL, 0, 0, 66, a=1-dia)
                d.rect('0f2530', -9, -66, 18, 44, a=1-dia)
                for i in range(6):
                    with d.group(r=i*pi/3):
                        d.line('0f2530', 4, (24, 0), (58, 0), a=.5*(1-dia))
            if dia > 0:
                with d.group(LX, LY, r=pi, s=LK):
                    f = -(p-.5)*tau
                    sc = mix(1.5, 1, dia)
                    stamp(d, _ve_dia, 1, 0, s=sc, r=pi+f, a=dia)
                    kh = E(u, tb+.2, tb+1.)
                    stamp(d, _ve_khoa, 1, 0, r=pi+f, a=kh)
                    if kh < 1:
                        d.oval(BRASS2, 1, 0, .15, a=dia*(1-kh))
                    w = E(u, tb-.4, tb+.6)
                    if w > 0:
                        stamp(d, _ve_banh, -1.1*(1-w), 0, r=(banh(p)-.5)*pi/2, a=w)
                    c = E(u, tc, tc+.35)
                    with d.group(1, 0, r=pi+f):
                        stamp(d, _ve_chot, B, 0, s=mix(3, 1, c), a=c)
                        if c > 0:
                            d.line('ffd9b0', .006, *arc(0, 0, B, 0, .9, 20), a=.5*c)
            if u < tc:
                # mũi vòng chỉ chiều quay đều
                a = fade(u, .3, tc, .5)
                q = arc(x0, y0, 300, -.35, -2.2, 30)
                d.line('ffd477', 9, *q, a=a)
                e = q[-1]
                with d.group(e[0], e[1], r=-2.2):
                    d.shape('ffd477', (-24, 2), (24, 2), (0, -40), a=a)
        if u > tn:
            a = E(u, tn+.2, tn+.7)
            px, py = LX-LK+LK*B*cos(-(p-.5)*tau), LY+LK*B*sin(-(p-.5)*tau)
            d.oval('ffb25a', px, py, 130, 130, a=.55*a, k=3)


def phong3(d):
    d.rect('0a0f18/182635/0a0d14', 0, 0, 1080, 1920)
    d.oval('4d7488', 540, 1080, 820, 760, a=.42, k=3)
    d.rect('241810/3a2618/120b07', 0, 1560, 1080, 360)
    d.rect('d29a55', 0, 1558, 1080, 4, a=.6)
    for i in range(7):
        d.line('120a06', 3, (0, 1610+i*48), (1080, 1604+i*50), a=.4)
    d.oval('000000', 540, 1590, 560, 60, a=.55, k=3)


def shot4(img, u, D):
    k = 4
    tk, tr, tv = T(k, 'kéo bánh'), T(k, 'tự trượt'), T(k, 'Trong lúc')
    tg, tn, tch = T(k, 'giữ nó'), T(k, 'Mình nối'), T(k, 'Chỉnh sao')
    t1 = T(k, 'một bước')
    p = moc(u, (0, 1.392), (tk, 1.42), (tr+.25, 1.627), (tv+.2, 1.68), (tg+.9, 2.13), (tn+.9, 2.2), (tch, 2.30),
            (t1, 2.373), (D-.7, 2.632), (D, 2.66))
    m = E(u, tn+.1, tn+1.6)
    with vector_layer(img) as d:
        if m > 0:
            with d.group(0, 0):
                phong(d, .4)
                rg = E(u, tn+1.3, tn+2.2)
                hf = E(u, tn+2., tn+3.)
                with d.group(0, 0):
                    with hop(d, 0, 1010, 1080, 910):
                        stamp(d, tam_nen, 0, 0)
                        if rg:
                            truc_rang(d, banh(p), rg)
                        if hf:
                            with d.group(0, -900*(1-hf)):
                                phim_may(d, banh(p)+3)
                            with mat_phim(d):
                                stamp(d, _tam_cua, 0, 0, a=hf)
                man(d, [(banh(p)+3, 1)], 1-.92*hf)
        if m < 1:
            stamp(d, phong3, 0, 0, a=1-m)
        x, y = mix(LX, AX, m), mix(LY, AY, m)
        s = mix(LK, KC, m)
        h = mix(pi, HU, m)
        co_cau(d, p, x, y, s, h)
        f = -(p-.5)*tau
        if m < 1:
            # Vệt một phần tư vòng và mặt khóa sáng lên trong pha nghỉ.
            a = fade(u, tk+.2, tn, .4)
            w = banh(p)
            q0 = -pi/4-pi/2
            lam = min(1., max(0., w-1))
            q = arc(x, y, s*.80, -pi/4, -pi/4+max(.02, lam)*pi/2, 24)
            d.line('8df0ff', 9, *q, a=a)
            kh = fade(u, tv+.9, tn, .5)
            if kh > 0:
                c = arc(x-s, y, s*.558, -.50, .50, 24)
                d.line('fff3b8', 13, *c, a=kh)
                d.line('ff9d3c', 30, *c, a=.28*kh)
        if u > tch:
            # Một ô: ngoặc chiều cao trên phim.
            a = E(u, tch+.2, tch+.7)
            bx = GX+140
            for yy in (GY-75, GY+75):
                d.line('ffe27a', 5, (bx-14, yy), (bx+18, yy), a=a)
            d.line('ffe27a', 5, (bx+2, GY-75), (bx+2, GY+75), a=a)
            w = banh(p)-2
            d.line('8df0ff', 9, *arc(AX, AY, KC*.84, HU-pi/4+pi, HU-pi/4+pi+max(.02, w)*pi/2, 20), a=a)


def shot5(img, u, D):
    k = 5
    tn, tm = T(k, 'Nhưng nhìn kỹ'), T(k, 'Mình quay chậm')
    to, ts = T(k, 'Ô trên'), T(k, 'Và suốt')
    r = 9.
    pe = floor(r*tm)+1.
    if u < tm:
        p = r*u
    else:
        p = moc(u, (tm, r*tm), (tm+.5, pe+1.2), (tm+1.6, pe+1.36), (to+.2, pe+1.43), (to+1.6, pe+1.497), (D, pe+1.505))
    cua = 1-E(u, tm, tm+.7)
    n = 64
    if cua > 0:
        ds = [(banh(p-cua*(1-(j+1)/n))+3, 1) for j in range(n)]
        ds = [(o, 1 if abs(o-round(o)) < 1e-6 else 2.4) for o, _ in ds]
    else:
        ds = [(banh(p)+3, 1)]
    # Kéo nét đuôi: pha đứng yên góp sáng nhiều hơn quãng trượt.
    with vector_layer(img) as d:
        phong(d, .7)
        z = E(u, tm+.3, tm+1.6)-E(u, ts-.2, ts+.8)
        may(d, p, banh(p)+3, zoom=1+.22*z, tam=(300, 1500))
        man(d, ds)
        a = fade(u, tn+.4, tm, .4)
        if a > 0:
            i = floor(banh(p)+3)
            x, y = MX+MW/2+9*MW/IW, MY+MH/2+(27-92*cao(i)-5)*MW/IW
            d.line('ffe27a', 5, *arc(x, y+95, 44, 0, tau, 40, ry=120), a=a)
        if u > ts:
            a = E(u, ts, ts+.5)
            for q in range(3):
                f = ((u-ts)*.8+q/3) % 1
                x = mix(250, GX-80, f)
                d.oval('fff3c4', x, GY, 26, 26, a=.8*a*sin(pi*f), k=3)


def shot6(img, u, D):
    k = 6
    tt, tm = T(k, 'lấy tay'), T(k, 'Bức tường')
    tc, tl = T(k, 'Mình thay'), T(k, 'Khoan')
    tn, tx = T(k, 'còn lúc'), T(k, 'Xoay cánh')
    # Tay che rơi đúng quãng chốt kéo phim.
    a0 = T(k, 'tối sầm')+.45
    p = moc(u, (0, 0.), (.9, .52), (tt+.2, 1.05), (a0-.75, 1.30), (a0, 1.5), (a0+.7, 1.70), (a0+1.9, 2.5), (tc, 3.05),
            (tc+1.6, 3.2), (tl, 3.3), (T(k, 'Nó che'), 3.86), (T(k, 'đang đẹp nhất')+.7, 4.11), (tn, 4.33), (tn+.9, 4.5), (tn+1.8, 4.68), (tx, 5.0), (tx+.9, 5.18), (D, 5.62))
    canh_a = E(u, tc+.3, tc+1.)
    lech = .5*(1-E(u, tx+.1, tx+.95))
    f = p % 1
    tay = E(f, .24, .35)*(1-E(f, .66, .77))*E(u, tt-.2, tt+.1)*(1-E(u, tc-.1, tc+.3))
    if canh_a > .5:
        L = anh_sang(p, 1, lech)
    else:
        L = 1-E(tay, .6, .95)
    n = 7
    with vector_layer(img) as d:
        phong(d, .7*L)
        w = banh(p)+9
        cu = .10 if u < tc else .05
        may(d, p, w, canh=1 if canh_a else 0, lech=lech, canh_a=canh_a, tia_a=L,
            zoom=1+.18*E(u, tl, tl+.8), tam=(940, 1230))
        ds = [(banh(p-cu*(1-j/(n-1)))+9, 1) for j in range(n)]
        man(d, ds, .96*(1-L))
        if tay > 0 or (tt-.3 < u < tc+.3):
            ban_tay(d, 1010+330*(1-tay), GY+10, 1.02, 0.)


def shot7(img, u, D):
    k = 7
    tp, tc = T(k, 'Phim nằm yên'), T(k, 'Còn một')
    tt, t2 = T(k, 'Có loại máy'), T(k, 'ngắt sáng')
    tv, th = T(k, 'Vậy là'), T(k, 'hai lần')
    p = moc(u, (0, .30), (T(k, 'chốt vào'), .385), (T(k, 'che kín'), .5), (tp, .70), (tc, 1.02), (tc+1.2, 1.5), (tt, 2.2),
            (t2, 2.72), (T(k, 'ngay khi'), 2.84), (T(k, 'đang đứng'), 2.98), (tv-.4, 3.3), (tv+.35, 3.5), (tv+.95, 3.70),
            (tv+1.5, 3.82), (th-.3, 4.0), (th+.25, 4.18), (D, 4.30))
    canh = 1+E(u, tt+.9, tt+1.9)
    L = anh_sang(p, canh)
    w = banh(p)+5
    with vector_layer(img) as d:
        phong(d, .7*L)
        may(d, p, w, canh=canh, zoom=1.12, tam=(700, 1320))
        man(d, [(w, 1)], .97*(1-L))
        if u > tv:
            # Hai lần sáng của cùng một ô.
            for i, tb in enumerate((3.64, 4.12)):
                a = E(p, tb, tb+.03)
                x = 862+100*i
                d.oval('0a1218', x, 1580, 44, a=.9*E(u, tv, tv+.3))
                d.oval('3b4a54', x, 1580, 36, a=E(u, tv, tv+.3))
                d.oval('ffd477', x, 1580, 90, a=.55*a, k=3)
                d.oval('fffbe2/ffd46a/f0a034', x, 1580, 34, a=a, k=2)


def cuon(d, x, y, r, w, day=1.):
    d.oval('03070a', x+6, y+12, r+8, a=.5, k=3)
    d.oval('3a1a07', x, y, r*(.45+.5*day))
    for i in range(5):
        d.shape('c67a24', *ring(x, y, r*(.45+.1*i*day), r*(.46+.1*i*day)), a=.6)
    with d.group(x, y, r=w):
        d.shape('dff2fb/5e8fa8/1f4358', *ring(0, 0, r-9, r))
        for i in range(5):
            with d.group(r=i*tau/5):
                d.line('9cc7d8', 12, (0, 0), (0, -r+5))
        d.oval(BRASS2, 0, 0, 26)
        d.oval(DARK, 0, 0, 10)


def shot8(img, u, D):
    k = 8
    t48, tg = T(k, 'bốn mươi tám'), T(k, 'Giờ bạn')
    tx, to, td = T(k, 'Nó đi xuống'), T(k, 'Ở trong máy'), T(k, 'Còn ở')
    te = T(k, 'tấm phim')
    r = 24.
    u = round(u*60)/60           # mỗi hình chỉ thuộc một ô phim, không trộn hai tư thế
    if u < td:
        p = r*u
    else:
        p0 = r*td
        pe = floor(p0)+26
        pe += (12-(pe+8)) % N          # ô chốt có bóng đang bật lên
        p = moc(u, (td, p0), (td+.6, p0+13), (td+2., pe-1.6), (te-.35, pe+.02), (te+.3, pe+.17), (D, pe+.33))
    i = floor(banh(p))+8
    cham = u > td+.7
    z = E(u, tg-.2, tg+.7)-E(u, to-.2, to+.8)
    may_a = E(u, to-.4, to+.5)
    with vector_layer(img) as d:
        phong(d, .8)
        pa = (1-may_a)*(1-z)
        if pa > 0:
            d.shape('1c3542/0f222c', *rrect(110, 1090, 860, 500, 40), a=.92*pa)
            for j in range(24):
                q = .25+(t48-.6)*j/24
                on = E(u, q, q+.12)*pa
                x = 158+j*33.2
                d.rect('6a4320', x-13, 1200, 26, 76, a=pa)
                d.rect('fff0cd/e6c78f', x-10, 1218, 20, 40, a=on)
                d.oval(RED, x, 1248-18*cao(j), 6, a=on)
                for m in (0, 1):
                    q2 = t48-.1+1.9*(2*j+m)/48
                    o2 = E(u, q2, q2+.08)*pa
                    d.oval('38505c', x-8+16*m, 1430, 6, a=pa)
                    d.oval('ffcf62', x-8+16*m, 1430, 18, a=.6*o2, k=3)
                    d.oval('fff1b8', x-8+16*m, 1430, 6.5, a=o2)
        if may_a > 0:
            with d.group(0, 900*(1-may_a)):
                quay = p if cham else u*3.1
                may(d, quay, banh(p)+8 if cham else p+8, canh=2, tia_a=anh_sang(p, 2) if cham else 1.,
                    zoom=1+.55*E(u, te-1.6, te-.2), tam=(GX, GY+30))
                a = 1-E(u, td-.2, td+.6)
                if a > 0:
                    with d.group(0, 0):
                        cuon(d, 905, 1640, 150, u*2.2, .8)
        if z > 0:
            # Năm tư thế quanh ô đang chiếu.
            for j in range(-2, 3):
                x, y = 540+j*222, 1450+420*(1-z)
                d.shape('0a1218', *rrect(x-104, y-92, 208, 184, 16), a=.8)
                d.shape('ffd166' if j == 0 else '8a5a24', *rrect(x-100, y-88, 200, 176, 14))
                with d.group(x, y, s=.9):
                    o_hinh(d, i+j, 0, 0)
        with d.group(540, 504, s=1+.42*z, anchor=(540, 504)):
            L = anh_sang(p, 2) if u > td+1.6 else 1.
            man(d, [(i if not cham else banh(p)+8, 1)], .95*(1-L))
            if tx-.2 < u < td:
                a = fade(u, tx-.1, td, .5)
                kk = MW/IW
                for j in range(N//2+1):
                    d.oval('a8323a', 540+9*kk, MY+MH/2+(22-92*cao(j))*kk, 5, a=.75*a)
    if pa > 0:
        a = pa
        nhan(img, '24 hình', 540, 1150, 46, (255, 236, 200), a*E(u, .5, .9))
        nhan(img, '48 lần sáng', 540, 1372, 46, (255, 214, 120), a*E(u, t48, t48+.3))
