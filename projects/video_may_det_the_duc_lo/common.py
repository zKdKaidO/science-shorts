"""Khung dệt nhỏ chín sợi đỏ. Một cột trên giấy, trên thẻ, ở móc và trên vải luôn cùng hoành độ."""
from .ve import *
from math import floor

GO = 'a0683f/6b4026/3c2214'
GO2 = 'c48a5a/8a5533/4f2d1a'
DONG = 'ffe6a6/d59b3c/7d4f16'
THEP = 'eef5f9/9db0bd/475763'
DO = 'ff7a68/dc2f35/8d1420'
NGA = 'fffaf0/f1e5cb/cdb890'
BIA = 'ffe9a3/f3c95a/c8922a'
XANH = '7ff0c0/1fae78/0b6244'
SANG = 'ffe08a'

TIM = ('.XX...XX.', 'XXXX.XXXX', 'XXXXXXXXX', 'XXXXXXXXX', '.XXXXXXX.', '..XXXXX..', '...XXX...', '....X....')
HOM = TIM[1]                       # hàng có cái hõm
HOM2 = 'XXXXXXXXX'                 # cùng hàng sau khi đục thêm lỗ giữa
TRON = '.'*9
VONG = TIM[::-1]+(TRON, TRON)      # thứ tự dệt: từ mũi tim lên, rồi hai hàng trơn
VONG2 = tuple(HOM2 if i == 6 else r for i, r in enumerate(VONG))

CW, CH = 64, 40
X0 = 540-4*CW                      # sợi đỏ đầu tiên
THANH, TRAM, MAT, HEP = 640, 772, 880, 1046    # thanh nâng, trạm thẻ, đáy móc, mắt dây
FELL = 1230                        # mép vải
KHE = 1150                         # đường con thoi


def cot(i):
    return X0+CW*i


def moc(u, *keys):
    """Nội suy đơn điệu qua các mốc (giây, giá trị)."""
    t = [k[0] for k in keys]
    v = [k[1] for k in keys]
    if u <= t[0]:
        return v[0]
    if u >= t[-1]:
        return v[-1]
    n = len(t)
    h = [t[i+1]-t[i] for i in range(n-1)]
    s = [(v[i+1]-v[i])/h[i] for i in range(n-1)]
    m = [0.]+[0 if s[i-1]*s[i] <= 0 else 2*s[i-1]*s[i]/(s[i-1]+s[i]) for i in range(1, n-1)]+[0.]
    i = next(j for j in range(n-1) if u < t[j+1])
    q = (u-t[i])/h[i]
    return ((1+2*q)*(1-q)**2*v[i]+q*(1-q)**2*h[i]*m[i]+q*q*(3-2*q)*v[i+1]-q*q*(1-q)*h[i]*m[i+1])


# ── Nền xưởng ────────────────────────────────────────────────────────────────
def _nen(d):
    d.rect('18212d/2c3e52/3d5468', 0, 0, 1080, 1920)
    for i in range(8):
        d.rect('0d141d', 135*i-2, 0, 4, 1920, a=.28)
        d.rect('8fb0c8', 135*i+2, 0, 2, 1920, a=.08)
    d.oval('a9cbe0', 540, 960, 660, 620, a=.17, k=3)


def nen(d):
    stamp(d, _nen, 0, 0)


def che_tren(d, m=.9):
    c = '18212d'
    d.rect(c, 0, 0, 1080, 430, a=m)
    for i in range(12):
        d.rect(c, 0, 430+i*7, 1080, 7, a=m*(1-(i+.5)/12))


# ── Vải ──────────────────────────────────────────────────────────────────────
def _hang(d, r, cw, ch, le):
    """Một hàng sợi ngang và chín điểm giao, gốc ở tâm cột đầu, mép trên của hàng."""
    n = len(r)
    x0, x1 = -cw/2-le, (n-.5)*cw+le
    d.rect('4a2a26', x0, 0, x1-x0, ch)
    d.shape(NGA, *rrect(x0, ch*.06, x1-x0, ch*.88, ch*.3))
    d.rect('ffffff', x0+4, ch*.18, x1-x0-8, ch*.09, a=.7)
    for i in range(int((x1-x0)/14)):
        d.line('b9a37a', 1.6, (x0+i*14+3, ch*.84), (x0+i*14+10, ch*.18), a=.32)
    for i, c in enumerate(r):
        x = i*cw
        if c == 'X':
            w = cw*.76
            d.rect('4a0a12', x-w/2-2, -1, w+4, ch+2, a=.55)
            d.rect('8d1420', x-w/2, -1, w, ch+2)
            d.rect('dc2f35', x-w*.40, -1, w*.80, ch+2)
            d.rect('ff7a68', x-w*.24, -1, w*.24, ch+2, a=.75)
            for j in (0, 1):
                d.line('7c1020', 2, (x-w*.42, ch*(.42+.5*j)), (x+w*.42, ch*(.12+.5*j)), a=.45)
        else:
            w = cw*.30
            d.rect('a01c28', x-w/2, -ch*.05, w, ch*.11)
            d.rect('a01c28', x-w/2, ch*.94, w, ch*.11)


def vai(d, x, y, rows, cw=CW, ch=CH, le=34, a=1.):
    """rows từ trên xuống, (x, y) là tâm cột đầu ở mép trên."""
    for j, r in enumerate(rows):
        stamp(d, _hang, x, y+j*ch, a=a, args=(r, cw, ch, le))


# ── Thẻ bìa ──────────────────────────────────────────────────────────────────
def _the(d, r, w, h):
    n = len(r)
    d.shape('0b1018', *rrect(-w/2+5, -h/2+8, w, h, 10), a=.45)
    d.shape('8a5f16', *rrect(-w/2-2, -h/2-2, w+4, h+4, 11))
    d.shape(BIA, *rrect(-w/2, -h/2, w, h, 10))
    d.line('fff6cf', 2.5, (-w/2+12, -h/2+4), (w/2-12, -h/2+4), a=.9)
    for s in (-1, 1):
        for t in (-1, 1):
            d.oval('6b4a14', s*(w/2-20), t*(h/2-14), 5.5)


def the(d, r, x, y, w=650, h=96, a=1., k=1., lo=None, cw=None, R=None, nen_='141b26'):
    """k: độ dẹt khi mặt thẻ xoay. lo: độ mở của từng lỗ (mặc định theo r)."""
    if a <= 0 or k <= .02:
        return
    stamp(d, _the, x, y, sy=k, s=1, a=a, args=(r, w, h))
    cw = CW if cw is None else cw
    R = min(h*.23, cw*.34) if R is None else R
    n = len(r)
    for i, c in enumerate(r):
        f = (1. if c == 'X' else 0.) if lo is None else lo[i]
        xx = x+(i-(n-1)/2)*cw
        if f > 0:
            d.oval('8a5f16', xx, y, R*f+3, (R*f+3)*k, a=a)
            d.oval(nen_, xx, y, R*f, R*f*k, a=a)
        elif lo is None or f == 0:
            d.oval('b07f22', xx, y, 3.5, 3.5*k, a=.55*a)


