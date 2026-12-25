"""Tháp thép có quả nặng ở phòng đỉnh. Mọi chuyển động lấy từ một hệ hai bậc tự do có cản."""
from .ve import *
from functools import lru_cache
import math

XTHEP = '7fd0f2/2f7fb4/143f66'
XKINH = '1d4d75/14385a/0b2440'
BAC = 'ffffff/b9cad8/5f7385'
VANG = 'fff0a8/e6b13a/8a5a12'
SON = 'ff5a4d'
KEM = 'fff3d6'

# ── Hệ hai bậc tự do ─────────────────────────────────────────────────────────
F1 = .62                 # nhịp riêng của tháp, lượt mỗi giây
W1 = 2*math.pi*F1
Z1 = .03                 # cản của tháp
MU = .10                 # quả nặng so với khối lượng tháp quy về mái
L0 = 225.                # chiều dài dây đã chỉnh, tính bằng điểm ảnh
FT = .93                 # nhịp quả nặng so với nhịp tháp khi dây dài L0
AD = 8.                  # biên độ đế, dùng chung cho mọi phép thử
F2 = F1/math.sqrt(1+MU)  # nhịp riêng khi bắt chặt quả nặng
N = 240


def _ma(f, mode, L, z2):
    w, w2 = 2*math.pi*f, W1*FT*math.sqrt(L0/L)
    A = np.zeros((6, 6))
    A[0, 1] = A[2, 3] = 1
    A[4, 5], A[5, 4] = w, -w
    m = 1+MU if mode == 'cung' else 1.
    r = np.array([-W1*W1, -2*Z1*W1, 0, 0, AD*W1*W1, AD*2*Z1*W1*w])
    if mode == 'treo':
        k, c = MU*w2*w2, MU*2*z2*w2
        r += np.array([-k, -c, k, c, 0, 0])
        A[1] = r
        A[3] = [w2*w2, 2*z2*w2, -w2*w2, -2*z2*w2, 0, 0]
    else:
        A[1] = A[3] = r/m
    M = np.eye(6)
    X = np.eye(6)
    for i in range(1, 14):
        X = X@A/(N*i)
        M = M+X
    return M


@lru_cache(None)
def giai(t0, T, y0, segs):
    """Tích phân chính xác từng bước. segs: (mốc giây, nhịp, kiểu, dài dây, cản dây, đế chạy, pha hoặc None)."""
    n = int((T-t0)*N)+2
    out = np.zeros((n, 4))
    y = np.array(list(y0)+[0., 1.])
    k, M, on = -1, None, True
    for i in range(n):
        t = t0+i/N
        while k+1 < len(segs) and t >= segs[k+1][0]:
            k += 1
            _, f, mode, L, z2, on, ph = segs[k]
            M = _ma(f, mode, L, z2)
            if ph is not None:
                y[4], y[5] = math.sin(ph), math.cos(ph)
            if not on:
                y[4] = y[5] = 0.
            if mode != 'treo':
                y[2], y[3] = y[0], y[1]
        out[i] = y[0], y[2], AD*y[4], y[1]
        y = M@y
    return out


def tt(u, t0, T, y0, segs):
    """(mái, quả nặng, đế) tại giây u."""
    o = giai(t0, T, y0, segs)
    q = min(max((u-t0)*N, 0), len(o)-1.001)
    i = int(q)
    a = o[i]+(o[i+1]-o[i])*(q-i)
    return float(a[0]), float(a[1]), float(a[2])


def quet(u, w, t0, T, y0, segs):
    o = giai(t0, T, y0, segs)
    a, b = int(max(0, (u-w-t0)*N)), int(max(1, (u-t0)*N))
    x = o[a:max(b, a+1), 0]
    return float(x.min()), float(x.max())


def seg(t, f=F1, mode='khong', L=L0, z2=.04, on=True, ph=None):
    return (t, f, mode, L, z2, on, ph)


O4 = (0., 0., 0., 0.)


def bien(f, mode, z2=.168):
    """Biên độ mái khi đã ổn định, tính trực tiếp bằng số phức."""
    w = 2*math.pi*f
    w2 = W1*FT
    s = 1j*w
    b = W1*W1+2*Z1*W1*s
    if mode == 'khong':
        x = b/(s*s+b)
    elif mode == 'cung':
        x = b/((1+MU)*s*s+b)
    else:
        g = w2*w2+2*z2*w2*s
        q = g/(s*s+g)
        x = b/(s*s+b+MU*g*(1-q))
    return abs(x)*AD


# ── Nền ──────────────────────────────────────────────────────────────────────
def _nen(d):
    d.rect('060b1c/0c1a38/1b3258', 0, 0, 1080, 1920)
    d.oval('3f6da8', 540, 1500, 900, 520, a=.28, k=3)
    r = np.random.RandomState(5)
    for i in range(70):
        d.oval('dfeaff', r.uniform(0, 1080), r.uniform(480, 1250), r.uniform(1, 2.6), a=r.uniform(.15, .55))
    x = -10
    while x < 1080:
        w, h = r.uniform(50, 110), r.uniform(90, 330)
        d.rect('0d1c38', x, 1650-h, w, h+10)
        for a in range(int(w/17)-1):
            for b in range(int(h/24)-1):
                if r.rand() < .28:
                    d.rect('ffd98a', x+9+a*17, 1650-h+12+b*24, 7, 10, a=r.uniform(.2, .6))
        x += w+r.uniform(2, 14)
    d.rect('152844/0a1428', 0, 1650, 1080, 280)
    d.line('4f77a8', 3, (0, 1650), (1080, 1650), a=.6)


def nen(d):
    stamp(d, _nen, 0, 0)


def che_tren(d, m=.92):
    d.rect('070d20', 0, 0, 1080, 430, a=m)
    for i in range(12):
        d.rect('070d20', 0, 430+i*6, 1080, 6, a=m*(1-(i+.5)/12))


# ── Tháp ─────────────────────────────────────────────────────────────────────
YB, YS, YT, YM, YD = 1590, 930, 600, 574, 532    # đế, sàn phòng, chỗ treo, mái, chấm đèn
R0 = 62


def lech(y, st):
    x1, _, xb = st
    h = max(0., (YB-y)/(YB-YT))
    return xb+(x1-xb)*h**1.45


