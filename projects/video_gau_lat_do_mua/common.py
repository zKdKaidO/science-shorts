"""Máy đo mưa gàu lật. Góc dương: gàu vàng ở trên và đang hứng. Mặt nước luôn nằm ngang."""
from .ve import *
from math import exp, sqrt

KEM_ = 'e9edf5/a9b2c3/5c6577'
THAN = '7d8796/424957/20242e'
VANG = 'ffe48f/f4b423/a4650a'
XANH = '9aefc0/2bb073/0d5c3c'
NUOC = 'd6f4ff/6cc0e8/2c7db4'
HO = 'ffb23e'
TX, TY = 540, 1160                # trục quay
A = .38                           # góc dừng hai bên
L, HN, HV = 200, 28, 140          # dài sàn gàu, độ dốc sàn, cao vách giữa
VOI = 905                         # miệng vòi
MIENG = 610                       # miệng phễu
DAT = 1560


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


# ── Trời, đất, mưa ───────────────────────────────────────────────────────────
def _dem(d):
    d.rect('12142a/232747/454a72', 0, 0, 1080, 1920)


def _sang(d):
    d.rect('2b2f52/75709a/f0b69a', 0, 0, 1080, 1700)
    d.oval('ffe0b0', 860, 1330, 620, 380, a=.55, k=3)
    d.oval('ffd9a0', 860, 1380, 230, 200, a=.6, k=3)


def _dat(d):
    r = np.random.default_rng(3)
    d.shape('2a3350', (0, 1470), (200, 1420, 430, 1470), (700, 1425, 900, 1440), (1080, 1410), (1080, 1600), (0, 1600), a=.75)
    d.rect('3f6b4e/28493a/14251f', 0, DAT, 1080, 400)
    for i in range(150):
        x, h = r.uniform(-10, 1090), r.uniform(14, 46)
        y = DAT+r.uniform(0, 14)
        d.shape('5d9467' if i % 3 else '3c6b4c', (x-4, y), (x+r.uniform(-9, 9), y-h), (x+4, y))
    d.rect('6a4a35/3f2b22/241812', 0, 1640, 1080, 300)
    for i in range(70):
        d.oval('8a674b' if i % 2 else '2b1c15', r.uniform(0, 1080), r.uniform(1660, 1910), r.uniform(3, 11), r.uniform(2, 7), a=.6)
    d.line('86b878', 3, (0, DAT+2), (1080, DAT+2), a=.35)


def troi(d, sang):
    stamp(d, _dem, 0, 0)
    stamp(d, _sang, 0, 0, a=sang)
    stamp(d, _dat, 0, 0)
    if sang < 1:
        d.rect('0b0d20', 0, DAT-30, 1080, 400, a=.38*(1-sang))


_R = np.random.default_rng(9).uniform(0, 1, (260, 4))


def mua(d, u, a, y1=DAT, n=170, x0=-40, x1=1120):
    """Vệt mưa. Chỉ vẽ tới y1."""
    if a <= 0:
        return
    r = _R[:n]
    v = 1500+500*r[:, 2]
    H = y1+160
    y = (r[:, 1]*H+u*v) % H-100
    x = x0+(x1-x0)*r[:, 0]-.06*y
    dl = 38+46*r[:, 2]
    w = 1.4+1.7*r[:, 3]
    k = y < y1
    x, y, dl, w = x[k], np.minimum(y, y1)[k], dl[k], w[k]
    p = np.stack([np.stack([x-w, y], 1), np.stack([x+w, y], 1), np.stack([x+.06*dl, y-dl], 1)], 1)
    d.paint(p.reshape(-1, 2), 'cfe6ff', .55*a)


def toe(d, u, a, y=DAT):
    if a <= 0:
        return
    for i in range(16):
        f = (u*2.3+_R[i, 0]*7) % 1
        k = int(u*2.3+_R[i, 0]*7)
        x = 1080*((_R[i, 1]+k*.383) % 1)
        d.oval('dff1ff', x, y+4+10*_R[i, 2], 6+20*f, 1.5+4*f, a=.5*a*(1-f))


def giot(d, x, y, r=11, a=1., dai=1.):
    if a <= 0:
        return
    q = path([(x, y-r*2.1*dai), (x+r*.9, y-r*.6, x+r, y-r*.2, x+r, y+r*.1), (x+r, y+r*.75, x+r*.55, y+r, x, y+r), (x-r*.55, y+r, x-r, y+r*.75, x-r, y+r*.1), (x-r, y-r*.2, x-r*.9, y-r*.6, x, y-r*2.1*dai)])
    d.shape('1f5f92', *q, a=a)
    with d.group(x, y, s=.84, anchor=(x, y)):
        d.shape('e6f8ff/86cdf0/3a90c6', *q, a=a)
    d.oval('ffffff', x-r*.32, y-r*.1, r*.2, r*.34, a=.95*a)


def nho(d, u, y1, a=1., nhip=3.2, x=TX, y0=VOI+6):
    """Giọt rơi từ vòi, nhanh dần."""
    for i in range(2):
        f = (u*nhip+i*.5) % 1
        giot(d, x, y0+(y1-y0)*f*f, 8, a*E(f, 0, .12), 1+.5*f)


# ── Phễu và vỏ máy ───────────────────────────────────────────────────────────
def _pheu(d):
    for s in (-1, 1):
        with d.group(TX, 0, s=s, sy=1):
            d.shape('0b0d16', (296, MIENG-6), (318, MIENG-6), (318, MIENG+62), (30, 868), (30, VOI+4), (12, VOI+4), (12, 850), (296, MIENG+44), a=.55)
            d.shape(KEM_, (298, MIENG), (314, MIENG), (314, MIENG+58), (26, 866), (26, VOI), (14, VOI), (14, 852), (298, MIENG+46))
            d.line('ffffff', 3, (300, MIENG+3), (300, MIENG+44), a=.8)
            d.line('ffffff', 3, (296, MIENG+48), (16, 852), a=.55)


def _vo_sau(d):
    d.shape('0a0c15', *rrect(TX-334, MIENG+30, 668, DAT-MIENG-20, 26), a=.6)
    d.shape('30364a/232838/171a26', *rrect(TX-314, MIENG+40, 628, DAT-MIENG-46, 14))
    d.rect('49526a', TX-296, MIENG+60, 592, 4, a=.4)