def no(d, x, y, s=1., a=1.):
    """Nơ xanh đánh dấu thẻ đầu."""
    if a <= 0 or s <= 0:
        return
    with d.group(x, y, s=s):
        for g, c in ((3, '06301f'), (0, XANH)):
            for t in (-1, 1):
                d.shape(c, *path([(0, 0), (t*(22+g), -30-g, t*(52+g), -26-g, t*(50+g), 0), (t*(52+g), 26+g, t*(22+g), 26+g, 0, 0)]), a=a)
                d.shape(c, (t*2, 0), (t*(30+g), 50+g), (t*(12-g), 54+g), (-t*(4+g), 6), a=a)
        d.oval('06301f', 0, 0, 14, a=a)
        d.oval(XANH, 0, 0, 11, a=a)


# ── Khung dệt nhìn thẳng ─────────────────────────────────────────────────────
def _than(d):
    for s in (-1, 1):
        with d.group(540, 0, s=s, sy=1):
            d.shape('0a0f16', *rrect(368, 520, 74, 1900, 10), a=.45)
            d.shape(GO, *rrect(362, 510, 70, 1900, 10), k=1)
            d.line('e0ac7a', 3, (370, 520), (370, 1920), a=.5)
            for i in range(12):
                d.line('341c10', 2, (384+(i % 3)*14, 560+i*110), (386+(i % 3)*14, 640+i*110), a=.5)
    d.shape('0a0f16', *rrect(108, 516, 864, 58, 10), a=.45)
    d.shape(GO2, *rrect(104, 506, 872, 56, 10))
    d.line('f0c496', 3, (116, 511), (964, 511), a=.7)
    d.shape(GO, *rrect(178, 958, 724, 44, 20))
    d.line('e7b683', 3, (196, 964), (884, 964), a=.6)


def _moc_dong(d):
    q = path([(0, MAT-THANH), (0, -34), (0, -58, -30, -58, -30, -30), (-30, -12)])
    d.line('2b1a08', 13, *q)
    d.line('d59b3c', 8, *q)
    d.line('ffe6a6', 2.6, *[(x-1.8, y) for x, y in q])
    d.oval('2b1a08', 0, MAT-THANH+9, 13)
    d.oval('d59b3c', 0, MAT-THANH+9, 9.5)
    d.oval('2c3e52', 0, MAT-THANH+9, 4.5)


def thanh(d, y, a=1.):
    d.shape('0a0f16', *rrect(196, y-6, 700, 30, 8), a=.5*a)
    d.shape(THEP, *rrect(190, y-14, 700, 28, 8), a=a)
    d.line('ffffff', 3, (202, y-9), (878, y-9), a=.8*a)


def thoi(d, x, y, a=1., s=1.):
    with d.group(x, y, s=s):
        for g, c in ((4, '1c0f08'), (0, GO2)):
            d.shape(c, *path([(-98-g, 0), (-60, -30-g, -30, -27-g, 0, -27-g), (30, -27-g, 60, -30-g, 98+g, 0), (60, 30+g, 30, 27+g, 0, 27+g), (-30, 27+g, -60, 30+g, -98-g, 0)]), a=a)
        d.shape('2a170c', *rrect(-46, -14, 92, 28, 13), a=a)
        d.shape(NGA, *rrect(-38, -10, 76, 20, 9), a=a)
        for i in range(7):
            d.line('b9a37a', 2, (-32+i*10, -9), (-28+i*10, 9), a=.6*a)


def bo_tram(d, bits, xoay=0., ap=1., ke=None, truoc=None, lo=None, danh=None):
    """Trụ vuông mang thẻ. xoay 0→1: thẻ trên xuống mặt trước. ap: đã ép vào đầu kim."""
    y = TRAM+30*(1-ap)
    k = 1.05-.05*ap
    d.shape('0a0f16', *rrect(200, y-52, 690, 124, 12), a=.35)
    for s in (-1, 1):
        d.shape(GO2, *rrect(540+s*344-16, y-40, 32, 80, 8))
    for j, r in ((2, truoc), (1, ke), (0, bits), (-1, truoc)):
        g = (j-xoay)*pi/2
        if r is None or abs(g) >= pi/2-.02:
            continue
        with d.group(540, y, s=k, sy=k, anchor=(540, y)):
            the(d, r, 540, y-sin(g)*48, k=cos(g), lo=lo if j == 0 else None)
            if danh == j:
                no(d, 540-306, y-sin(g)*48, .62)


def khung(d, u, rows, bits, ap=1., nang=0., tt=None, dap=0., cuon=0., xoay=0., ke=None, truoc=None, moi=None,
          moc_=1., tram=1., lo=None, danh=None, rl=1, sang=None, thoi_=1.):
    """Trạng thái của một lượt dệt. bits: hàng thẻ đang đọc. tt: vị trí thoi 0→1. rows: vải đã dệt, mới nhất ở đầu."""
    stamp(d, _than, 0, 0)
    L = 80*nang
    chon = [c == 'X' for c in bits]
    if moc_ > 0:
        for i in range(9):
            if not chon[i]:
                # móc bị kim đẩy lùi: nằm sau thanh nâng
                f = ap
                stamp(d, _moc_dong, cot(i)+13*f, THANH, a=moc_*(1-.3*f))
        thanh(d, THANH-L, moc_)
        for i in range(9):
            if chon[i]:
                stamp(d, _moc_dong, cot(i), THANH-L, a=moc_)
    for i in range(9):
        up = L if chon[i] else 0.
        sx = 0. if chon[i] else 13*ap*moc_
        if moc_ > 0:
            d.line('0c1219', 6, (cot(i)+sx, MAT+18-up), (cot(i), HEP-.45*up), a=.6*moc_)
            d.line('e9dcc0', 3, (cot(i)+sx, MAT+18-up), (cot(i), HEP-.45*up), a=moc_)
    # sợi dọc nằm dưới
    top = FELL-(CH if moi else 0)+CH*cuon+2
    for i in range(9):
        if not (chon[i] and nang > .02):
            soi_doc(d, cot(i), 985, top, 0.)
    # sợi ngang và con thoi đi trong khe
    ys = mix(KHE, FELL-CH/2, dap)
    if tt is not None and not moi:
        a, b = (170, 910) if rl > 0 else (910, 170)
        x = mix(a-rl*60, b+rl*60, tt)
        if tt > 0:
            x1 = min(max(x, 236), 844)
            d.line('6d5c3b', 15, (a+rl*66, ys+3), (x1, ys+3))
            d.line('f6ecd4', 11, (a+rl*66, ys), (x1, ys))
        if 0 < tt < 1 and thoi_ > 0:
            thoi(d, x, ys, thoi_)
    for i in range(9):
        if chon[i] and nang > .02:
            soi_doc(d, cot(i), 985, top, nang)
    for i in range(9):
        up = .45*L if chon[i] else 0.
        d.oval('2b1a08', cot(i), HEP-up, 11, 15)
        d.oval('ffe6a6', cot(i), HEP-up, 7.5, 11)
        d.rect(DO, cot(i)-5, HEP-up-9, 10, 18)
    # lược dập
    yl = mix(1098, FELL-CH-2, dap if tt is not None else 0.)
    for i in range(10):
        d.rect(THEP, cot(i)-CW/2-2.5, yl-46, 5, 60, a=.85)
    d.shape(GO2, *rrect(212, yl-62, 656, 20, 8))
    d.shape(GO2, *rrect(212, yl+8, 656, 20, 8))
    y0 = FELL+CH*cuon-(CH if moi else 0)
    rr = ([moi] if moi else [])+list(rows)
    vai(d, X0, y0, rr[:int((1960-y0)/CH)+1])
    if tram > 0:
        bo_tram(d, bits, xoay, ap, ke, truoc, lo, danh)
        if ap > .5:
            for i in range(9):
                f = (1. if chon[i] else 0.) if lo is None else lo[i]
                if f > .5:
                    # đầu kim lọt qua lỗ
                    y = TRAM+30*(1-ap)
                    d.oval('4d300c', cot(i), y, 11*E(ap, .5, 1))
                    d.oval(DONG, cot(i), y, 9*E(ap, .5, 1), k=2)