def _cau(d, R):
    """Quả nặng vàng xếp từ nhiều đĩa thép."""
    n = 13
    d.oval('2a1a05', 0, 0, R+4)
    for i in range(n):
        y0 = -R+2*R*i/n
        y1 = -R+2*R*(i+1)/n
        ym = (y0+y1)/2
        w = math.sqrt(max(0, R*R-ym*ym))
        d.shape('ffe9a0/d9a233/7a4d0e', *rrect(-w, y0, 2*w, y1-y0-1.2, (y1-y0)*.35), k=1)
        d.line('fff6cf', max(1.2, R*.02), (-w*.8, y0+1.5), (w*.25, y0+1.5), a=.65)
        d.line('4a2e08', max(1., R*.022), (-w, y1-.6), (w, y1-.6), a=.75)
    d.oval('fffbe6', -R*.36, -R*.42, R*.28, R*.2, a=.35, k=3)


def cau(d, x, y, R=R0, a=1.):
    stamp(d, _cau, x, y, a=a, args=(float(R),))


def giam_chan(d, p, q, a=1., nong=0., s=1.):
    """Ống dầu nối sàn p với quả nặng q."""
    dx, dy = q[0]-p[0], q[1]-p[1]
    l = math.hypot(dx, dy)
    with d.group(p[0], p[1], r=math.atan2(dy, dx)):
        d.line('0a1222', 13*s, (60*s, 0), (l, 0), a=a)
        d.line(('c9d8e4'), 8*s, (60*s, 0), (l, 0), a=a)
        d.shape('0a1222', *rrect(-3*s, -15*s, 92*s, 30*s, 8*s), a=a)
        d.shape(XTHEP, *rrect(0, -12*s, 86*s, 24*s, 6*s), a=a)
        if nong > 0:
            d.shape('ff8a3c', *rrect(0, -12*s, 86*s, 24*s, 6*s), a=.75*nong*a)
        for x in (0, l):
            d.oval('0a1222', x, 0, 9*s, a=a)
            d.oval(BAC, x, 0, 6*s, k=2, a=a)


def bulong(d, x, y, r=0., a=1., s=1.):
    with d.group(x, y, s=s, r=r):
        d.shape('0a1222', *[(15*cos(i*pi/3), 15*sin(i*pi/3)) for i in range(6)], a=a)
        d.shape(BAC, *[(12*cos(i*pi/3), 12*sin(i*pi/3)) for i in range(6)], a=a)
        d.line('33465a', 3, (-7, 0), (7, 0), a=a)


def bon_bat(d, x, thao=0., a=1.):
    """Bệ kẹp quả nặng vào sàn. thao: vít xoay ra."""
    y = YS-14
    d.shape('0a1222', (x-98, y+3), (x-70, y-32), (x+70, y-32), (x+98, y+3), a=a)
    d.shape(XTHEP, (x-92, y), (x-67, y-28), (x+67, y-28), (x+92, y), a=a)
    for i, s in enumerate((-1, 1)):
        f = E(thao, .15*i, .75+.25*i)
        bulong(d, x+s*78, y-10-70*f, f*9, a*(1-E(f, .85, 1)))


def thap(d, st, X=540, qua=None, L=L0, thao=0., dau=0., nong=0., den=1., a=1., day=1., mam=True, tam=False):
    """st: (mái, quả nặng, đế). qua: None, 'cung' hoặc 'treo'."""
    o = lambda y: X+lech(y, st)
    x1, x2, xb = st
    n = 8
    ys = [YB-(YB-YS)*i/n for i in range(n+1)]
    w = lambda y: 150+22*(YB-y)/(YB-YS)
    if mam:
        d.shape('050a16', *rrect(X+xb-262, YB+10, 524, 46, 10), a=.6*a)
        d.shape(BAC, *rrect(X+xb-256, YB, 512, 38, 9), a=a)
        for s in (-1, 1):
            d.oval('0a1222', X+s*170, YB+48, 14, a=a)
            d.oval(BAC, X+s*170, YB+48, 11, k=2, a=a)
    for i in range(n):
        y0, y1 = ys[i], ys[i+1]
        a0, a1, w0, w1 = o(y0), o(y1), w(y0), w(y1)
        d.shape(XKINH, (a0-w0, y0), (a0+w0, y0), (a1+w1, y1), (a1-w1, y1), a=a)
        for j in range(6):
            q = -1+2*(j+.5)/6
            if (i*7+j*5) % 4 != 0:
                am, wm = (a0+a1)/2, (w0+w1)/2
                d.rect('ffd98a' if (i*3+j) % 5 == 0 else '5fa9d6', am+q*wm-17, y1+22, 34, 42, a=(.55 if (i*3+j) % 5 == 0 else .28)*a)
        d.line('2f7fb4', 6, (a0-w0, y0), (a1+w1, y1), a=.75*a)
        d.line('2f7fb4', 6, (a0+w0, y0), (a1-w1, y1), a=.75*a)
    for s in (-1, 1):
        q = [(o(y)+s*w(y), y) for y in ys]
        d.line('0a1a30', 22, *q, a=a)
        d.line('3f97cc', 15, *q, a=a)
        d.line('b5e6fb', 4, *[(x-3, y) for x, y in q], a=.8*a)
    for y in ys:
        d.line('0a1a30', 15, (o(y)-w(y)-6, y), (o(y)+w(y)+6, y), a=a)
        d.line('58b0dd', 9, (o(y)-w(y)-6, y), (o(y)+w(y)+6, y), a=a)
    # phòng đỉnh cắt mở
    f0, f1, W = o(YS), o(YT-10), 222
    d.shape('0a1730/10264a/0b1a34', (f0-W, YS), (f0+W, YS), (f1+W, YT-10), (f1-W, YT-10), a=a)
    d.oval('ffdf9a', (f0+f1)/2, 760, 230, 180, a=.07*a, k=3)
    for s in (-1, 1):
        for c, g in (('0a1a30', 24), ('3f97cc', 17)):
            d.line(c, g, (f0+s*W, YS), (f1+s*W, YT-10), a=a)
        d.line('b5e6fb', 4, (f0+s*W-4, YS), (f1+s*W-4, YT-10), a=.8*a)
    d.shape('0a1a30', *rrect(f0-W-22, YS-12, 2*W+44, 32, 6), a=a)
    d.shape(XTHEP, *rrect(f0-W-18, YS-9, 2*W+36, 25, 5), a=a)
    r1 = o(YM)
    d.shape('0a1a30', *rrect(r1-W-26, YM-13, 2*W+52, 34, 7), a=a)
    d.shape(XTHEP, *rrect(r1-W-22, YM-10, 2*W+44, 27, 6), a=a)
    lam = o(YD)
    d.line('0a1a30', 13, (r1, YM-8), (lam, YD), a=a)
    d.line('b9cad8', 7, (r1, YM-8), (lam, YD), a=a)
    piv = X+x1
    if qua == 'treo':
        dx = max(-L*.93, min(L*.93, x2-x1))
        by = YT+math.sqrt(L*L-dx*dx)
        bx = piv+dx
        if dau > 0:
            for s in (-1, 1):
                giam_chan(d, (f0+s*200, YS-26), (bx, by+R0-6), dau*a, nong)
        for s in (-1, 1):
            d.line('050a16', 9, (piv+s*20, YT), (bx+s*20, by-40), a=day*a)
            d.line('dfe9f1', 5, (piv+s*20, YT), (bx+s*20, by-40), a=day*a)
        d.shape(BAC, *rrect(piv-34, YT-8, 68, 16, 5), a=day*a)
        cau(d, bx, by, a=a)
        if tam:
            d.oval('0a1222', bx, by, 13, a=a)
            d.oval('ffffff', bx, by, 9, a=a)
    elif qua == 'cung':
        bx, by = o(870), YS-14-R0+2
        cau(d, bx, by, a=a)
        bon_bat(d, bx, thao, a)
    else:
        bx = by = None
    if den > 0:
        d.oval(SON, lam, YD, 60, a=.5*den*a, k=3)
        d.oval('5a0d0a', lam, YD, 17, a=a)
        d.oval(SON, lam, YD, 14, a=a)
        d.oval('ffe0d8', lam-4, YD-4, 5, a=a)
    return lam, piv, bx, by