def _vo_truoc(d):
    for s in (-1, 1):
        with d.group(TX, 0, s=s, sy=1):
            d.shape(THAN, (298, MIENG+20), (326, MIENG+20), (326, DAT), (298, DAT))
            d.line('aab4c6', 3, (322, MIENG+24), (322, DAT-4), a=.6)
    # đáy có hai lỗ xả
    for a, b in ((-326, -232), (-150, 150), (232, 326)):
        d.shape(THAN, *rrect(TX+a, DAT-44, b-a, 44, 5))
        d.line('aab4c6', 3, (TX+a+4, DAT-41), (TX+b-4, DAT-41), a=.6)


def _vo_kin(d):
    d.shape('0a0c15', *rrect(TX-334, MIENG-8, 668, DAT-MIENG+14, 22), a=.5)
    d.shape('98a2b4/5a6374/2b303d', *rrect(TX-326, MIENG+16, 652, DAT-MIENG-16, 16), k=1)
    d.shape(KEM_, *rrect(TX-332, MIENG-4, 664, 48, 12), k=1)
    d.rect('ffffff', TX-250, MIENG+60, 26, DAT-MIENG-90, a=.16)
    d.line('1b1f2a', 5, (TX-326, 1010), (TX+326, 1010), a=.7)
    for x in (-270, 270):
        d.oval('1b1f2a', TX+x, 1052, 12)
        d.oval(KEM_, TX+x, 1050, 9)


def gia_do(d, a=1.):
    d.shape('0b0d16', (TX-44, DAT-40), (TX+44, DAT-40), (TX+15, TY-6), (TX-15, TY-6), a=.6*a)
    d.shape('5a6374/353c4b/1c202b', (TX-40, DAT-42), (TX+40, DAT-42), (TX+13, TY), (TX-13, TY), a=a)
    for s in (-1, 1):
        x = TX+s*182
        d.shape('4a5262/2b303c', *rrect(x-9, TY+62, 18, DAT-TY-104, 4), a=a)
        d.shape(KEM_, *rrect(x-13, TY+54, 26, 12, 5), a=a)


# ── Gàu ──────────────────────────────────────────────────────────────────────
def _xoay(p, th):
    return p[0]*cos(th)-p[1]*sin(th), p[0]*sin(th)+p[1]*cos(th)


def mep(s, th):
    x, y = _xoay((-s*L, -HN), th)
    return TX+x, TY+y


def _nua(d, mau, s):
    """Nửa gàu trong tọa độ gắn với đòn, s=1 là bên trái."""
    with d.group(s=s, sy=1):
        d.shape('0b0d16', (4, 10), (-L-8, -HN+12), (-L-8, -HN-30), (-10, -HV-8), (4, -HV-8), a=.5)
        d.shape(mau, (0, 0), (-L, -HN), (-L, -HN-24), (-16, -HV), (0, -HV), a=1)
        d.shape('10131f', (-7, -9), (-L+4, -HN-6), (-L+4, -HN-20), (-20, -HV+10), (-7, -HV+10), a=.42)


def _nua_truoc(d, mau, s):
    with d.group(s=s, sy=1):
        c = mau.split('/')
        d.line(c[2], 15, (0, 3), (-L-2, -HN+3))
        d.line(c[1], 10, (0, 1), (-L-2, -HN+1))
        d.line(c[0], 3, (-6, -2), (-L, -HN-3))
        d.line(c[2], 7, (-L, -HN-22), (-14, -HV+2))
        d.line(c[0], 4, (-L, -HN-23), (-14, -HV+1))


def _nuoc_gau(d, s, th, v):
    if v <= .003:
        return
    f = _xoay((-s*L, -HN), th)
    g = _xoay((0, -HV), th)
    h = 88*sqrt(min(1.1, v))
    n = hypot(*f)
    dy = -f[1]/n
    if dy > .02:
        k = min(1., h/dy/n)
    else:
        k = 1.
        h *= .5
    q = min(1., h/max(20., -g[1]))
    pf = (f[0]*k, f[1]*k)
    pg = (g[0]*q, g[1]*q)
    with d.group(TX, TY):
        if dy > .02:
            d.shape(NUOC, (0, 0), pf, (pf[0], min(pf[1], pg[1]) if k < 1 else pf[1]), pg, a=.92)
            d.line('f4fcff', 4, pf, pg, a=.9)
        else:
            d.shape(NUOC, (0, 0), pf, (pf[0]-s*4, pf[1]-34*v), (pg[0], pg[1]*.8), a=.92)


def gau(d, th, vv, vx, nc=0., hai=1., doi=0., vang=1.):
    """vv, vx: phần đầy của gàu vàng và gàu xanh."""
    if nc > 0:
        with d.group(TX, TY, r=th):
            d.shape('0b0d16', *rrect(-13, 0, 26, 92, 5), a=.7*nc)
            d.rect(THAN, -9, 0, 18, 88, a=nc, k=1)
            d.shape('2a0a0a', *rrect(-27, 78, 54, 34, 6), a=nc)
            d.rect('ff9a86/dd3f34/8c1a18', -24, 81, 26, 28, a=nc)
            d.rect('f6f8fb/b9c3cf', 2, 81, 22, 28, a=nc)
    with d.group(TX, TY, r=th):
        if doi > 0:
            d.line('0b0d16', 16, (0, 0), (104, -14), a=.7*doi)
            d.line('8b95a6', 10, (0, 0), (104, -14), a=doi)
            d.shape(THAN, *rrect(80, -40, 52, 46, 8), a=doi)
        if hai > 0:
            stamp(d, _nua, 90*(1-hai), 0, a=hai, args=(XANH, -1))
        stamp(d, _nua, 0, 0, a=vang, args=(VANG, 1))
    _nuoc_gau(d, 1, th, vv)
    _nuoc_gau(d, -1, th, vx)
    with d.group(TX, TY, r=th):
        if hai > 0:
            stamp(d, _nua_truoc, 90*(1-hai), 0, a=hai, args=(XANH, -1))
        stamp(d, _nua_truoc, 0, 0, a=vang, args=(VANG, 1))
        d.line('20242e', 12, (0, 6), (0, -HV-6), a=vang)
        d.line('c7cfdd', 6, (0, 6), (0, -HV-6), a=vang)
        d.oval('10131b', 0, 0, 21, a=vang)
        d.oval(KEM_, 0, 0, 17, k=2, a=vang)
        d.oval('20242e', 0, 0, 6, a=vang)