def soi_doc(d, x, y0, y1, n):
    """n: độ nhấc. Sợi nhấc lên dày hơn và đổ bóng xuống sợi ngang."""
    if n > 0:
        ym = HEP-28*n
        q = [(x, y0), (x, ym), (x, y1)]
        d.line('05080c', 20, *[(a+9*n, b+12*n) for a, b in q[1:]], a=.42*n)
        d.line('8d1420', 20+5*n, *q)
        d.line('dc2f35', 15+4*n, *q)
        d.line('ff9a88', 4+2*n, *[(a-3, b) for a, b in q], a=.9)
    else:
        d.line('5c0d18', 19, (x, y0), (x, y1))
        d.line('b8242e', 13, (x, y0), (x, y1))
        d.line('e8605a', 3, (x-3, y0), (x-3, y1), a=.8)


def chay(d, u, t0, dt, n, seq, dau=(), danh0=True, **kw):
    """Chạy n lượt dệt liên tiếp từ t0. dt là hàm hoặc số giây mỗi lượt. dau: vải có sẵn."""
    q = (u-t0)/dt if not callable(dt) else dt(u)
    q = min(max(q, 0.), n-1e-6)
    k = int(q)
    f = q-k
    m = len(seq)
    rows = [seq[j % m] for j in range(k-1, -1, -1)]+list(dau)
    bits, ke, tr = seq[k % m], seq[(k+1) % m], seq[(k-1) % m]
    xong = f > .78
    dn = (0 if k % m == 0 else (1 if (k+1) % m == 0 else (-1 if (k-1) % m == 0 else None))) if danh0 else None
    khung(d, u, rows, bits, ap=E(f, 0, .12)*(1-E(f, .80, .88)), nang=E(f, .10, .28)*(1-E(f, .78, .92)), tt=lin(f, .28, .60) if f < .78 else None,
          dap=E(f, .60, .78), cuon=E(f, .80, 1.) if xong else 0., xoay=E(f, .87, 1.), ke=ke, truoc=tr, moi=bits if xong else None,
          rl=1 if k % 2 == 0 else -1, danh=dn, **kw)
    return k, f


def ngon(d, x, y, a=1., s=1., r=0.):
    if a <= 0:
        return
    with d.group(x, y, s=s, r=r):
        for c, g in (('5b2d1a', 4), ('f2b48c', 0)):
            d.line(c, 48+2*g, (0, 24), (24, 130), (50, 300), a=a)
            d.oval(c, 0, 24, 24+g, a=a)
            d.shape(c, *rrect(-20-g, 250-g, 190+2*g, 220+2*g, 60), a=a)
        d.oval('ffe3cf', -4, 20, 12, 15, a=.9*a)


def kinh_lup(d, x, y, R, a=1., c=SANG, w=6):
    if a > 0:
        d.shape('0a0f16', *ring(x+3, y+5, R-w/2-1, R+w/2+1), a=.5*a)
        d.shape(c, *ring(x, y, R-w/2, R+w/2), a=a)


# ── Các khung ────────────────────────────────────────────────────────────────
def _tim_nho(d, cw=8):
    for j, r in enumerate(TIM):
        for i, c in enumerate(r):
            if c == 'X':
                d.rect('dc2f35', (i-4.5)*cw, (j-4)*cw*.8, cw+.6, cw*.8+.6)


def shot1(img, u, D):
    k = 1
    td, tk = T(k, 'Đẹp đấy'), T(k, 'Giờ khách')
    tv, tq = T(k, 'chạy vòng'), T(k, 'Mà mình')
    th, tn = T(k, 'hàng đầu'), T(k, 'mình đã nhấc')
    tt = T(k, 'Thử làm')
    khan = E(u, tk, tk+.9)*(1-E(u, tq-.2, tq+.7))
    may = E(u, tt-.1, tt+1.)
    with vector_layer(img) as d:
        nen(d)
        if may < 1:
            # khung gỗ nhỏ và trái tim dệt tay
            cw, ch = 74, 60
            s = mix(1., .205, khan)
            X, Y = mix(540, 190, khan), mix(1130, 700, khan)
            if khan > 0:
                a = E(khan, .2, .9)
                d.shape('0a0f16', *rrect(108, 610, 884, 1130, 16), a=.5*a)
                d.shape(NGA, *rrect(100, 596, 884, 1130, 14), a=a)
                for i in range(36):
                    d.line('cdb890', 2, (112, 614+i*31), (972, 614+i*31), a=.35*a)
                for i in range(44):
                    d.line('dc2f35', 3, (112+i*20, 1726), (112+i*20, 1752), a=.8*a)
                P = [(190+i*117, 700) for i in range(7)]+[(892, 700+i*117) for i in range(1, 8)]+[(892-i*117, 1519+97) for i in range(7)]+[(190, 1616-i*117) for i in range(1, 8)]
                for i, (x, y) in enumerate(P):
                    f = E(u, tv+.055*i, tv+.055*i+.25) if i else E(khan, .8, 1)
                    if f > 0:
                        stamp(d, _tim_nho, x, y, 1.12*f, a=a*f)
            a = 1-E(khan, .75, 1.)
            if a > 0:
                with d.group(X, Y, s=s):
                    for q in ((-440, -560, 70, 1130), (370, -560, 70, 1130)):
                        d.shape('0a0f16', *rrect(q[0]+8, q[1]+12, q[2], q[3], 12), a=.4*a)
                        d.shape(GO, *rrect(*q, 12), a=a, k=1)
                    for y in (-590, 520):
                        d.shape(GO2, *rrect(-460, y, 920, 66, 14), a=a)
                    for i in range(9):
                        x = (i-4)*cw
                        d.line('5c0d18', 21, (x, -524), (x, 520), a=a)
                        d.line('b8242e', 15, (x, -524), (x, 520), a=a)
                        d.line('e8605a', 3, (x-4, -524), (x-4, 520), a=.8*a)
                    n = 5+int(3*lin(u, .2, td-.4)+1e-6) if u < tk else 8
                    rr = (TRON,)+TIM[8-n:]+(TRON, TRON)
                    if n < 8:
                        rr = rr[1:]
                    vai(d, -4*cw, 60-ch*n, rr, cw, ch, 26, a)
                    if u < td:
                        # hai ngón tay nhấc từng sợi
                        f = lin(u, .2, td-.4)*3 % 1
                        x = mix(-3, 3, f)*cw
                        y = 60-ch*n-70
                        ngon(d, x-44, y, a*(1-E(u, td-.5, td)), .9, .30)
                        ngon(d, x+34, y+6, a*(1-E(u, td-.5, td)), .9, -.06)
                    if u > tq:
                        # hàng đầu tiên: không còn nhớ sợi nào đã nhấc
                        f = E(u, th-.2, th+.3)
                        yy = 60
                        d.shape(SANG, *(rrect(-4.5*cw-22, yy-6, 9*cw+44, ch+12, 14)), a=.28*f)
                        for i in range(9):
                            g = E(u, tn+.1*i, tn+.1*i+.3)
                            p = .5+.5*sin(u*5-i*1.7)
                            y = -472
                            d.oval('0a0f16', (i-4)*cw, y, 30, a=.8*g)
                            kinh_lup(d, (i-4)*cw, y, 27, g*(.35+.65*p), SANG, 5)
        if may > 0:
            with d.group(540, 1100+140*(1-may), s=.92+.08*may, anchor=(540, 1100)):
                with hop(d, 0, 1920-1420*may, 1080, 1420*may):
                    nen(d)
                    khung(d, u, TIM+(TRON, TRON), TRON, ap=0., moc_=0., tram=0.)
        che_tren(d)