def vet(d, X, lo, hi, y=YD, a=1., c=SON, w=9, s=1.):
    """Đoạn mái đã quét qua."""
    if a <= 0:
        return
    d.line(c, w*2.2, (X+lo, y), (X+hi, y), a=.18*a)
    d.line(c, w, (X+lo, y), (X+hi, y), a=.55*a)
    for x in (lo, hi):
        d.line(c, w*.55, (X+x, y-20*s), (X+x, y+20*s), a=a)


def ma_vet(d, X, b, y=YD, a=1., h=26):
    """Hai vạch gạch nhớ độ quét cũ."""
    for s in (-1, 1):
        for i in range(3):
            d.line(KEM, 4, (X+s*b, y-h+i*19), (X+s*b, y-h+i*19+11), a=a)


def the_nen(d, x, y, w, h, a=1.):
    d.shape('030814', *rrect(x+4, y+7, w, h, 22), a=.5*a)
    d.shape('0c1830', *rrect(x, y, w, h, 22), a=.94*a)
    q = rrect(x, y, w, h, 22)
    d.line('3f6da8', 2.5, *q, q[0], a=.7*a)


def bang_nhip(d, u, pha, y=1782, a=1., c='9fd8f5', x=90, w=900, h=118, nhan_=None):
    """Băng nhịp đẩy chạy sang trái. pha(t): pha của đế."""
    if a <= 0:
        return
    the_nen(d, x, y-h/2, w, h, a)
    q = []
    for i in range(121):
        t = u-3.2+4.2*i/120
        q.append((x+24+(w-48)*i/120, y-h*.28*math.sin(pha(t))))
    k = int(120*3.2/4.2)
    d.line(c, 5, *q[:k+1], a=a)
    d.line(c, 4, *q[k:], a=.28*a)
    d.oval('ffffff', *q[k], 9, a=a)


def tay(d, x, y, r=0., a=1., s=1.):
    if a <= 0:
        return
    with d.group(x, y, r=r, s=s):
        for c, g in (('3d1d10', 5), ('f0ae84', 0)):
            d.line(c, 40+2*g, (0, 0), (70, 6), (150, 12), a=a)
            d.shape(c, *rrect(110-g, -46-g, 150+2*g, 120+2*g, 44), a=a)
            d.shape(c, *rrect(230-g, -30-g, 330, 88+2*g, 30), a=a)
        d.oval('ffe0cc', -6, -6, 13, 9, a=.8*a)
        for i in range(3):
            d.line('b9704c', 4, (124, -14+i*28), (168, -14+i*28), a=.6*a)


def mui(d, x, y, l, a=1., c='7df0d8', w=17):
    """Mũi tên ngang dài l, âm là sang trái."""
    if a <= 0 or abs(l) < 6:
        return
    s = 1 if l > 0 else -1
    b = min(abs(l), 34)
    for cc, g in (('04121a', 5), (c, 0)):
        d.line(cc, w+2*g, (x, y), (x+l-s*b*.8, y), a=a)
        d.shape(cc, (x+l+s*g*1.5, y), (x+l-s*b-s*g*.6, y-w*1.35-g*1.3), (x+l-s*b-s*g*.6, y+w*1.35+g*1.3), a=a)


def khoanh(d, x, y, R, a=1., c='ffe08a', w=7):
    if a > 0:
        d.shape(c, *ring(x, y, R-w/2, R+w/2), a=a)