def dong_do(d, s, th, t, a=1.):
    """Dòng nước trượt khỏi mép gàu, t giây sau khi lật."""
    if not 0 < t < 1.25 or a <= 0:
        return
    x, y = mep(s, th)
    y1 = DAT-6
    dau = lin(t, 0, .34)
    duoi = lin(t, .55, 1.05)**1.5
    q = []
    for i in range(15):
        f = duoi+(dau-duoi)*i/14
        q.append((x-s*(8+34*f), y+(y1-y)*f*f))
    w = 26*(1-.75*E(t, .35, 1.1))
    d.line('2c7db4', w+5, *q, a=.8*a)
    d.line('a9defa', w, *q, a=a)
    d.line('f4fcff', w*.3, *[(p[0]-3, p[1]) for p in q], a=.9*a)


def xuong_dat(d, x, u, a):
    """Nước thấm vào đất dưới lỗ xả."""
    if a <= 0:
        return
    d.oval('1b120e', x, 1660, 120*a, 46*a, a=.6*a, k=3)
    for i in range(5):
        f = (u*.5+i*.2) % 1
        giot(d, x+(i-2)*22*f, DAT+10+150*f, 6, a*sin(pi*f))


def lat(u, tips, dau=1, dai=.34, t0=0., v0=0., cuoi=None):
    """Trạng thái đòn sau một chuỗi lật: góc, (đầy vàng, đầy xanh), lần đổ gần nhất."""
    k = sum(u >= t for t in tips)
    if k == 0:
        sg, th, tu, day = dau, dau*A, t0, v0
    else:
        tk = tips[k-1]
        sg = dau*(-1)**k
        s = (u-tk)/dai
        th = -sg*A*(1-2*s*s) if s < 1 else sg*A*(1-.12*exp(-5*(s-1))*abs(sin(6*(s-1))))
        tu, day = tk+dai*.6, 0.
    if k < len(tips):
        v = day+(1-day)*lin(u, tu, tips[k])
    else:
        v = cuoi(u) if cuoi else 0.
    vo = 0.
    if k:
        vo = 1-E(u, tips[k-1]+dai*.55, tips[k-1]+dai+.45)
    return th, ((v, vo) if sg > 0 else (vo, v)), ((-sg, u-tips[k-1]) if k else None), k


def may_do(d, u, tr, nc=0., hai=1., doi=0., giot_=1., nhip=3.2, trong=1., vo=1., vang=1., do_=1.):
    """Máy cắt đứng với trạng thái tr của lat()."""
    th, (vv, vx), do, _ = tr
    stamp(d, _vo_sau, 0, 0, a=vo)
    gia_do(d, trong)
    if do:
        dong_do(d, do[0], th, do[1]-.10, do_)
    gau(d, th, vv, vx, nc, hai, doi, vang)
    if giot_ > 0:
        s = 1 if th > 0 else -1
        nho(d, u, TY-30-50*(vv if s > 0 else vx), giot_, nhip)
    stamp(d, _pheu, 0, 0)
    stamp(d, _vo_truoc, 0, 0, a=vo)


# ── Bộ đếm ───────────────────────────────────────────────────────────────────
_SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd', ' ': ''}
_SP = dict(a=((8, 0), (42, 0)), b=((50, 8), (50, 42)), c=((50, 58), (50, 92)), d=((8, 100), (42, 100)), e=((0, 58), (0, 92)), f=((0, 8), (0, 42)), g=((8, 50), (42, 50)))


def so(d, chu, x, y, s=1., a=1., c=HO):
    """Dãy số bảy vạch, canh giữa ở (x, y)."""
    rong = sum(24 if k == ',' else 78 for k in chu)-28
    with d.group(x-rong*s/2, y-50*s, s=s):
        X = 0
        for k in chu:
            if k == ',':
                d.oval(c, X-7, 99, 9, a=a)
                d.line(c, 8, (X-3, 101), (X-14, 122), a=a)
                X += 24
                continue
            for n, (p, q) in _SP.items():
                on = n in _SEG[k]
                (x0, y0), (x1, y1) = p, q
                if on:
                    d.line(c, 24, (X+x0, y0), (X+x1, y1), a=.18*a)
                d.line(c if on else '3b2a14', 11, (X+x0, y0), (X+x1, y1), a=a if on else .55*a)
            X += 78


def hop_dem(d, x, y, chu, a=1., w=250, h=150, nhay=0., s=.8):
    if a <= 0:
        return
    d.shape('0a0c15', *rrect(x-w/2-4, y-h/2+6, w+12, h+8, 22), a=.55*a)
    d.shape(THAN, *rrect(x-w/2, y-h/2, w, h, 20), a=a)
    d.shape('0d0a07/1d140a', *rrect(x-w/2+16, y-h/2+16, w-32, h-32, 11), a=a)
    if nhay > 0:
        d.oval(HO, x, y, w*.62, h*.7, a=.45*nhay*a, k=3)
    so(d, chu, x, y, s, a)


def che_tren(d, c='171a33', m=.55):
    d.rect(c, 0, 0, 1080, 430, a=m)
    for i in range(12):
        d.rect(c, 0, 430+i*9, 1080, 9, a=m*(1-(i+.5)/12))


# ── Phễu, cốc và khay nhìn từ hơi cao ────────────────────────────────────────
def pheu3(d, x, y, rx, k, a=1., film=0.):
    """k: độ dẹt của miệng."""
    ry = rx*k
    y1 = y+rx*.86
    d.shape('0b0d16', *arc(x, y, rx+8, 0, pi, 30, ry+8), (x-20, y1+4), (x-20, y1+74), (x+20, y1+74), (x+20, y1+4), a=.45*a)
    d.oval('8c97ab', x, y, rx, ry, a=a)
    d.oval('2f3750/515c78', x, y+ry*.12, rx*.95, ry*.88, a=a)
    if film > 0:
        d.oval(NUOC, x, y+ry*.3, rx*.72, ry*.55, a=.7*film*a)
    d.shape('f1f4fa/a9b2c3/5c6577', *arc(x, y, rx, 0, pi, 40, ry), (x-15, y1), (x-15, y1+68), (x+15, y1+68), (x+15, y1), a=a, k=1)
    d.line('ffffff', 4, *arc(x, y, rx, .06, pi-.06, 40, ry), a=.85*a)
    d.line('ffffff', 5, (x-rx*.78, y+ry*.72+12), (x-15, y1-6), a=.35*a)