def soi_lon(d, x, y0, y1, n=0., w=66):
    dx, dy = 26*n, 34*n
    d.line('05080c', w+4, (x+dx, y0+4), (x+dx, y1), a=.45*(.3+.7*n))
    s = 1+.13*n
    d.line('6b0f1b', w*s, (x, y0), (x, y1))
    d.line('c9262f', w*.8*s, (x, y0), (x, y1))
    d.line('ff7a68', w*.2*s, (x-w*.18, y0), (x-w*.18, y1), a=.8)
    for i in range(int((y1-y0)/34)):
        y = y0+i*34
        d.line('6b0f1b', 4, (x-w*.38*s, y+22), (x+w*.38*s, y), a=.4)


def soi_ngang(d, x0, x1, y, w=60):
    if x1 <= x0:
        return
    d.line('05080c', w+4, (x0, y+9), (x1, y+9), a=.35)
    d.line('9d8658', w, (x0, y), (x1, y))
    d.line('f1e5cb', w*.84, (x0, y-1), (x1, y-1))
    d.line('ffffff', w*.18, (x0, y-w*.2), (x1, y-w*.2), a=.7)
    for i in range(int((x1-x0)/32)):
        x = x0+i*32
        d.line('b9a37a', 4, (x, y+w*.36), (x+20, y-w*.36), a=.4)


def shot2(img, u, D):
    k = 2
    tn, tl = T(k, 'Mình nhấc'), T(k, 'luồn sợi')
    th, tx = T(k, 'hạ xuống'), T(k, 'Nhìn từ trên')
    tg, tt = T(k, 'gặp nhau'), T(k, 'Thử để')
    tk, tv = T(k, 'Chỗ ấy'), T(k, 'Thế là')
    XS = (270, 540, 810)
    n = E(u, tn+.2, tn+1.1)*(1-E(u, th-.1, th+.6))
    s1 = lin(u, tl, th-.4)
    # lượt hai: hai sợi ngoài nhấc, sợi giữa nằm dưới
    n2 = E(u, tt+.1, tt+.6)*(1-E(u, tk-.2, tk+.3))
    s2 = lin(u, tt+.6, tk-.1)
    Y1, Y2 = 1010, 1190
    het = E(u, tv-.1, tv+.9)
    with vector_layer(img) as d:
        nen(d)
        if het < 1:
            d.shape(GO2, *rrect(90, 540, 900, 60, 16))
            d.shape(GO2, *rrect(90, 1430, 900, 60, 16))
            up = lambda i: n if i == 1 else n2
            for i, x in enumerate(XS):
                if up(i) < .02:
                    soi_lon(d, x, 600, 1430)
            soi_ngang(d, 90, mix(60, 1000, s1), Y1)
            if s2 > 0:
                soi_ngang(d, mix(1020, 90, s2), 1000, Y2)
            for i, x in enumerate(XS):
                if up(i) >= .02:
                    soi_lon(d, x, 600, 1430, up(i))
            # sau khi hạ: sợi nằm trên che đoạn sợi ngang
            if u > th:
                a = 1. if n < .02 else 0.
                if a and s1 >= 1:
                    with hop(d, 480, Y1-46, 120, 92):
                        soi_lon(d, 540, 600, 1430)
            if n2 < .02 and s2 >= 1:
                for x in (270, 810):
                    with hop(d, x-60, Y2-46, 120, 92):
                        soi_lon(d, x, 600, 1430)
            if 0 < s1 < 1:
                thoi(d, mix(60, 1000, s1)+60, Y1, 1., 1.25)
                if n > .02:
                    soi_lon(d, 540, 600, 1430, n)
            if 0 < s2 < 1:
                thoi(d, mix(1020, 90, s2)-60, Y2, 1., 1.25)
                for x in (270, 810):
                    soi_lon(d, x, 600, 1430, n2)
            if s1 >= 1:
                # hàng thứ nhất vẫn nằm trên hai sợi ngoài, kể cả khi chúng được nhấc
                for x in (270, 810):
                    with hop(d, x-62, Y1-32, 150, 74):
                        soi_ngang(d, 90, 1000, Y1)
            f = fade(u, tg-.5, tt+.1, .35)
            kinh_lup(d, 540, Y1, 74+5*sin(u*5), f, SANG, 9)
            f = fade(u, tk-.1, tv+.2, .35)
            kinh_lup(d, 540, Y2, 74+5*sin(u*5), f, SANG, 9)
            # nhìn ngang: mặt cắt dọc theo sợi ngang
            a = E(u, .5, 1.2)
            d.shape('0c131c', *rrect(90, 1512, 900, 272, 26), a=.75*a)
            c2 = u > tt
            yo = [1690-110*up(i) for i in range(3)]
            sg = [(1 if i == 1 else -1) for i in range(3)] if not c2 else [(-1 if i == 1 else 1) for i in range(3)]
            s = s2 if c2 else s1
            if s > 0 and a > 0:
                kh = n2 if c2 else n
                q = []
                for j in range(61):
                    x = 110+860*j/60
                    w = 0.
                    for i, X in enumerate(XS):
                        w += sg[i]*exp_(-((x-X)/74)**2)
                    q.append((x, 1690+34*w*(1-kh)-53*kh))
                m = max(2, int(61*s))
                q = q[:m] if not c2 else q[61-m:]
                d.line('9d8658', 25, *q, a=a)
                d.line('f6ecd4', 19, *q, a=a)
            for i, X in enumerate(XS):
                d.oval('3d0810', X, yo[i], 33, a=a)
                d.oval(DO, X, yo[i], 29, k=2, a=a)
        if het > 0:
            # nhiều chỗ giao như thế ghép thành hình
            with hop(d, 0, 1920-1430*het, 1080, 1430*het):
                nen(d)
                cw, ch = 84, 74
                d.shape('0a0f16', *rrect(108, 640, 880, 960, 14), a=.4)
                vai(d, 540-4*cw, 700, (TRON,)+TIM+(TRON, TRON), cw, ch, 42)
        che_tren(d)


def exp_(x):
    return float(np.exp(x))