# ── Khung 1 ──────────────────────────────────────────────────────────────────
def shot1(img, u, D):
    k = 1
    tb, tn = T(k, 'Bên dưới'), T(k, 'Nhìn lên')
    tq, tm = T(k, 'Bây giờ'), T(k, 'Muốn mái')
    tv, tr = T(k, 'bắt vít'), T(k, 'hay treo')
    sg = (-9., D+1, O4, (seg(-9.),))
    st = tt(u, *sg)
    nho = E(u, tq-.1, tq+1.)
    s = mix(1., .66, nho)
    with vector_layer(img) as d:
        nen(d)
        with d.group(540, mix(1600, 1210, nho), s=s, anchor=(540, 1600)):
            if nho > 0:
                d.shape('152844', *rrect(120, 1649, 840, 60, 20), a=nho)
            lo, hi = quet(u, 1.7, *sg)
            vet(d, 540, lo, hi, a=E(u, tn-.4, tn+.6))
            thap(d, st)
            f = fade(u, tb-.1, tn+.1, .3)
            for s_ in (-1, 1):
                mui(d, 540+s_*285, YB+20, s_*78, f*(.35+.65*max(0, s_*math.cos(2*math.pi*F1*(u+9)))))
        if nho > 0:
            # quả nặng và hai cách lắp
            for j, (x, t) in enumerate(((290, tv), (790, tr))):
                f = E(u, tm-.2+.12*j, tm+.5+.12*j)
                if f <= 0:
                    continue
                y = 1330+60*(1-f)
                the_nen(d, x-210, y, 420, 440, f)
                d.shape(XTHEP, *rrect(x-170, y+50, 340, 24, 6), a=f)
                d.shape(XTHEP, *rrect(x-170, y+370, 340, 24, 6), a=f)
                for s_ in (-1, 1):
                    d.line('3f97cc', 13, (x+s_*160, y+72), (x+s_*160, y+372), a=f)
                g = E(u, t, t+.4)
                if j == 0:
                    cau(d, x, y+302, a=f)
                    d.shape(XTHEP, (x-92, y+372), (x-66, y+344), (x+66, y+344), (x+92, y+372), a=f)
                    for s_ in (-1, 1):
                        bulong(d, x+s_*78, y+360-50*(1-E(u, t-.2, t+.7)), 8*E(u, t-.2, t+.9), f)
                else:
                    q = .5*math.sin(3.6*(u-t))*E(u, t-.1, t+.8)
                    bx, by = x+205*math.sin(q), y+74+205*math.cos(q)
                    for s_ in (-1, 1):
                        d.line('dfe9f1', 5, (x+s_*18, y+74), (bx+s_*18, by-38), a=f)
                    cau(d, bx, by, a=f)
                h = fade(u, t-.1, (tr if j == 0 else D+1), .3)
                q_ = rrect(x-210, y, 420, 440, 22)
                d.line('ffe08a', 7, *q_, q_[0], a=h*f)
        che_tren(d)


# ── Khung 2 ──────────────────────────────────────────────────────────────────
def shot2(img, u, D):
    k = 2
    tk, tb = T(k, 'mình kéo'), T(k, 'buông tay')
    td, tn = T(k, 'Đếm xem'), T(k, 'Đấy là')
    tg, tx = T(k, 'Bây giờ'), T(k, 'Giống như')
    ts = T(k, 'sau vài')
    X0 = 62.
    te = tg+.15
    sg = (tb, D+1, (X0, 0., X0, 0.), (seg(tb, on=False), seg(te, ph=(W1*(te-tb)+math.pi) % (2*math.pi))))
    keo = E(u, tk, tb-.25)
    st = tt(u, *sg) if u > tb else (X0*keo, X0*keo, 0.)
    Tr = 1/F1
    with vector_layer(img) as d:
        nen(d)
        if u > tb:
            lo, hi = quet(u, 1.7, *sg)
            vet(d, 540, lo, hi, a=E(u, tb+.6, tb+1.4))
        ma_vet(d, 540, X0*math.exp(-Z1*W1*(te-tb)), a=.9*E(u, tg, tg+.6))
        lam, *_ = thap(d, st)
        f = 1-E(u, tb, tb+.4)
        tay(d, lam+30+260*(1-E(u, tk-.7, tk))+150*E(u, tb, tb+.5), YD+34, 0., E(u, tk-.8, tk-.2)*f, .8)
        # mỗi lần đèn trở lại phía phải
        m = max(0., (u-tb)/Tr)
        j = int(m)
        if u > tb and j >= 1:
            g = 1-min(1, (m-j)/.45)
            khoanh(d, 540+max(20, quet(u, 1.7, *sg)[1]), YD, 34+50*(1-g), g*(1-E(u, te, te+.3)))
        a = E(u, tb, tb+.5)
        the_nen(d, 90, 1716, 900, 140, a)
        xt = lambda t: 130+820*(t-tb)/(D-tb)
        d.line('4f77a8', 4, (130, 1812), (950, 1812), a=a)
        q = [(xt(tb+(u-tb)*i/160), 1786-.30*tt(tb+(u-tb)*i/160, *sg)[0]) for i in range(161)] if u > tb else []
        if len(q) > 2:
            d.line(SON, 5, *q, a=a)
        for i in range(0, 12):
            t = tb+i*Tr
            if t <= u and t < D:
                g = E(u, t, t+.2)
                d.line('ffe08a', 6, (xt(t), 1812-20*g), (xt(t), 1812+20*g), a=a)
                if t > te:
                    # nhát đẩy khớp nhịp
                    pass
        f = E(u, te, te+.4)
        if f > 0:
            v = math.cos(W1*(u-tb)+math.pi)
            for s_ in (-1, 1):
                mui(d, 540+s_*285, YB+20, s_*82, f*(.2+.8*max(0, s_*v)))
        che_tren(d)


# ── Khung 3 ──────────────────────────────────────────────────────────────────
def bieu_do(d, y, a, dich, cham=None, x=90, w=900, h=196):
    """Độ quét của mái theo nhịp đẩy. Đỉnh dời sang nhịp chậm khi thêm khối lượng."""
    if a <= 0:
        return
    the_nen(d, x, y, w, h, a)
    fx = lambda f: x+50+(w-100)*(f-.42)/(.82-.42)
    fy = lambda b: y+h-24-b*(h-52)/145
    F = [.42+.4*i/90 for i in range(91)]
    d.line('4f77a8', 3, (x+40, y+h-22), (x+w-40, y+h-22), a=a)
    d.line(KEM, 4, *[(fx(f), fy(bien(f, 'khong'))) for f in F], a=(.9-.5*dich)*a)
    if dich > 0:
        g = mix(F1, F2, dich)
        q = [(fx(f), fy(bien(f*F1/g, 'khong'))) for f in F]
        d.line('e6b13a', 6, *q, a=a)
    if cham:
        f, b = cham
        d.oval('0a1222', fx(f), fy(b), 14, a=a)
        d.oval(SON, fx(f), fy(b), 10, a=a)