def coc(d, x, y, w, h, muc, a=1., vach=None, tran=0.):
    """Cốc thủy tinh, đáy ở y. muc: phần chiều cao có nước."""
    q = [(x-w/2, y-h), (x-w/2+8, y), (x+w/2-8, y), (x+w/2, y-h)]
    d.shape('eaf6ff', *q, a=.16*a)
    if muc > 0:
        t = min(1., muc)
        k = 8*(1-t)
        d.shape(NUOC, (x-w/2+k+5, y-h*t), (x-w/2+12, y-5), (x+w/2-12, y-5), (x+w/2-k-5, y-h*t), a=.9*a)
        d.oval('e8faff', x, y-h*t, w/2-k-5, 7, a=.9*a)
    d.line('f3f9ff', 6, *q, a=.95*a)
    d.line('ffffff', 5, (x-w/2+18, y-h+22), (x-w/2+22, y-30), a=.5*a)
    if vach is not None:
        yy = y-h*vach
        d.line('ff5a4a', 6, (x-w/2-16, yy), (x+w/2+16, yy), a=a)
    if tran > 0:
        for s in (-1, 1):
            d.line('9fd8f6', 10, (x+s*(w/2-6), y-h-4), (x+s*(w/2+9), y-h+16), (x+s*(w/2+3), y+4), a=.9*tran*a)


def khay(d, x, y, rx, k, t, a=1.):
    """Khay tròn đáy phẳng ở y, t: bề dày lớp nước."""
    ry, h = rx*k, 78
    d.shape('eaf6ff', *arc(x, y, rx+5, 0, pi, 36, ry+3), (x-rx-5, y-h), (x+rx+5, y-h), a=.14*a)
    if t > 0:
        d.shape('8fd3f3/4a9fd0/2a72a6', *arc(x, y, rx, 0, pi, 36, ry), (x-rx, y-t), *arc(x, y-t, rx, pi, 0, 36, ry), a=.95*a)
        d.oval('d2f2ff', x, y-t, rx, ry, a=.95*a)
        d.line('ffffff', 3, *arc(x, y-t, rx, .1, pi-.1, 30, ry), a=.8*a)
    d.line('f3f9ff', 5, *arc(x, y, rx+5, 0, pi, 36, ry+3), a=.9*a)
    for s in (-1, 1):
        d.line('f3f9ff', 5, (x+s*(rx+5), y), (x+s*(rx+5), y-h), a=.9*a)
    d.line('f3f9ff', 4, *arc(x, y-h, rx+5, 0, tau, 50, ry+3), a=.75*a)


# ── Các khung ────────────────────────────────────────────────────────────────
def shot1(img, u, D):
    k = 1
    ts, tm = T(k, 'Sáng ra'), T(k, 'mở nắp')
    tc, tg = T(k, 'nước chảy'), T(k, 'máy vẫn')
    tt, tp, tk = T(k, 'Thử làm'), T(k, 'một cái phễu'), T(k, 'một cái cốc')
    sg = E(u, ts-.2, ts+1.6)
    mo = E(u, tm, tm+1.)
    doi = E(u, tt, tt+1.)
    z = 1+.05*E(u, 0, tm)
    n = int(12.4*5*E(u, -.8, ts+.2))/5
    with vector_layer(img) as d:
        with d.group(540, 1100, s=z, anchor=(540, 1100)):
            troi(d, sg)
            mua(d, u, 1-E(u, ts-.5, ts+.8))
            toe(d, u, 1-E(u, ts-.5, ts+.6))
            a = 1-doi
            if a > 0:
                with d.group(0, 40*doi):
                    stamp(d, _vo_sau, 0, 0, a=mo*a)
                    if mo > 0:
                        # trong máy gần như trống, vài giọt cuối xuống lỗ xả
                        for i, x in enumerate((TX-190, TX+190)):
                            f = (u*.8+.5*i) % 1
                            giot(d, x, 1180+330*f*f, 9, mo*a*E(f, 0, .15))
                            xuong_dat(d, x, u+i, a*E(u, tc-.2, tc+.6))
                            d.shape(NUOC, *arc(x, DAT-44, 44, pi, tau, 14, 9), a=.8*mo*a)
                    stamp(d, _pheu, 0, 0, a=mo*a)
                    stamp(d, _vo_truoc, 0, 0, a=mo*a)
                    # nắp trước trượt sang trái rồi khuất
                    if mo < 1:
                        with d.group(-760*mo, 0):
                            stamp(d, _vo_kin, 0, 0, a=a)
                    if u < ts+.4:
                        toe(d, u*1.3, .7, MIENG-2)
                p = E(u, tg, tg+.4)
                hop_dem(d, 540, 1108+30*mo, f'{n:.1f}'.replace('.', ','), a, 330, 170, p*(.6+.4*sin(u*6)), 1.0)
            pheu3(d, 540, 760-380*(1-E(u, tp-.5, tp+.35)), 230, .24, E(u, tp-.5, tp))
            coc(d, 540, DAT-6, 190, 230, 0, E(u, tk-.2, tk+.4))
        che_tren(d)


def shot2(img, u, D):
    k = 2
    td, tr = T(k, 'hai cái phễu'), T(k, 'Phễu có')
    th, tb = T(k, 'gấp đôi nước'), T(k, 'Bây giờ')
    tn, tl = T(k, 'Nhìn ngang'), T(k, 'Hai lớp')
    k_ = mix(.24, .02, E(u, tn-.3, tn+.9))
    v = E(u, tr, th+.5)
    do = E(u, tb+.5, tn-.7)
    with vector_layer(img) as d:
        troi(d, .30)
        mua(d, u, 1-E(u, tb-.2, tb+.8), 1500)
        d.shape('5a3f2d/3a271c', *rrect(40, 1560, 1000, 60, 12))
        d.line('b58a63', 4, (52, 1564), (1028, 1564), a=.8)
        for i, (x, rx, he) in enumerate(((285, 150, 1), (755, 212, 2))):
            a = E(u, td-.6+.35*i, td+.1+.35*i) if u < 6 else 1.
            y = 640-160*(1-a)
            pheu3(d, x, y, rx, .24, a, film=1-E(u, tb, tb+1))
            y1 = y+rx*.86+68
            yc = 1215
            muc = .36*he*v*(1-do)
            coc(d, x, yc, 190, 210, muc, a)
            if muc < .36*he*v and do < 1:
                d.line('9fd8f6', 11, (x, yc), (x, 1545), a=.95*E(do, 0, .04)*(1-E(do, .93, 1)))
            if u < tb+.7:
                nho(d, u, yc-20-200*muc, a*(1-E(u, tb-.1, tb+.6)), 2.6+he*.8, x, y1)
            s = E(u, tr, tr+.5)*(1-E(u, tb, tb+.5))
            if s > 0:
                d.line(HO, 7, *arc(x, y, rx+16, 0, tau, 50, rx*.24+12), a=s*(.6+.4*sin(u*6)))
            ak = E(u, tb+.2, tb+.8)
            khay(d, x, 1552, rx, k_, 40*do, ak)
            # bề rộng khay bằng miệng phễu
            f = fade(u, T(k, 'rộng đúng'), tn+.2, .4)
            for s_ in (-1, 1):
                d.line(HO, 4, (x+s_*rx, y+20), (x+s_*rx, 1470), a=.8*f)
        f = E(u, tl, tl+.6)
        for i in range(34):
            if i/34 < f:
                d.line(HO, 5, (80+i*27, 1512), (94+i*27, 1512), a=.95)
        che_tren(d)