GX, GY, GC = 540-4*56, 540, 56     # giấy kẻ ô


def giay(d, a=1., hang=None, sang=0., lo4=0., x=GX, y=GY, c=GC, n=1.):
    """Mẫu tim trên giấy ô vuông. hang: hàng đang chọn."""
    w, h = 9*c, 8*c
    d.shape('0a0f16', *rrect(x-c/2-26, y-16, w+64, h+60, 10), a=.45*a)
    d.shape('fffdf5/f2ecd9', *rrect(x-c/2-34, y-28, w+68, h+60, 10), a=a)
    for j, r in enumerate(TIM):
        for i, ch in enumerate(r):
            if ch == 'X':
                f = min(1., max(0., n*72-(j*9+i)*.9))
                d.rect('dc2f35', x+(i-.5)*c+3, y+j*c+3, (c-6)*f, c-6, a=a)
    for i in range(10):
        d.line('8fa7bd', 2.4, (x+(i-.5)*c, y), (x+(i-.5)*c, y+h), a=.8*a)
    for j in range(9):
        d.line('8fa7bd', 2.4, (x-c/2, y+j*c), (x+w-c/2, y+j*c), a=.8*a)
    if hang is not None and sang > 0:
        q = rrect(x-c/2-7, y+hang*c-6, w+14, c+12, 10)
        d.line('0a0f16', 12, *q, q[0], a=.4*sang*a)
        d.line('f0a81c', 8, *q, q[0], a=sang*a)


def dui(d, x, y, a=1.):
    """Cây đục lỗ, mũi ở (x, y)."""
    if a <= 0:
        return
    with d.group(x, y):
        d.shape('0a0f16', *rrect(-20, -190, 48, 190, 10), a=.35*a)
        d.shape(THEP, (-15, 0), (15, 0), (18, -90), (-18, -90), a=a, k=1)
        d.shape(GO2, *rrect(-27, -220, 54, 134, 18), a=a, k=1)
        d.line('ffd9ae', 4, (-14, -205), (-14, -104), a=.6*a)


def shot3(img, u, D):
    k = 3
    th, tb = T(k, 'Cứ một hàng'), T(k, 'mình lấy')
    tk, td = T(k, 'muốn sợi'), T(k, 'mình đục')
    tc, tn = T(k, 'Cầm tấm'), T(k, 'Nhưng nếu')
    tt = T(k, 'nhấc từng')
    YT = 1230
    den = E(u, tb, tb+.8)
    lo = []
    dem = [i for i in range(9) if HOM[i] == 'X']
    for i in range(9):
        if i in dem:
            j = dem.index(i)
            t = td-.3+.29*j
            lo.append(E(u, t, t+.10))
        else:
            lo.append(0.)
    cam = E(u, tc, tc+.7)*(1-E(u, tn-.2, tn+.5))
    with vector_layer(img) as d:
        nen(d)
        giay(d, 1., 1, E(u, th, th+.6), n=E(u, 0, th-.2)*1.02)
        # sợi đỏ chờ bên dưới
        a = E(u, tk-.4, tk+.4)
        d.shape(GO, *rrect(178, 1470, 724, 40, 18), a=a)
        nh = [0.]*9
        x = None
        if u > tn:
            # dò từng lỗ rồi nhấc từng sợi, rất chậm
            v = (u-tn-.4)/1.0
            if v > 0:
                j = min(len(dem)-1, int(v))
                f = v-j
                for m in range(j):
                    nh[dem[m]] = 1.
                nh[dem[j]] = E(f, .45, .85)
                x = mix(cot(dem[j-1]) if j else cot(0)-90, cot(dem[j]), E(f, 0, .4))
        elif u > tk:
            p = E(u, tk, tk+.5)*(1-E(u, td, td+.6))
            for i in dem:
                nh[i] = p*(.5+.5*sin(u*4))*.7
        if a > 0:
            for i in range(9):
                yn = 34*nh[i]
                if nh[i] > .02:
                    d.line('05080c', 22, (cot(i)+10*nh[i], 1510), (cot(i)+10*nh[i], 1930), a=.4*nh[i]*a)
                d.line('6b0f1b', 20+7*nh[i], (cot(i), 1500), (cot(i), 1930), a=a)
                d.line('d62c34' if nh[i] > .02 else 'a8212b', 14+6*nh[i], (cot(i), 1500), (cot(i), 1930), a=a)
                d.line('ff8a78', 4, (cot(i)-3, 1500), (cot(i)-3, 1930), a=.8*a)
        f = fade(u, tk-.2, tc+.2, .5)
        if f > 0:
            for i in dem:
                x0 = GX+i*GC
                d.line('ffe08a', 3.5, (x0, GY+8*GC+34), (x0, 1040), (cot(i), 1120), (cot(i), YT-60), a=.75*f)
                d.line('ffe08a', 3.5, (cot(i), YT+58), (cot(i), 1470), a=.55*f)
        y = YT-46*cam+620*(1-den)
        with d.group(540, y, s=1+.07*cam, r=-.035*sin(u*2.4)*cam, anchor=(540, y)):
            d.oval('ffe08a', 540, y, 420, 130, a=.22*cam, k=3)
            the(d, HOM, 540, y, w=690, h=128, lo=lo, R=20, a=den)
        for j, i in enumerate(dem):
            t = td-.3+.29*j
            if t-.16 < u < t+.13:
                f = lin(u, t-.16, t)
                dui(d, cot(i), YT+4-46*(1-f*f)-30*E(u, t+.02, t+.13), E(u, t-.16, t-.10))
        for j, i in enumerate(dem):
            q = (u-td+.3-.29*j)/.6
            if 0 < q < 1:
                d.oval(BIA, cot(i)+18*q, YT+60+190*q*q, 14, 14*abs(cos(q*7))+2, a=1-q)
        if x is not None:
            kinh_lup(d, x, YT, 33, 1., SANG, 6)
            ngon(d, x+4, 1600-26*nh[dem[min(len(dem)-1, max(0, int((u-tn-.4)))) ]], 1., 1.)
        che_tren(d)


# ── Nhìn ngang: hai kim cạnh nhau ───────────────────────────────────────────
K1, K2 = 850, 990                  # độ cao hai kim
M1, M2 = 560, 730                  # hoành độ hai móc
YD, YT_ = 1440, 640                # chân móc, đỉnh móc


def the_ngang(d, x):
    """Thẻ nhìn chéo, tâm mặt thẻ ở x. Kim đến từ phía sau, bên phải."""
    ux, uy = 118, -46
    xa, xb = x-ux/2, x+ux/2
    y0, y1 = 748, 1092
    d.shape('0a0f16', (xb+8, y0+uy/2+14), (xb+8, y1+uy/2+14), (xa+8, y1-uy/2+14), (xa+8, y0-uy/2+14), a=.4)
    d.shape('a8781d', (xb, y0+uy/2), (xb+12, y0+uy/2+4), (xb+12, y1+uy/2+4), (xb, y1+uy/2))
    d.shape(BIA, (xb, y0+uy/2), (xb, y1+uy/2), (xa, y1-uy/2), (xa, y0-uy/2))
    d.line('fff6cf', 4, (xb, y0+uy/2), (xa, y0-uy/2), a=.9)
    with phang(d, ux/100, uy/100, 0, 1, x, 0):
        d.oval('8a5f16', 0, K1, 28, 33)
        d.oval('1a2430', 0, K1, 24, 29)
        d.oval('b07f22', 0, K2, 5, 6, a=.7)