def shot3(img, u, D):
    k = 3
    td, tk = T(k, 'Đẩy lại'), T(k, 'có vẻ')
    tn, tq = T(k, 'thử đổi'), T(k, 'Chấm đỏ')
    tc, tm = T(k, 'Thêm cân'), T(k, 'Mình vừa')
    tt_ = T(k, 'Thử tháo')
    sg = (td-.4, D+1, O4, (seg(td-.4, F1, 'cung'), seg(tn+.2, F2, 'cung')))
    # chạy sẵn cho tới khi mái ổn định rồi mới đổi nhịp
    sg = (-16., D+1, O4, (seg(-16., F1, 'cung'), seg(tn+.2, F2, 'cung')))
    st = tt(u, *sg)
    chay = E(u, td-.5, td+.5)
    st = tuple(v*chay for v in st)
    ph = lambda t: 2*math.pi*(F1*(min(t, tn+.2)+16)+F2*max(0, t-tn-.2))
    bat = 1-E(u, .2, 1.6)
    thao = lin(u, tt_-.1, D)
    with vector_layer(img) as d:
        nen(d)
        lo, hi = quet(u, 1.8, *sg)
        f = E(u, td, td+1.)
        ma_vet(d, 540, bien(F1, 'khong'), a=.95*f)
        vet(d, 540, lo, hi, a=E(u, td+.6, td+1.6)*chay)
        thap(d, st, qua='cung', thao=max(bat, thao))
        f = E(u, tc-.2, tc+.5)
        bang_nhip(d, u, ph, a=E(u, td, td+.5)*(1-f))
        fn = mix(F1, F2, E(u, tn+.2, tn+.9))
        bieu_do(d, 1696, f, E(u, tc+.4, tm+.9), (fn, max(abs(lo), abs(hi))))
        che_tren(d)


# ── Khung 4, 5 ───────────────────────────────────────────────────────────────
SG4 = (0., 12., (0., 88*W1, 0., 0.), (seg(0., on=False, mode='treo'),))


def phong(d, u, st, L=L0, ten=0., s=1.62, **kw):
    """Cận phòng đỉnh. Lực dây đặt đúng chỗ buộc và hướng về phía quả nặng."""
    with d.group(540, 1130, s=s, anchor=(540, 745)):
        r = thap(d, st, qua='treo', L=L, tam=True, **kw)
        lam, piv, bx, by = r
        if ten > 0:
            dx = bx-piv
            d.line('7df0d8', 3, (piv, YT+4), (piv, by), a=.55*ten)
            khoanh(d, piv, YT, 25, ten, 'ffe08a', 5)
            mui(d, piv, YT+2, dx*1.25, ten, w=12)
    return r


def shot4(img, u, D):
    k = 4
    tm, tk = T(k, 'Khi mái'), T(k, 'quả nặng chưa')
    td, tn = T(k, 'Dây treo'), T(k, 'Bây giờ')
    tq, tv = T(k, 'Quả nặng đang'), T(k, 'Mình vừa')
    # chậm dần tới lúc quả nặng tụt lại xa nhất
    v = moc(u, (tm-.1, 0.), (tk+.5, .22), (td+1., .36), (D, .43))
    st = tt(v, *SG4) if u > tm-.1 else (0., 0., 0.)
    lap = E(u, 0, 1.4)
    with vector_layer(img) as d:
        nen(d)
        z = mix(1.0, 1.62, E(u, 0, 1.6))
        with d.group(0, 0):
            r = phong(d, u, st, s=z, day=lap, ten=0)
        z_ = lambda x, y: (540+(x-540)*z, 1130+(y-745)*z)
        lam, piv, bx, by = r
        f = E(u, tm, tm+.5)*(1-E(u, tn-.2, tn+.4))
        mui(d, 205, 785, 190*E(u, tm, tm+.8), f, 'ff8a78', 18)
        # vị trí ban đầu của tâm quả nặng
        g = E(u, tm, tm+.4)
        x0, y0 = z_(540, YT+L0)
        for i in range(6):
            d.line(KEM, 4, (x0, y0+110+i*22), (x0, y0+122+i*22), a=.9*g*(1-E(u, tn, tn+.5)))
        px, py = z_(piv, YT)
        qx, qy = z_(bx, by)
        f = E(u, td-.1, td+.5)
        d.line('7df0d8', 4, (px, py+8), (px, qy), a=.7*f)
        khoanh(d, px, py, 44+4*math.sin(u*5), E(u, tn+.5, tn+1.2), 'ffe08a', 8)
        f = E(u, tq, tq+.7)
        mui(d, px, py, (qx-px)*1.7*f, f, w=20)
        che_tren(d)


def moc(u, *keys):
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


LN = 112.                          # dây ngắn


@lru_cache(None)
def _pha_day(keys, T0, T1):
    """Pha đu của quả nặng khi dây đổi chiều dài, nhịp tỉ lệ nghịch căn bậc hai chiều dài."""
    out, p = [], 0.
    n = int((T1-T0)*240)+2
    for i in range(n):
        out.append(p)
        L = moc(T0+i/240, *keys)
        p += W1*FT*math.sqrt(L0/L)/240
    return out