def shot3(img, u, D):
    k = 3
    tc, tv = T(k, 'Chỉnh sao'), T(k, 'tới vạch')
    tp, ts = T(k, 'phủ lên'), T(k, 'không phẩy')
    tr, tg = T(k, 'đến vạch'), T(k, 'Ghi một')
    tk, tt, ta = T(k, 'Khoan'), T(k, 'cốc bắt đầu'), T(k, 'Ai sẽ')
    muc = moc(u, (0, 0), (tc, .06), (tr, .62), (tk, .74), (tt+.4, 1.), (D, 1.))
    vach = E(u, tc, tc+.6)
    f = fade(u, tp, tr-.2, .45)
    lop = 34
    with vector_layer(img) as d:
        troi(d, .22)
        mua(d, u, .9, 1500)
        toe(d, u, .8)
        d.shape('5a3f2d/3a271c', *rrect(250, 1540, 580, 44, 10))
        pheu3(d, 540, 690, 230, .24, 1., film=1.)
        yv = 690+230*.86+68
        W, H, Y = 250, 330, 1538
        nho(d, u, Y-H*muc, 1., 3.4, 540, yv)
        coc(d, 540, Y, W, H, muc, 1., .62 if vach > 0 else None, E(u, tt-.1, tt+.5))
        if f > 0:
            # lớp nước cùng thể tích, phủ kín miệng phễu
            y = 690
            d.shape('b5e6fb/5fb3df/2f7fb4', *arc(540, y, 230, 0, pi, 40, 55), (310, y-lop), *arc(540, y-lop, 230, pi, 0, 40, 55), a=.92*f)
            d.oval('e2f8ff', 540, y-lop, 230, 55, a=.92*f)
            d.line(HO, 5, (800, y), (870, y), a=f)
            d.line(HO, 5, (800, y-lop), (870, y-lop), a=f)
            d.line(HO, 5, (850, y+34), (850, y+4), a=f)
            d.line(HO, 5, (850, y-lop-34), (850, y-lop-4), a=f)
            d.line('bfe9fb', 5, (700, 1330), (900, 1230, 930, 960, 800, 760), a=.7*f)
        # sổ đếm bằng bút
        a = E(u, tr-.4, tr+.2)
        d.shape('0b0d16', *rrect(806, 1236, 210, 260, 14), a=.4*a)
        d.shape('fff8e6/efe2c2', *rrect(800, 1226, 210, 260, 14), a=a)
        for i in range(5):
            d.line('b9c3d6', 2, (818, 1290+i*42), (992, 1290+i*42), a=a)
        g = E(u, tg, tg+.35)
        if g > 0:
            d.line('d64a38', 9, (846, 1270), (846-4*g, 1270+62*g))
        # nước tràn không được đếm
        if u > tt:
            for i in range(8):
                q = (u*1.1+i*.125) % 1
                s = -1 if i % 2 else 1
                x = 540+s*(W/2+4+60*q)
                y = Y-20+130*q-90*q*(1-q)
                giot(d, x, y, 9, E(u, tt, tt+.6)*sin(pi*q)**.5)
            d.oval(NUOC, 540, Y+34, 260*E(u, tt, D), 20*E(u, tt, D), a=.7)
        che_tren(d)
    nhan(img, '0,2 mm', 912, 600, 50, (255, 206, 120), f)


def shot4(img, u, D):
    k = 4
    tl, tb = T(k, 'lệch sang'), T(k, 'biến')
    td, tn = T(k, 'đủ nước'), T(k, 'sức nặng')
    tr, tx = T(k, 'cả gàu'), T(k, 'Nhưng')
    tg = T(k, 'cái giọt')
    bien = E(u, tb, tb+.9)
    v = moc(u, (0, .25), (tb+.9, .3), (td+.5, 1.))
    th0 = A*bien
    tlat = tr+.1
    if u < tlat:
        tr_ = (th0-.02*E(u, tn, tlat), (v*bien, 0), None, 0)
    else:
        q = lat(u, [tlat], 1, .5)
        tr_ = (q[0], (q[1][0], 0), q[2], 1)
    dung = E(u, tx-.2, tx+.6)
    z = mix(1.18, 1., E(u, tx-.6, tx+.9))
    with vector_layer(img) as d:
        troi(d, .22)
        mua(d, u if dung < 1 else tx+.6, (1-dung))
        with d.group(540, 1210, s=z, anchor=(540, 1180)):
            stamp(d, _vo_sau, 0, 0)
            gia_do(d, 1.)
            if tr_[2]:
                dong_do(d, 1, tr_[0], tr_[2][1]-.2)
                xuong_dat(d, TX-218, u, E(u, tlat+.6, tlat+1.1)*(1-E(u, tx, tx+1)))
            # cốc nằm trên trục rồi thành gàu
            if bien < 1:
                x = TX-86*E(u, tl, tl+.8)
                th = -.10*E(u, tl, tl+.8)*sin(u*5)*exp(-(u-tl)*.9) if u > tl else 0.
                with d.group(TX, TY, r=th, anchor=(TX, TY)):
                    d.line(THAN, 14, (TX-130, TY), (TX+130, TY), a=1-bien)
                    coc(d, x, TY-8, 150, 150, .5, 1-bien)
                    d.oval('10131b', TX, TY, 21, a=1-bien)
                    d.oval(KEM_, TX, TY, 17, k=2, a=1-bien)
            if bien > 0:
                gau(d, tr_[0], tr_[1][0], 0, hai=0., doi=bien, vang=bien)
            f = fade(u, tn-.1, tlat+.25, .25)
            if f > 0:
                x, y = TX-104, TY-6
                for c, g in (('10131b', 5), (HO, 0)):
                    d.shape(c, (x-9-g, y), (x+9+g, y), (x+9+g, y+66), (x+28+g*1.6, y+66), (x, y+106+g*1.6), (x-28-g*1.6, y+66), (x-9-g, y+66), a=f)
            if dung < 1:
                nho(d, u, TY-30-40*tr_[1][0] if u < tlat else DAT-50, (1-dung)*(1-E(u, tlat+.1, tlat+.3)), 3.2)
            stamp(d, _pheu, 0, 0)
            stamp(d, _vo_truoc, 0, 0)
            # giọt kế tiếp dừng ngay trên miệng phễu
            if u > tx-.4:
                y = mix(430, MIENG+18, E(u, tx-.4, tx+.5))
                p = 1+.06*sin(u*5)
                R = 58+6*sin(u*4)
                d.oval('bfe6ff', TX, y, 80, a=.45*E(u, tg, tg+.4), k=3)
                giot(d, TX, y, 21*p, E(u, tx-.4, tx))
                d.shape(HO, *ring(TX, y-8, R-3, R+3), a=E(u, tg, tg+.4))
        che_tren(d)