def lo_xo_ngang(d, x0, x1, y, n=6, r=17):
    q = [(x0+(x1-x0)*i/(n*2), y+(r if i % 2 else -r)) for i in range(1, n*2)]
    q = [(x0, y)]+q+[(x1, y)]
    d.line('0a0f16', 9, *q)
    d.line('dfe9ef', 5, *q)


def kim(d, y, day, xm):
    """Kim ngang có khuyên ôm móc ở xm. day: đoạn bị đẩy lùi."""
    x0, x1 = 330+day, 890+day
    d.line('2b1a08', 17, (x0, y), (x1, y))
    d.line('d59b3c', 11, (x0, y), (x1, y))
    d.line('ffe6a6', 3.5, (x0, y-2.5), (x1, y-2.5))
    d.oval('2b1a08', x0, y, 11)
    d.oval(DONG, x0, y, 8.5)
    lo_xo_ngang(d, x1-4, 968, y, 5, 15)
    d.shape('2b1a08', *ring(xm+day, y, 13, 26))
    d.shape('d59b3c', *ring(xm+day, y, 15, 23))


def moc_ngang(d, x, day, yk, nang=0., a=1.):
    """Móc đứng, chân ở YD. day đẩy tại độ cao yk nên đỉnh lệch nhiều hơn."""
    k = day/(YD-yk)
    p = lambda y, dx=0.: (x+dx+k*(YD-y), y-nang)
    q = path([p(YD), p(YT_+26), (*p(YT_-22), *p(YT_-22, -58), *p(YT_+20, -58))])
    for w, c, g in ((21, '2b1a08', 0), (14, 'd59b3c', 0), (4.5, 'ffe6a6', -3)):
        d.line(c, w, *[(a_+g, b) for a_, b in q], a=a)
    d.oval('2b1a08', x, YD-nang+12, 19, a=a)
    d.oval('d59b3c', x, YD-nang+12, 14, a=a)
    d.oval('24384a', x, YD-nang+12, 6, a=a)


def luoi(d, x, nang, a=1.):
    """Lưỡi nâng cắt ngang, nằm ngay dưới mỏ móc."""
    y = YT_+52-nang
    d.shape('0a0f16', *rrect(x-74+4, y+6, 34, 56, 5), a=.5*a)
    d.shape(THEP, (x-74, y+10), (x-66, y), (x-48, y), (x-40, y+10), (x-40, y+56), (x-74, y+56), a=a, k=1)


def ngang(d, u, tien, nang=0., moc_=1., lu=1., soi=0., the_=1., tho=0.):
    """tien: thẻ đi tới 0→1. nang: độ nâng của khung lưỡi."""
    cx = mix(100, 388, tien)       # tâm mặt thẻ
    day = max(0., cx-330)
    N = 96*nang
    d.shape(GO, *rrect(964, 770, 66, 310, 10), k=1)
    d.shape(GO2, *rrect(430, YD+28, 470, 34, 8), a=moc_)
    if lu > 0:
        # hai lưỡi gắn chung một thanh
        d.shape('0a0f16', *rrect(448, YT_+118-N, 300, 30, 6), a=.5*lu)
        d.shape(THEP, *rrect(444, YT_+108-N, 300, 28, 6), a=lu)
        for x in (M1, M2):
            luoi(d, x, N, lu)
    if soi > 0:
        for j, (x, h) in enumerate(((M1, 118*nang), (M2, 0))):
            y = 1700
            ye = y-h
            d.line('e9dcc0', 4, (x, YD+22-(N if j == 0 else 0)), (x, ye-16), a=soi)
            q = [(60, y+30), (x, ye), (1040, y+30)]
            c = ('8d1420', 'dc2f35', 'ff8a78')
            for w, cc, g in ((21, c[0], 0), (14, c[1], 0), (4, c[2], -3)):
                d.line(cc, w, *[(a_, b+g) for a_, b in q], a=soi)
            d.oval('2b1a08', x, ye, 13, 19, a=soi)
            d.oval('ffe6a6', x, ye, 9, 14, a=soi)
            d.rect('dc2f35', x-9, ye-6, 18, 12, a=soi)
    if moc_ > 0:
        moc_ngang(d, M2, day, K2, 0., moc_)
        moc_ngang(d, M1, 0., K1, N, moc_)
    kim(d, K1, 0., M1)
    kim(d, K2, day, M2)
    if the_ > 0:
        the_ngang(d, cx)
        if cx > 330:
            # đầu kim trên lọt qua lỗ, hiện ở mặt trước thẻ
            d.line('2b1a08', 17, (330, K1), (cx+6, K1))
            d.line('d59b3c', 11, (330, K1), (cx+6, K1))
            d.line('ffe6a6', 3.5, (330, K1-2.5), (cx+6, K1-2.5))
            d.oval('2b1a08', 330, K1, 11)
            d.oval(DONG, 330, K1, 8.5)


def shot4(img, u, D):
    k = 4
    td, tk = T(k, 'Đẩy bìa'), T(k, 'Nơi nào có')
    tn, tl = T(k, 'Nơi nào bìa'), T(k, 'bị đẩy lùi')
    tb, ti = T(k, 'Bây giờ'), T(k, 'Và đây')
    tt = T(k, 'nâng một')
    tien = moc(u, (0, 0), (td, .10), (tk+.3, .82), (tn, .86), (tl+.5, 1.))
    mo = E(u, tb, tb+1.)
    lu = E(u, ti+.2, ti+1.2)
    z = mix(1.12, 1., E(u, tb-.2, tb+1.))
    with vector_layer(img) as d:
        nen(d)
        with d.group(540, mix(1060, 1080, mo), s=z, anchor=(540, mix(930, 1080, mo))):
            ngang(d, u, tien, 0., mo, lu)
            f = fade(u, tk+.1, tn+.1, .35)
            kinh_lup(d, 336, K1, 62+4*sin(u*5), f, SANG, 8)
            f = fade(u, tn+.3, tb+.1, .35)
            if f > 0:
                x = 560+max(0., mix(100, 388, tien)-330)
                y = K2+66
                for c, g in (('0a0f16', 5), (SANG, 0)):
                    d.shape(c, (x-70-g, y-9-g), (x, y-9-g), (x, y-26-g*1.6), (x+44+g*1.6, y), (x, y+26+g*1.6), (x, y+9+g), (x-70-g, y+9+g), a=f)
            f = fade(u, tt, D+1, .4)
            if f > 0:
                y = YT_+108
                q = rrect(436, y-10, 316, 48, 12)
                d.line(SANG, 6, *q, q[0], a=f*(.6+.4*sin(u*6)))
        che_tren(d)