def shot5(img, u, D):
    k = 5
    ts, tt0 = T(k, 'Nếu nó'), T(k, 'Mình thử')
    tn, td = T(k, 'Dây ngắn'), T(k, 'Thả dây')
    tc, tb = T(k, 'Mình chỉnh'), T(k, 'Bây giờ')
    keys = ((tt0, L0), (tn, LN), (td+.1, LN), (td+1.4, 300.*.9), (tc+.2, 270.), (tc+1.6, L0))
    v = moc(u, (0., .43), (ts, 1.05), (tt0+.2, 1.28))
    sg = (tb-26., D+1, O4, (seg(tb-26., mode='treo', z2=.05),))
    L = moc(u, *keys)
    het = E(u, tb-.5, tb+.4)
    with vector_layer(img) as d:
        nen(d)
        if het < 1:
            if u < tt0:
                st = tt(v, *SG4)
            else:
                ph = _pha_day(keys, tt0, D+1)
                p = ph[int(min(len(ph)-1, (u-tt0)*240))]
                a0 = tt(1.28, *SG4)
                g = 1-E(u, tt0, tt0+.7)
                st = (a0[0]*g, a0[0]*g+(a0[1]-a0[0])*g+L*.42*math.sin(p)*(1-g), 0.)
            r = phong(d, u, st, L=L, ten=0)
            lam, piv, bx, by = r
            f = 1-E(u, tt0, tt0+.4)
            z_ = lambda x, y: (540+(x-540)*1.62, 1130+(y-745)*1.62)
            px, py = z_(piv, YT)
            qx, qy = z_(bx, by)
            khoanh(d, px, py, 44, f, 'ffe08a', 8)
            mui(d, px, py, (qx-px)*1.7, f, 'ff8a78' if qx > px else '7df0d8', w=20)
            a = E(u, tt0+.3, tt0+.9)*(1-het)
            if a > 0:
                # hai hàng vạch: mỗi vạch một lượt đi về
                the_nen(d, 90, 1660, 900, 190, a)
                ph = _pha_day(keys, tt0, D+1)
                for j, (c, y) in enumerate(((SON, 1712), ('ffd35c', 1798))):
                    d.oval(c, 134, y, 15, a=a)
                    d.line('4f77a8', 3, (176, y), (950, y), a=.7*a)
                    for i in range(240):
                        t = u-4.6*i/240
                        if t < tt0+.3:
                            break
                        if j == 0:
                            q0, q1 = W1*(t-1/52), W1*t
                        else:
                            g = lambda z: ph[int(max(0, min(len(ph)-1, (z-tt0)*240)))]
                            q0, q1 = g(t-4.6/240), g(t)
                        if j == 0:
                            q0 = W1*(t-4.6/240)
                        if int(q0/(2*math.pi)) != int(q1/(2*math.pi)):
                            x = 950-774*i/240
                            d.line(c, 9, (x, y-24), (x, y+24), a=a)
        if het > 0:
            with hop(d, 0, 1920*(1-het), 1080, 1930):
                nen(d)
                st = tt(u, *sg)
                lam, piv, bx, by = thap(d, st, qua='treo', tam=True)
                khoanh(d, lam, YD, 34, 1., 'ffe08a', 6)
                khoanh(d, bx, by, 30, 1., 'ffe08a', 6)
                hai_vet(d, u, sg, 1.)
        che_tren(d)


def hai_vet(d, u, sg, a):
    """Đường đi của hai chấm theo thời gian."""
    if a <= 0:
        return
    the_nen(d, 90, 1690, 900, 170, a)
    n = 130
    P, Q = [], []
    for i in range(n+1):
        t = u-3.6*(1-i/n)
        s = tt(t, *sg)
        P.append((120+810*i/n, 1775-.55*s[0]))
        Q.append((120+810*i/n, 1775-.55*s[1]))
    d.line('4f77a8', 2.5, (116, 1775), (964, 1775), a=.7*a)
    d.line('ffffff', 5, *Q, a=.9*a)
    d.line(SON, 6, *P, a=a)
    d.oval('ffffff', *Q[-1], 10, a=a)
    d.oval(SON, *P[-1], 11, a=a)


# ── Khung 6 ──────────────────────────────────────────────────────────────────
def ong_dau(d, u, p, nong, a=1.):
    """Mặt cắt ống dầu. p: độ lệch của quả nặng so với sàn, dương là sang phải."""
    y, x0, x1, r = 1130, 150, 720, 132
    tp = 54
    px = 435+p-tp/2
    # sàn giữ ống
    d.shape(XTHEP, *rrect(40, 1390, 760, 46, 10), a=a)
    for x in (230, 640):
        d.shape('0a1222', (x-52, 1394), (x-34, y+r), (x+34, y+r), (x+52, 1394), a=a)
        d.shape(XTHEP, (x-46, 1392), (x-29, y+r), (x+29, y+r), (x+46, 1392), a=a)
    d.shape('050a16', *rrect(x0-30, y-r-30, x1-x0+60, 2*r+60, 26), a=a)
    d.shape(BAC, *rrect(x0-24, y-r-24, x1-x0+48, 2*r+48, 22), a=a)
    d.shape('ff7a30', *rrect(x0-24, y-r-24, x1-x0+48, 2*r+48, 22), a=.55*nong*a)
    d.rect('c98a24/a4651a/7c4712', x0, y-r, x1-x0, 2*r, a=a)
    d.rect('ff6a2a', x0, y-r, x1-x0, 2*r, a=.30*nong*a)
    # cần đẩy
    d.rect('0a1222', px+tp/2, y-21, 930+p-px-tp/2, 42, a=a)
    d.rect(BAC, px+tp/2, y-17, 930+p-px-tp/2, 34, a=a)
    gap = 36
    d.shape('050a16', *rrect(px-3, y-r+gap-3, tp+6, 2*(r-gap)+6, 9), a=a)
    d.shape(XTHEP, *rrect(px, y-r+gap, tp, 2*(r-gap), 7), a=a)
    # hạt dầu đứng yên theo ống, pít tông quét qua nên chúng phải lách qua khe
    R_ = np.random.RandomState(3)
    W = x1-x0-tp
    v = px-x0
    for i in range(150):
        s = R_.uniform(.01, .99)*W
        yy = R_.uniform(-1, 1)*(r-12)
        e = s-v
        b = 46
        if abs(e) < b:
            q = (e+b)/(2*b)
            xx = px-b*(1-min(1, q*3.2))-(0) if q < .31 else (px+tp+b*(q-.69)*3.2 if q > .69 else px+tp*(q-.31)/.38)
            m = 1-max(0, abs(q-.5)-.19)/.31
            sg = 1 if yy > 0 else -1
            yy = mix(yy, sg*(r-gap/2-1+R_.uniform(-4, 4)), E(m, 0, 1))
            c, w = 'fff0b0', 5.
        else:
            xx = x0+s if e < 0 else x0+s+tp
            c, w = 'ffd27a', 3.8
        if x0+5 < xx < x1-5:
            d.oval(c, xx, y+yy, w, a=(.95 if c == 'fff0b0' else .6)*a)
    # quả nặng ở đầu cần
    cau(d, 1010+p, y, 150, a=a)
    for i in range(5):
        x = 210+i*112
        f = nong*(.5+.5*math.sin(u*2.6+i*1.9))
        for m in range(1):
            q = [(x+11*math.sin(j*.9-u*5+i), y-r-44-j*13) for j in range(9)]
            d.line('ff9a4a', 7, *q, a=.75*f*a)