def shot5(img, u, D):
    k = 5
    tn, tb = T(k, 'giống hệt'), T(k, 'bập bênh')
    tv, tx = T(k, 'vừa cúi'), T(k, 'gàu xanh')
    tg, tl = T(k, 'Giọt ban'), T(k, 'lọt vào')
    td, tr = T(k, 'bên xanh đầy'), T(k, 'trở về')
    tc = T(k, 'Cứ thế')
    hai = E(u, .5, tn+.9)
    rung = .05*sin((u-tb)*7)*exp(-(u-tb)*2.2) if u > tb else 0.
    t1 = td+.75
    tips = [t1, tc+.35, tc+1.15, tc+1.9, tc+2.55, tc+3.15]
    tips = [t for t in tips if t < D-.4]
    if u < tl+.2:
        st = (-A+rung, (0, 0), None, 0)
    else:
        st = lat(u, tips, -1, .36, tl+.3, .04)
        v = st[1]
        if st[3] == 0:
            st = (-A, (0, .04+.96*E(u, tl+.3, t1)), None, 0)
    y0 = MIENG+18
    with vector_layer(img) as d:
        troi(d, .22)
        mua(d, u, E(u, tl+.2, tl+1.))
        toe(d, u, E(u, tl+.2, tl+1.)*.7)
        stamp(d, _vo_sau, 0, 0)
        gia_do(d)
        if st[2]:
            dong_do(d, st[2][0], st[0], st[2][1]-.1)
        for s in (1, -1):
            xuong_dat(d, TX-s*218, u, E(u, t1+.5, t1+1.2))
        gau(d, st[0], *st[1], hai=hai, doi=1-hai)
        if u < tg:
            pass
        # giọt ban nãy: rơi qua phễu, qua vòi, vào gàu xanh
        if u < tl+.35:
            f = lin(u, tg-.1, tl+.28)
            y = mix(y0, TY-24, f**1.8)
            x = TX+10*E(f, .8, 1)
            giot(d, x, y, mix(21, 13, E(f, .2, .6))*(1+.05*sin(u*5)*(f == 0)), 1.)
            if f == 0:
                d.oval('bfe6ff', TX, y0, 80, a=.4, k=3)
        else:
            q = u-tl-.3
            if q < .7:
                x, y = TX+40, TY-34
                d.line('eafaff', 4, *arc(x, y, 14+70*q, 0, tau, 30, 4+16*q), a=1-q/.7)
            nho(d, u, TY-50, E(u, tl+.6, tl+1.2), 3.6)
        stamp(d, _pheu, 0, 0)
        stamp(d, _vo_truoc, 0, 0)
        f = fade(u, tx-.1, tg+.5, .3)
        if f > 0:
            d.oval('7df0b0', TX+100, TY-90, 150, 110, a=.35*f, k=3)
        che_tren(d)


# Công tắc lưỡi gà: hai lá mảnh trong ống thủy tinh
GX, GY = TX, TY+158


def cong_tac(d, dong, a=1.):
    if a <= 0:
        return
    d.shape('0b0d16', *rrect(GX-128, GY-30, 256, 66, 30), a=.5*a)
    d.shape('dff2ff', *rrect(GX-122, GY-27, 244, 54, 27), a=.20*a)
    h = 9*(1-dong)
    d.line('0b0d16', 11, (GX-160, GY), (GX-60, GY), (GX+26, GY-h), a=.6*a)
    d.line('0b0d16', 11, (GX+160, GY+3), (GX+60, GY+3), (GX-26, GY+3+h), a=.6*a)
    d.line('ffe2a8/d8a24a'.split('/')[0], 7, (GX-160, GY-1), (GX-60, GY-1), (GX+26, GY-2-h), a=a)
    d.line('e0ac58', 7, (GX+160, GY+4), (GX+60, GY+4), (GX-26, GY+4+h), a=a)
    if dong > 0:
        d.oval(HO, GX, GY, 54, a=.8*dong*a, k=3)
        d.oval('fff6d8', GX, GY+1, 9, a=dong*a)
    d.line('f4fbff', 4, *rrect(GX-122, GY-27, 244, 54, 27), (GX+122-27, GY-27), a=.85*a)
    d.line('ffffff', 6, (GX-84, GY-17), (GX+60, GY-17), a=.35*a)


def dong_mach(th):
    return 1-E(abs(th), .07, .15)


def day_dien(d, a, xung=None, X=905, Y=1330):
    if a <= 0:
        return
    q = path([(GX+160, GY+4), (GX+230, GY+4, GX+250, GY+30, GX+300, GY+30), (X-80, Y)])
    d.line('0b0d16', 12, *q, a=.7*a)
    d.line('b9763a', 7, *q, a=a)
    if xung is not None and 0 < xung < 1:
        i = xung*(len(q)-1)
        j = min(len(q)-2, int(i))
        x = mix(q[j][0], q[j+1][0], i-j)
        y = mix(q[j][1], q[j+1][1], i-j)
        d.oval(HO, x, y, 40, a=.8, k=3)
        d.oval('fff6d8', x, y, 9)