def shot5(img, u, D):
    k = 5
    tq, tn = T(k, 'thanh ngang đi'), T(k, 'Những móc')
    tl, tm = T(k, 'nhấc lên'), T(k, 'Mỗi móc')
    tk, tt = T(k, 'Đúng cái'), T(k, 'Cho con')
    td = T(k, 'Dập sợi')
    nang = moc(u, (0, 0), (tq, .08), (tn, .34), (tl, .5), (tm-.1, 1.))
    ra = E(u, tm-.2, tm+.7)
    n2 = E(u, tm+.1, tm+1.6)
    with vector_layer(img) as d:
        nen(d)
        if ra < 1:
            with d.group(-1080*0, 0):
                ngang(d, u, 1., nang, 1., 1., soi=E(u, tn, tn+.7))
                f = fade(u, tq+.3, tn+.4, .35)
                kinh_lup(d, M2+58*(YD-YT_)/(YD-K2)-20, YT_+10, 76+4*sin(u*5), f, SANG, 8)
                f = fade(u, tn+.4, tm, .35)
                kinh_lup(d, M1-26, YT_+18-96*nang, 76+4*sin(u*5), f, SANG, 8)
        if ra > 0:
            x = 1080*(1-ra)
            with hop(d, x, 0, 1080, 1930):
                nen(d)
                with d.group(540, 1100, s=mix(1.06, 1., E(u, tm, tt)), anchor=(540, 1100)):
                    dap = E(u, td-.1, td+.5)
                    xong = u > td+.62
                    khung(d, u, VONG[5::-1]+(TRON,)*6, HOM, 1., n2, tt=lin(u, tt+.2, td-.45) if not xong else None, dap=dap, cuon=E(u, td+.7, td+1.3) if xong else 0.,
                          moi=HOM if xong else None)
                    f = fade(u, tk, tt+.6, .35)
                    if f > 0:
                        d.shape(SANG, *rrect(222, KHE-32, 636, 64, 30), a=.30*f*(.75+.25*sin(u*6)))
            if x > 1:
                d.line('ffe7b8', 6, (x, 490), (x, 1920), a=.6)
        che_tren(d)


# ── Chuỗi thẻ ────────────────────────────────────────────────────────────────
CT = [(318, 1480-i*196) for i in range(5)]+[(762, 696+i*196) for i in range(5)]


def day_the(d, xs, a=1.):
    for i in range(len(xs)-1):
        noi_the(d, xs[i], xs[i+1], a)


def noi_the(d, p, q, a=1., h=66):
    if a <= 0:
        return
    s = 1 if q[1] > p[1] else -1
    if abs(p[0]-q[0]) < 5:
        for t in (-1, 1):
            d.line('4b3a18', 9, (p[0]+t*128, p[1]+s*h*.7), (q[0]+t*128, q[1]-s*h*.7), a=.6*a)
            d.line('f6ecd4', 5, (p[0]+t*128, p[1]+s*h*.7), (q[0]+t*128, q[1]-s*h*.7), a=a)
    else:
        yy = p[1]+(-104 if p[1] < 1000 else 104)
        for t in (-1, 1):
            # hai dây giữ khoảng cách, vòng qua phía trên hoặc dưới
            w = t*(1 if p[0] < q[0] else -1)
            o = 22*w
            xa, xb = p[0]+t*128, q[0]-t*128
            c = -1 if p[1] < 1000 else 1
            q_ = path([(xa, p[1]+c*h*.7), (xa, yy+c*(-24*w), xa+(40 if xb > xa else -40), yy+c*(-24*w)), (xb-(40 if xb > xa else -40), yy+c*(-24*w)), (xb, yy+c*(-24*w), xb, q[1]+c*h*.7)])
            d.line('4b3a18', 9, *q_, a=.6*a)
            d.line('f6ecd4', 5, *q_, a=a)


def shot6(img, u, D):
    k = 6
    tr, td = T(k, 'rút tấm'), T(k, 'Đến hàng')
    tt, tx = T(k, 'thay một'), T(k, 'Mình xâu')
    tn, tb = T(k, 'nối tấm'), T(k, 'buộc một')
    tm, tk = T(k, 'Mỗi lần'), T(k, 'Khi sợi')
    tv = T(k, 'nhìn xuống')
    ch = E(u, tx-.3, tx+.6)
    ve_ = E(u, tm-.7, tm+.1)
    cuoi = tv-.1
    with vector_layer(img) as d:
        nen(d)
        if ch < 1:
            nang = 1-E(u, .1, 1.0)
            khung(d, u, (HOM,)+VONG[5::-1]+(TRON,)*6, HOM, ap=1-E(u, tr-.1, tr+.6), nang=nang, xoay=E(u, tt-.2, tt+.7), ke=TIM[0], truoc=TIM[2])
        if 0 < ch and ve_ < 1:
            with hop(d, 0, 1920*(1-ch), 1080, 1930):
                nen(d)
                hien = [E(u, tx-.1+.15*i, tx+.25+.15*i) for i in range(10)]
                for i in range(9):
                    noi_the(d, CT[i], CT[i+1], hien[i+1])
                noi_the(d, CT[9], CT[0], E(u, tn+.3, tn+.9))
                for i, (x, y) in enumerate(CT):
                    f = hien[i]
                    if f > 0:
                        dx = (-1 if i < 5 else 1)*300*(1-f)
                        g = fade(u, tn, tb, .3) if i in (0, 9) else 0.
                        if g > 0:
                            q = rrect(x-196, y-54, 392, 108, 16)
                            d.line(SANG, 7, *q, q[0], a=g)
                        the(d, VONG[i], x+dx, y, w=370, h=86, a=f, cw=36, R=11)
                no(d, CT[0][0]-168, CT[0][1], 1.05*E(u, tb+.3, tb+.8))
        if ve_ > 0:
            with hop(d, 0, 0, 1080, 1930*ve_):
                nen(d)
                w = (tm+.1, cuoi)
                chay(d, u, w[0], (w[1]-w[0])/10, 10, VONG, dau=(TRON, TRON))
            if ve_ < 1:
                d.line('ffe7b8', 6, (0, 1930*ve_), (1080, 1930*ve_), a=.6)
        che_tren(d)