def shot6(img, u, D):
    k = 6
    tq, tm = T(k, 'còn quả nặng'), T(k, 'Mình tận')
    tn, tl = T(k, 'Nối giữa'), T(k, 'Mỗi lần')
    td, tc = T(k, 'Dầu cản'), T(k, 'biến một')
    sg = (-26., D+1, O4, (seg(-26., mode='treo', z2=.05), seg(tn+1., mode='treo', z2=.168)))
    st = tt(u, *sg)
    can = E(u, tl-.35, tl+.5)
    z = mix(1., 1.35, E(u, tm, tn+.4))
    nong = E(u, td+.3, D)
    with vector_layer(img) as d:
        nen(d)
        if can < 1:
            with d.group(540, mix(745, 1060, E(u, tm, tn+.4)), s=z*(1+.5*can), anchor=(540, 745)):
                lo, hi = quet(u, 1.7, *sg)
                f = 1-E(u, tm-.3, tm+.4)
                ma_vet(d, 540, bien(F1, 'khong'), a=f)
                vet(d, 540, lo, hi, a=f)
                dau = E(u, tn, tn+.9)
                lam, piv, bx, by = thap(d, st, qua='treo', dau=dau)
                # khoảng xê dịch của quả nặng so với sàn
                f = fade(u, tq, tn+.2, .4)
                if f > 0:
                    x0 = 540+lech(YS, st)
                    d.line(KEM, 4, (x0, YS-24), (x0, YS-8), a=f)
                    mui(d, x0, YS-22, (bx-x0), f, 'ffe08a', 10)
        if can > 0:
            with hop(d, 0, 1920*(1-can)*.5, 1080, 1920*can):
                nen(d)
                d.oval('3f6da8', 540, 1130, 620, 460, a=.35, k=3)
                ong_dau(d, u, 1.35*(st[1]-lech(YS, st)), nong)
        che_tren(d)


# ── Khung 7 ──────────────────────────────────────────────────────────────────
F_KHAC = .47


def shot7(img, u, D):
    k = 7
    tc, to = T(k, 'Cùng một'), T(k, 'chờ cho')
    ts, tn = T(k, 'so hai'), T(k, 'Ở nhịp')
    td, tt_ = T(k, 'Đổi sang'), T(k, 'Thế ngoài')
    doi = E(u, td-.1, td+.8)
    S = .5
    with vector_layer(img) as d:
        nen(d)
        for lop in (0, 1):
            f = F1 if lop == 0 else F_KHAC
            if (lop == 0 and doi >= 1) or (lop == 1 and doi <= 0):
                continue
            t0 = -7. if lop == 0 else td-50.
            ctx = hop(d, 1080*(1-doi), 0, 1080, 1930) if lop else d.group(0, 0)
            with ctx:
                if lop:
                    nen(d)
                xb = AD*math.sin(2*math.pi*f*(u-t0))
                # một mặt bàn rung chung cho cả ba tháp
                Y = 1240
                d.shape('050a16', *rrect(26+xb*S, Y+8, 1040, 48, 12), a=.6)
                d.shape(BAC, *rrect(20+xb*S, Y, 1040, 40, 10))
                for x in (130, 950):
                    d.shape(XTHEP, (x-34+xb*S, Y+40), (x+34+xb*S, Y+40), (x+44, 1652), (x-44, 1652), a=.55)
                for i, mode in enumerate(('khong', 'cung', 'treo')):
                    X = 190+350*i
                    sg = (t0, D+1, O4, (seg(t0, f, mode, z2=.168),))
                    st = tt(u, *sg)
                    K = 1.
                    with d.group(X, Y, s=S, anchor=(540, YB)):
                        o = tuple(v*K for v in st)
                        lo, hi = quet(u, 1.7 if lop == 0 else 2.2, *sg)
                        a = E(u, ts-.6, ts+.2) if lop == 0 else 1.
                        thap(d, o, qua=None if mode == 'khong' else mode, dau=1. if mode == 'treo' else 0., mam=False)
                        vet(d, 540, lo*K, hi*K, YD, a)
                    # thước so ở hàng dưới, cùng một thang
                    if a > 0:
                        the_nen(d, X-165, 1345, 330, 130, a)
                        q = 1.08
                        d.line('4f77a8', 3, (X, 1368), (X, 1452), a=a)
                        d.line(SON, 22, (X+lo*q, 1410), (X+hi*q, 1410), a=.6*a)
                        for x in (lo, hi):
                            d.line(SON, 7, (X+x*q, 1380), (X+x*q, 1440), a=a)
                    if mode == 'treo' and lop == 0:
                        h = fade(u, tn+.3, td, .35)
                        q_ = rrect(X-169, 1341, 338, 138, 24)
                        d.line('ffe08a', 6, *q_, q_[0], a=h)
                bang_nhip(d, u, lambda t: 2*math.pi*f*(t-t0), y=1585, a=E(u, tc-.2, tc+.4), x=30, w=1020, h=140)
        che_tren(d)


# ── Khung 8 ──────────────────────────────────────────────────────────────────
def _taipei(d):
    """Dáng tháp nhiều đốt xòe, chân ở (0, 0), cao khoảng 1100."""
    g, g2 = '3f9fae/1f6474/0d3444', '8fe0e0'
    d.shape('030814', (-150, 0), (150, 0), (96, -250), (-96, -250))
    d.shape(g, (-145, 0), (145, 0), (92, -250), (-92, -250), k=1)
    for i in range(12):
        y = -14-i*20
        w = 143-53*(-y/250)
        d.line(g2, 2, (-w, y), (w, y), a=.35)
    for j in range(8):
        y = -250-j*76
        a, b = 82, 104
        d.shape('030814', (-a-3, y), (a+3, y), (b+4, y-74), (-b-4, y-74))
        d.shape(g, (-a, y), (a, y), (b, y-70), (-b, y-70), k=1)
        d.shape('d8b25a', *rrect(-b-5, y-76, 2*b+10, 8, 3))
        for i in range(1, 7):
            yy = y-i*10
            w = a+(b-a)*i/7
            d.line(g2, 1.6, (-w, yy), (w, yy), a=.4)
        for i in range(-3, 4):
            d.line('0d3444', 2, (i*24, y), (i*29, y-70), a=.7)
        for i in range(5):
            if (i*3+j*5) % 4 != 1:
                d.rect('ffd98a', -70+i*31, y-48+(i*7+j*3) % 3*12, 13, 7, a=.75)
    y = -250-8*76
    d.shape(g, (-62, y), (62, y), (50, y-62), (-50, y-62), k=1)
    d.shape(g, (-38, y-62), (38, y-62), (30, y-110), (-30, y-110), k=1)
    d.shape(BAC, (-9, y-110), (9, y-110), (3, y-260), (-3, y-260), k=1)