def shot6(img, u, D):
    k = 6
    tm, tv = T(k, 'nam châm nhỏ'), T(k, 'vào tay đòn')
    tg, tc = T(k, 'Ngay giữa'), T(k, 'một công')
    tl, tx = T(k, 'Mỗi lượt'), T(k, 'hai lá chạm')
    tn = T(k, 'Mình nối')
    gan = E(u, tm-.6, tm+.6)*(1-E(u, tn-.3, tn+.7))
    z = mix(1., 1.85, gan)
    Y = mix(1180, 1235, gan)
    # đòn qua lại chậm khi nhìn gần, nam châm lướt qua giữa đúng lúc hai lá chạm
    def goc(u):
        if u < tg:
            return A
        g = A
        for t, w in ((tg+.2, 1.6), (tl+.2, 1.1), (T(k, 'chạm nhau')-.85, 2.1), (tn+.3, .4), (tn+1.0, .4)):
            g += -2*g*E(u, t, t+w)
        return g
    th = goc(u)
    dm = dong_mach(th)*E(u, tc+.4, tc+.9)
    sang = E(u, 0, .1)
    dem = 0
    for t, w in ((tn+.3, .4), (tn+1.0, .4)):
        dem += u > t+w*.5+.22
    x_ = -1.
    for t, w in ((tn+.3, .4), (tn+1.0, .4)):
        if 0 < u-(t+w*.5) < .24:
            x_ = (u-(t+w*.5))/.24
    nay = max([1-lin(u, t+w*.5+.2, t+w*.5+.6) if u > t+w*.5+.2 else 0. for t, w in ((tn+.3, .4), (tn+1.0, .4))])
    nc = E(u, tm, tm+.6)
    with vector_layer(img) as d:
        with d.group(540, Y, s=z, anchor=(540, mix(1180, 1262, gan))):
            troi(d, mix(.85, .55, gan))
            stamp(d, _vo_sau, 0, 0)
            gia_do(d)
            cong_tac(d, dm, E(u, tc-.3, tc+.4))
            gau(d, th, .05, .05, nc=E(u, tv-.1, tv+.4))
            # nam châm bay vào đầu tay đòn
            if u < tv+.4:
                f = E(u, tm, tv+.3)
                p = _xoay((0, 95), A)
                x, y = mix(TX+330, TX+p[0], f), mix(TY+20, TY+p[1], f)
                with d.group(x, y, r=A*f):
                    d.shape('2a0a0a', *rrect(-27, -17, 54, 34, 6), a=nc)
                    d.rect('ff9a86/dd3f34/8c1a18', -24, -14, 26, 28, a=nc)
                    d.rect('f6f8fb/b9c3cf', 2, -14, 22, 28, a=nc)
            f = fade(u, tg, tl, .5)
            if f > 0:
                q = arc(TX, TY, 132, pi/2-A-.12, pi/2+A+.12, 24)
                for i in range(0, 24, 2):
                    d.line(HO, 4, q[i], q[i+1], a=.85*f)
            stamp(d, _pheu, 0, 0)
            a = E(u, tn-.1, tn+.5)
            day_dien(d, a, x_)
            stamp(d, _vo_truoc, 0, 0)
            if a > 0:
                d.line('b9763a', 7, (TX+290, 1324), (835, 1330), a=a)
            hop_dem(d, 930, 1330, str(dem), a, 200, 160, nay, 1.)
        che_tren(d, m=mix(.55, .93, gan))


def thuoc(d, n, a=1., y=1740):
    """Thước một milimét chia năm phần, n phần đã đầy."""
    if a <= 0:
        return
    x0, w = 130, 820
    d.shape('0a0c15', *rrect(x0-26, y-62, w+52, 138, 20), a=.55*a)
    d.shape('fff8e6/e9dcbb', *rrect(x0-26, y-68, w+52, 138, 20), a=a)
    for i in range(5):
        f = min(1., max(0., n-i))
        x = x0+w*i/5
        d.rect('cbd3df', x+5, y-40, w/5-10, 46, a=.7*a)
        d.rect('9fdcf8/4fa8dc/2f7fb4', x+5, y-40, (w/5-10)*f, 46, a=a, k=1)
    for i in range(6):
        d.line('4b4238', 5, (x0+w*i/5, y-48), (x0+w*i/5, y+(30 if i in (0, 5) else 18)), a=a)


def shot7(img, u, D):
    k = 7
    tu = [T(k, w) for w in ('Một,', 'hai,', 'ba,', 'bốn,', 'năm.')] if False else [T(k, 'Một', 1), T(k, 'hai', 1), T(k, 'ba', 1), T(k, 'bốn', 1), T(k, 'năm', 1)]
    tn, t1 = T(k, 'Năm lần'), T(k, 'vừa tròn')
    tg, tc = T(k, 'cho thêm'), T(k, 'Con số')
    tb, tl = T(k, 'Ba giọt', 2), T(k, 'Nhìn vào')
    tr = T(k, 'chỉ chưa')
    tips = [t+.02 for t in tu]
    roi = [tg+.35, tg+.9, tg+1.45]     # ba giọt lẻ chạm gàu
    cuoi = lambda t: sum(.045*E(t, r, r+.15) for r in roi)
    st = lat(u, tips, -1, .26, -.8, .25, cuoi)
    n = sum(E(u, t+.12, t+.4) for t in tips)
    dem = sum(u > t+.13 for t in tips)
    nay = max([0.]+[1-lin(u, t+.13, t+.55) for t in tips if u > t+.13])
    gan = E(u, tb, tl+.7)
    z = mix(1., 1.95, gan)
    with vector_layer(img) as d:
        with d.group(540, mix(1180, 1140, gan), s=z, anchor=(mix(540, 478, gan), mix(1180, 1108, gan))):
            troi(d, .22)
            stamp(d, _vo_sau, 0, 0)
            gia_do(d)
            cong_tac(d, dong_mach(st[0]))
            if st[2]:
                dong_do(d, st[2][0], st[0], st[2][1]-.05)
            # nước đổ ở nhịp trước vẫn đang rơi khi gàu kia lật
            j = st[3]-2
            if j >= 0:
                dong_do(d, 1 if j % 2 else -1, (-A if j % 2 else A), u-tips[j]-.05)
            gau(d, st[0], *st[1], nc=1.)
            f = 1-E(u, tips[-1]-.1, tips[-1]+.1)
            if f > 0:
                d.line('a9defa', 12, (TX, VOI+4), (TX, TY-60), a=f)
                d.line('f4fcff', 4, (TX-2, VOI+4), (TX-2, TY-60), a=f)
            for r in roi:
                q = lin(u, r-.42, r)
                if 0 < q < 1:
                    giot(d, TX-8*q, VOI+8+(TY-46-VOI)*q*q, 13)
                elif 0 <= u-r < .5:
                    p = (u-r)/.5
                    d.line('eafaff', 4, *arc(TX-20, TY-26, 10+40*p, 0, tau, 24, 3+9*p), a=1-p)
            stamp(d, _pheu, 0, 0)
            x_ = max([-1.]+[(u-t-.13)/.16 for t in tips if 0 < u-t-.13 < .16])
            day_dien(d, 1., x_)
            stamp(d, _vo_truoc, 0, 0)
            d.line('b9763a', 7, (TX+290, 1324), (835, 1330))
            hop_dem(d, 930, 1330, str(dem), 1., 200, 160, nay if u < tc-.2 else .5*fade(u, tc, tb+.5, .3), 1.)
            if gan > .6:
                f = E(gan, .6, 1)
                d.line(HO, 3.5, *arc(TX-36, TY-28, 74, 0, tau, 44, 44), a=f*(.65+.35*sin(u*5)))
                # vạch đầy: còn thiếu nhiều mới đủ lật
                f = E(u, tr-.1, tr+.5)
                y = TY-88
                for i in range(9):
                    x = TX-150+i*20
                    if x < TX+30:
                        d.line('ff6a54', 3.5, (x, y), (x+11, y), a=f)
        thuoc(d, n, E(u, .2, .9)*(1-E(u, tb-.1, tb+.6)))
        if u > t1-.1:
            f = fade(u, t1-.1, tb+.2, .3)
            d.line(HO, 7, (130, 1808-34), (130, 1808-26), (950, 1808-26), (950, 1808-34), a=0)
        che_tren(d, m=mix(.55, .93, gan))
    a = E(u, .2, .9)*(1-E(u, tb-.1, tb+.6))
    for i in range(5):
        on = E(u, tips[i]+.1, tips[i]+.35)
        nhan(img, '0,2', 212+164*i, 1717, 34, (22, 48, 76), a*on)
    nhan(img, '1 mm', 540, 1784, 36, (60, 48, 36), a*E(u, tn, tn+.4))