def shot7(img, u, D):
    k = 7
    tm, tc = T(k, 'Mình không'), T(k, 'cái móc')
    tl, th = T(k, 'Chỉ lấy'), T(k, 'cái hõm')
    tn, td = T(k, 'Ngay chỗ'), T(k, 'mình đục')
    tb, tr = T(k, 'Bạn thử'), T(k, 'Cho máy')
    rows = VONG[::-1]+(TRON, TRON)
    mo = E(u, tl, tl+.9)*(1-E(u, tr-.8, tr))
    lo = E(u, td+.45, td+.55)
    with vector_layer(img) as d:
        nen(d)
        if mo < 1:
            z = mix(1.10, 1., E(u, 0, 1.6))
            with d.group(540, 1300, s=z, anchor=(540, 1300)):
                if u < tr:
                    khung(d, u, rows, VONG[0], ap=0., danh=0, ke=VONG[1], truoc=VONG[-1])
                else:
                    chay(d, u, tr, (D-tr)/5.6, 6, VONG2, dau=rows)
            f = fade(u, tc-.1, tl+.1, .3)
            if f > 0:
                q = rrect(226, 578, 628, 100, 20)
                d.line(SANG, 6, *q, q[0], a=.9*f)
        if mo > 0:
            with hop(d, 0, 1920*(1-mo), 1080, 1930):
                nen(d)
                # mẫu trên giấy và tấm thẻ cùng hàng
                giay(d, 1., 1, E(u, tl+.5, tl+1.1), y=560)
                i = 4
                x0, y0 = GX+4*GC, 560+1.5*GC
                f = E(u, th-.1, th+.4)
                kinh_lup(d, x0, y0, 44+4*sin(u*5), f, 'f0a81c', 7)
                YT = 1350
                for j in (0, 1, 2, 3, 5, 6, 7, 8):
                    d.line('ffe08a', 3, (GX+j*GC, 560+8*GC+34), (GX+j*GC, 1075), (cot(j), 1170), (cot(j), YT-66), a=.4*E(u, tl+.6, tl+1.2))
                the(d, HOM, 540, YT, w=700, h=134, R=21, lo=[1 if c == 'X' else lo for c in HOM])
                f = E(u, tn, tn+.5)
                d.line('f0a81c', 5, (x0, y0+48), (x0, 1130), (cot(i), YT-46), a=.9*f)
                if lo < .5:
                    kinh_lup(d, cot(i), YT, 36+3*sin(u*6), f, 'dc2f35', 6)
                t = td+.5
                if u < t+.9:
                    g = E(u, tn+.6, td+.1)
                    y = YT-190+40*0
                    q = lin(u, t-.16, t)
                    y = mix(YT-150, YT+4, q*q) if u < t+.05 else mix(YT+4, YT-150, E(u, t+.05, t+.5))
                    dui(d, cot(i), y, g*(1-E(u, t+.45, t+.85)))
                q = (u-t)/.8
                if 0 < q < 1:
                    d.oval(BIA, cot(i)+30*q, YT+70+330*q*q, 21, 21*abs(cos(q*8))+3, a=1-q**3)
                if u > t:
                    kinh_lup(d, cot(i), YT, 40+60*E(u, t, t+.7), 1-E(u, t, t+.7), SANG, 6)
                # chỗ trống chờ câu trả lời
                f = E(u, tb, tb+.6)
                if f > 0:
                    d.shape('0c131c', *rrect(190, 1540, 700, 240, 28), a=.7*f)
                    for s, X in ((0, 365), (1, 715)):
                        for j, r in enumerate(TIM):
                            for m, c in enumerate(r):
                                if c == 'X':
                                    d.rect('dc2f35' if s == 0 else '5b6b7c', X+(m-4.5)*24, 1572+j*22, 24.6, 22.6, a=f)
                    kinh_lup(d, 715, 1572+33, 25+3*sin(u*6), f, SANG, 5)
        che_tren(d)


def shot8(img, u, D):
    k = 8
    tl, tm = T(k, 'Lần theo'), T(k, 'đúng cái móc')
    tt, tc = T(k, 'lần trước'), T(k, 'Chỉ một')
    ta, tn = T(k, 'Với chiếc'), T(k, 'muốn cất')
    tr = T(k, 'treo lên')
    rows = VONG2[6::-1]+VONG[::-1]+(TRON,)     # vừa xong hàng hõm, thêm một hàng đỉnh ở dưới
    rows = VONG2[7::-1]+VONG[::-1]+(TRON,)
    anh0, anh1 = ta+.1, tn+.05
    x = cot(4)
    # chấm mới nằm ở hàng thứ hai từ trên xuống
    yd = FELL+CH*1.5
    p = moc(u, (tl, 0), (tl+1.3, .42), (tm+.2, .72), (tc-.2, .8), (tc+.6, 1.))
    ys = [yd, FELL-30, HEP, MAT, THANH-62, TRAM]
    z = .86
    with vector_layer(img) as d:
        nen(d)
        if u < anh1:
            with d.group(540, 520, s=z, anchor=(540, 540)):
                khung(d, u, rows, HOM2, 1., 1.)
                f = E(u, .1, .6)*(1-E(u, tl+.6, tl+1.2))
                kinh_lup(d, x, yd, 48+4*sin(u*5), f, SANG, 8)
                # đường lần: vải, sợi, dây, móc, rồi lỗ
                if p > 0:
                    a = 1.
                    y1 = mix(yd, THANH-70, min(1., p/.8))
                    d.line(SANG, 22, (x, yd), (x, y1), a=.35*a)
                    d.line('fff6cf', 7, (x, yd), (x, y1), a=.95*a)
                    d.oval(SANG, x, y1, 34, a=.8*(1-E(p, .8, .9)), k=3)
                    f = E(u, tm, tm+.4)*(1-E(u, tc-.1, tc+.3))
                    q = rrect(x-52, THANH-128, 88, 110, 24)
                    d.line(SANG, 7, *q, q[0], a=f)
                    f = fade(u, tt, tc+.1, .3)
                    if f > 0:
                        # vị trí của móc ở lượt trước, lệch ra sau thanh nâng
                        stamp(d, _moc_dong, x+34, THANH-10, a=.45*f*(.7+.3*sin(u*6)))
                    f = E(u, tc, tc+.4)
                    kinh_lup(d, x, TRAM, 38+4*sin(u*6), f, SANG, 8)
        if u >= anh1-.35:
            f = E(u, anh1-.1, anh1+.5)
            tuong(d, u, k, f, tn, tr, D)
        che_tren(d)
    if anh0 <= u < anh1+.35:
        from core.tu_lieu import anh
        anh(img, GOC/'assets/the_jacquard.jpg', u, anh0, anh1+.3, credit='Robert-brook · Wikimedia Commons · CC0', focus=(.5, .5), zoom=(1.03, 1.12))
        with vector_layer(img) as d:
            f = E(u, anh0, anh0+.3)*(1-E(u, anh1, anh1+.3))
            che_tren(d, .72*f)


def tuong(d, u, k, f, tn, tr, D):
    """Chuỗi thẻ tháo khỏi máy, treo lên móc gỗ cạnh chiếc khăn."""
    nen(d)
    len_ = E(u, tn+.6, tr+.5)
    # khăn gấp có hai trái tim
    d.shape(GO2, *rrect(560, 640, 440, 34, 14))
    d.shape('0a0f16', *rrect(606, 668, 364, 836, 10), a=.4)
    ch, cw = 38, 30
    vai(d, 780-4*cw, 662, (TRON, TRON)+VONG2[7::-1]+VONG[::-1]+(TRON, TRON), cw, ch, 38)
    for i in range(18):
        d.line('dc2f35', 4, (632+i*17.4, 1498), (630+i*17.4, 1538))
    xb, y0 = 300, mix(1090, 700, len_)
    r = .05*sin(u*2.6)*(1-E(u, tr+.6, D))
    # móc treo
    d.shape(GO2, *rrect(140, 616, 330, 40, 14))
    d.line('2b1a08', 15, (xb, 640), (xb, 704), (xb+4, 726, xb+26, 722))
    d.line('d59b3c', 9, (xb, 640), (xb, 704), (xb+4, 726, xb+26, 722))
    with d.group(xb, y0, r=r):
        for t in (-1, 1):
            d.line('4b3a18', 8, (0, 6), (t*104, 86), (t*104, 86+9*86), a=.6)
            d.line('f6ecd4', 5, (0, 6), (t*104, 86), (t*104, 86+9*86))
        for i in range(10):
            the(d, VONG2[i], 0, 104+i*86, w=296, h=64, cw=29, R=9)
        no(d, 0, 22, .95)