def nguoi(d, x, y, c, s=1., a=1., q=0.):
    with d.group(x, y, s=s):
        d.shape('050a16', *rrect(-25, -86, 50, 92, 18), a=.5*a)
        d.shape(c, *rrect(-22, -84, 44, 88, 17), a=a)
        d.oval('f0ae84', 0, -106, 19, a=a)
        d.shape('22160f', *arc(0, -108, 20, 3.3+q, 6.1+q), a=a)


def gio(d, u, a=1.):
    for i in range(16):
        v = (u*620+i*263) % 1500-260
        y = 520+(i*97) % 1050
        d.line('cfe6ff', 4, (v, y), (v+150, y-5+8*math.sin(i)), a=.38*a)


def shot8(img, u, D):
    k = 8
    tt_, ts = T(k, 'treo hẳn'), T(k, 'Bên dưới')
    tg, tk = T(k, 'Hôm nào'), T(k, 'khách tham')
    td, te = T(k, 'Điều thú'), T(k, 'để những')
    a0, a1 = tt_-.1, ts-.05
    sg = (-26., D+1, O4, (seg(-26., mode='treo', z2=.168),))
    st = tt(u, *sg)
    with vector_layer(img) as d:
        if u < a0+.35 or u > te+.9:
            nen(d)
            z = mix(1.05, 1., E(u, 0, a0)) if u < a0+.4 else mix(1.05, .98, E(u, te+.9, D))
            b = E(u, te+.9, te+1.4)
            if u > te:
                gio(d, u, .6*b)
            with d.group(540, 1650, s=z*.98):
                stamp(d, _taipei, 0, 0)
                f = E(u, 1.4, 2.2) if u < te else 1.
                y = -250-7*76-44
                sw = 17*math.sin(2*math.pi*.5*u) if u > te else 0.
                d.oval('ffd35c', 0, y, 70, a=.5*f, k=3)
                d.line('fff0c0', 2.5, (-3, y-34), (sw, y), a=f)
                d.oval('2a1a05', sw, y, 21, a=f)
                d.oval(VANG, sw, y, 18, k=2, a=f)
                khoanh(d, 0, y, 50+3*math.sin(u*4), f, 'ffe08a', 5)
        if a1-.05 < u < te+1.1:
            het = E(u, te+.7, te+1.1)
            manh = moc(u, (a1, .15), (tg, .2), (tk+.6, 1.))
            with (hop(d, 0, 1920*het, 1080, 1920*(1-het)) if het > 0 else d.group(0, 0)):
                nen(d)
                sk = 540+st[0]*.18*manh
                bx = 540+manh*1.0*(st[1]-st[0])*.95+(sk-540)
                gio(d, u, E(u, tg-.2, tg+.5)*.8)
                # phòng nhiều tầng nhìn ngang
                d.shape('0d1f3d/132c52/0c1b36', (sk-500, 1500), (sk+500, 1500), (sk+500, 480), (sk-500, 480), a=.9)
                for i in range(7):
                    d.rect('24507f', sk-440+i*146-26, 520, 52, 560, a=.28)
                gio(d, u, E(u, tg-.2, tg+.5)*.35)
                for y in (1290,):
                    for s in (-1, 1):
                        d.shape(XTHEP, *rrect(sk+(110 if s > 0 else 0)+s*390-55*(1+s)+(-110 if s < 0 else 0), y, 220, 30, 6))
                d.shape(XTHEP, *rrect(sk-500, 1500, 1000, 44, 8))
                by = 1070
                for s in (-1, 1):
                    for q in (70, 130):
                        d.line('050a16', 17, (sk+s*q*1.3, 480), (bx+s*q, by-120+q*.5))
                        d.line('d9a842', 11, (sk+s*q*1.3, 480), (bx+s*q, by-120+q*.5))
                        d.line('fff0b8', 3, (sk+s*q*1.3-3, 480), (bx+s*q-3, by-120+q*.5), a=.8)
                g = E(u, ts, ts+.6)
                for s in (-1, 1):
                    for q, w in ((330, 95), (190, 45)):
                        giam_chan(d, (sk+s*q, 1484), (bx+s*w, by+178), 1., 0., 1.5)
                cau(d, bx, by, 208)
                f = fade(u, ts+.1, tg, .3)
                for s in (-1, 1):
                    khoanh(d, sk+s*262, 1410, 84+4*math.sin(u*5), f, 'ffe08a', 7)
                f = E(u, tk-.3, tk+.4)
                for x, c, s in ((-440, 'e8785a', 1.), (-370, '6fc3a0', .92), (372, 'e9c46a', .95), (446, '8f9bea', 1.)):
                    nguoi(d, sk+x, 1288, c, s*1.05, f)
                f = E(u, tk, tk+.5)
                for s in (-1, 1):
                    d.line('cfe6ff', 5, (sk+s*300, 1226), (sk+s*500, 1226), a=.85)
                    for i in range(5):
                        d.line('cfe6ff', 3, (sk+s*(300+i*50), 1226), (sk+s*(300+i*50), 1290), a=.7)
                f = E(u, td, td+.5)
                mui(d, 540, 1395, (bx-540)*1.3, f, 'ffe08a', 13)
        che_tren(d)
    if a0 <= u < a1+.3:
        from core.tu_lieu import anh
        anh(img, GOC/'assets/taipei_101_2010.jpg', u, a0, a1+.25, credit='Armand du Plessis · Wikimedia Commons · CC BY 3.0', focus=(.46, .5), zoom=(1.0, 1.08))
        with vector_layer(img) as d:
            che_tren(d, .84*E(u, a0, a0+.3)*(1-E(u, a1, a1+.25)))