def shot8(img, u, D):
    k = 8
    tl, th = T(k, 'lúc hai gàu'), T(k, 'hụt nước')
    tc, tn = T(k, 'Còn có'), T(k, 'Cùng năm')
    tp, tg = T(k, 'một phút'), T(k, 'rải suốt')
    tb, tr = T(k, 'bạn thấy'), T(k, 'Hóa ra')
    tk, te = T(k, 'nhìn khoảng'), T(k, 'nghe được')
    sang = E(u, tr-.3, tr+1.4)
    tips = [tl+.05]
    # một lần lật chiếu chậm trong mưa to, dòng nước rơi vào khoảng giữa hai gàu
    st = lat(u, tips, 1, 1.7, -.6, .35, lambda t: .5*E(t, tl+1.8, tc+1))
    dong = E(u, tc-.1, tc+.9)
    ch = E(u, tn-.5, tn+.2)
    with vector_layer(img) as d:
        with d.group(540, 1180, s=mix(1.22, 1., dong), anchor=(540, 1150)):
            troi(d, max(.22, sang))
            mua(d, u, 1-E(u, tc, tc+1.2), n=250)
            if dong < 1:
                a = 1-dong
                stamp(d, _vo_sau, 0, 0)
                gia_do(d)
                cong_tac(d, dong_mach(st[0]))
                if st[2]:
                    dong_do(d, 1, st[0], (st[2][1]-.9)*.7)
                gau(d, st[0], *st[1], nc=1.)
                d.line('5fb0de', 22, (TX, VOI), (TX+2*sin(u*9), TY-120), a=.95)
                d.line('c9ecff', 13, (TX, VOI), (TX+2*sin(u*9), TY-120), a=.95)
                f = E(u, tl+.45, tl+.8)*(1-E(u, tl+1.5, tl+2.1))
                if f > 0:
                    for i in range(14):
                        q = (u*1.0+i/14) % 1
                        s = -1 if i % 2 else 1
                        x = TX+s*(24+150*q)
                        y = TY-HV-10-90*q*(1-q)*2+(330*q*q)
                        giot(d, x, y, 10, f*sin(pi*q)**.5)
                    d.oval('ff6a54', TX, TY-HV-6, 60, 26, a=.5*f, k=3)
                stamp(d, _pheu, 0, 0)
                stamp(d, _vo_truoc, 0, 0)
            if dong > 0:
                with d.group(-760*(1-dong), 0):
                    stamp(d, _vo_kin, 0, 0)
                hop_dem(d, 540, 1108, '1,0', dong, 330, 170, .3*dong, 1.)
            if sang > 0:
                for s in (-1, 1):
                    xuong_dat(d, TX-s*190, u*.7, sang*(1-E(u, tk, tk+1)))
        if ch > 0:
            # hai băng ghi, cùng năm dấu
            for j, (y, t0) in enumerate(((1190, tp-.9), (1420, tg-.2))):
                y += 90*0
                xk = E(u, tn-.5+.3*j, tn+.3+.3*j)
                yy = mix(1980, (800, 1410)[j], xk)
                if u > tr:
                    pass
                a = 1-E(u, tr-.2, tr+.5) if j == 0 else 1.
                yy = mix(yy, 1690, E(u, tr, tr+.9)) if j else yy
                bang(d, u, yy, j, t0, a, E(u, tk, te+.6) if j else 0.)
        che_tren(d)
    if ch > 0:
        for j, (s, t0) in enumerate((('1 phút', tp), ('1 giờ', tg))):
            a = E(u, t0, t0+.4)*(1-E(u, tr-.3, tr+.1))
            nhan(img, s, (286, 540)[j], (800, 1410)[j]+82, 40, (74, 60, 46), a)


CUM = [190+48*i for i in range(5)]
RAI = [150, 372, 505, 760, 925]


def bang(d, u, y, j, t0, a, quet):
    """Dải giấy ghi, mỗi dấu là một lần lật."""
    if a <= 0:
        return
    d.shape('0a0c15', *rrect(84, y-106, 920, 236, 20), a=.5*a)
    d.shape('fff8e6/ebdfc0', *rrect(80, y-116, 920, 236, 20), a=a)
    for i in range(24):
        d.oval('b7a988', 110+i*37.4, y-96, 5, a=.7*a)
    d.line('6b5f4d', 4, (120, y+40), (960, y+40), a=a)
    xs = RAI if j else CUM
    for i, x in enumerate(xs):
        on = E(u, t0+(.22 if j else .13)*i, t0+(.22 if j else .13)*i+.18)
        if on <= 0:
            continue
        sg = 0.
        if quet > 0:
            sg = max(0., 1-abs(120+840*quet-x)/46)
        c = ('f0a81c', '239a63')[i % 2]
        d.oval(HO, x, y-14, 60, 70, a=.7*sg*a, k=3)
        d.line(c, 13+5*sg, (x, y+38), (x, y+38-(92+22*sg)*on), a=a)
        giot(d, x, y-62-8*sg, 12+4*sg, on*a)
    if quet > 0 and quet < 1:
        x = 120+840*quet
        d.line('d64a38', 4, (x, y-80), (x, y+58), a=.8*a)
