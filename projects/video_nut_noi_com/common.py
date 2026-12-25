"""Nồi cơm cơ cắt dọc. q: 0–1 đun, 1–2 sôi, 2–3 đáy cạn. g: góc cần (rad), GIU là nút đang ở dưới."""
from .ve import *
from collections import namedtuple
from math import exp, floor

KEM = 'fff6e2/ead7b2/b39a70'
NHOM = 'f7faf8/bcc6c6/788488'
THEP = 'f0f7f9/9fb2ba/4a5b64'
CAM = 'ffc07a/ee7b2c/a5450f'
NUOC = 'c9f0fa/57b4d8/2478a4'
GAO = 'fffdf5/f3ead6/d9caa9'
TIM = 'c9a4ff'
VANG = 'ffd166'
GIU, NHA = .12, -.08
RONG, CAO_NOI = 223, 318           # nửa bề rộng và chiều cao lòng nồi

Me = namedtuple('Me', 'lop nuoc tb td rr')
IT = Me(5, 112, .20, .46, .12)
NHIEU = Me(12, 236, .42, .74, .14)
THIEU = Me(8, 62, .15, .27, .12)
NG = 1.22                          # mốc nhiệt nhả chốt trên trục vẽ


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


def nhiet(q):
    """Nhiệt độ đáy (1 = mức sôi): lên, đi ngang khi còn nước, ngoặt lên khi đáy cạn."""
    if q < 1:
        return .12+.88*(1-(1-q)**1.25)
    z = max(0., q-1.93)
    return 1+.012*(q-1)+.44*(z-.05*(1-exp(-z/.05)))


def pha(m, t):
    if t < m.tb:
        return t/m.tb
    if t < m.td:
        return 1+(t-m.tb)/(m.td-m.tb)
    return 2+(t-m.td)/m.rr


def _q_nha():
    a, b = 2., 3.
    for _ in range(40):
        c = (a+b)/2
        a, b = (c, b) if nhiet(c) < NG else (a, c)
    return a


QN = _q_nha()


def tn(m):
    return m.td+(QN-2)*m.rr


def nhiet_t(m, t):
    return nhiet(pha(m, t)) if t < tn(m) else .86+(NG-.86)*exp(-(t-tn(m))/.13)


def nay(t):
    """Góc cần sau khi thả t giây: lò xo đẩy lên, nảy tắt dần."""
    if t <= 0:
        return GIU
    return NHA+(GIU-NHA)*exp(-15*t)*cos(46*t)


# ── Bếp ──────────────────────────────────────────────────────────────────────
def _tuong(d):
    d.rect('0f2a27/1d4a43/2b6256', 0, 0, 1080, 1920)
    for j in range(16):
        y = 500+j*96
        d.line('0b211e', 3, (0, y), (1080, y), a=.35)
        d.line('79b3a3', 1.5, (0, y+3), (1080, y+3), a=.18)
        for i in range(8):
            x = i*152+(76 if j % 2 else 0)
            d.line('0b211e', 3, (x, y), (x, y+96), a=.28)
    d.oval('9fd6c2', 540, 900, 640, 460, a=.16, k=3)


def _ban(d):
    d.rect('d39058/9a5a30/54301a', 0, 0, 1080, 900)
    d.rect('f3b77c', 0, 0, 1080, 5, a=.8)
    d.rect('3a1f10', 0, 54, 1080, 5, a=.55)
    for i in range(11):
        y = 84+i*58
        d.line('4a2712', 3, (0, y), (300, y+9, 700, y-9, 1080, y+4), a=.28)


def bep(d, y_ban=1400):
    stamp(d, _tuong, -270, 0, 1.5, sy=1)
    stamp(d, _ban, -270, y_ban, 1.5, sy=1)


def che_tren(d):
    d.rect('0f2a27', 0, 0, 1080, 440, a=.94)
    for i in range(10):
        d.rect('0f2a27', 0, 440+i*8, 1080, 8, a=.94*(1-(i+.5)/10))


# ── Gạo, nước, hơi ───────────────────────────────────────────────────────────
_a = np.linspace(0, tau, 13)
_e = np.stack([np.cos(_a), np.sin(_a)], 1)
_hat = np.stack([_e[1:]*0, _e[1:], _e[:-1]], 1).reshape(-1, 2)


def hat(d, P, a, b, c, dx=0., dy=0., al=1.):
    """P: hàng (x, y, góc, cỡ). Vẽ mọi hạt trong một lượt."""
    q = _hat*[a, b]+[dx, dy]
    cs, sn = np.cos(P[:, 2])[:, None], np.sin(P[:, 2])[:, None]
    x = (q[None, :, 0]*cs-q[None, :, 1]*sn)*P[:, 3:4]+P[:, 0:1]
    y = (q[None, :, 0]*sn+q[None, :, 1]*cs)*P[:, 3:4]+P[:, 1:2]
    d.paint(np.stack([x, y], -1).reshape(-1, 2), c, al)


@lru_cache(None)
def _dan(lop):
    r = np.random.default_rng(11)
    out = []
    for j in range(lop):
        n = 18
        x = (np.arange(n)-(n-1)/2)*24.4+r.uniform(-4, 4, n)+(6 if j % 2 else -6)
        out.append(np.stack([x, np.full(n, j+.55)+r.uniform(-.25, .25, n), r.uniform(-.75, .75, n), r.uniform(.92, 1.08, n)], 1))
    return np.concatenate(out)


def lop_gao(d, lop, no, suong=0.):
    p = _dan(lop).copy()
    p[:, 1] = -12-p[:, 1]*12*(1+.75*no)
    p[:, 0] = np.clip(p[:, 0], -RONG+15, RONG-15)
    p[:, 3] *= 1+.30*no
    p = p[np.argsort(p[:, 1])]
    hat(d, p, 14.6, 7.8, '8d7d5c')
    hat(d, p, 13.2, 6.5, GAO)
    hat(d, p, 6.5, 1.8, 'ffffff', -2, -2.4, .9)
    if suong > 0:
        hat(d, p, 7.2, 3.0, 'b98d4c', 0, .6, .8*suong)


def cao_gao(lop, no):
    return lop*12*(1+.75*no)+6


def trang_thai(m, q):
    no = E(q, .75, 2.0)
    w = m.nuoc*(1-lin(q, 1., 2.)**1.15)
    return no, w


def bot(d, w, u, a, n=30, seed=0):
    if a <= 0 or w < 8:
        return
    for i in range(n):
        f = (u*(.8+.5*((i*.37) % 1))+i*.618+seed) % 1
        x = -200+400*((i*.7548+seed) % 1)+7*sin(6*f+i)
        r = (3+4.5*((i*.29) % 1))*(.5+.6*f)
        y = -14-(w-6)*f
        al = a*E(f, 0, .1)*(1-E(f, .93, 1))
        d.oval('eafbff', x, y, r, a=.75*al)
        d.oval('5db2d2', x, y, r*.68, a=.6*al)


def hoi(d, x, y, u, a, s=1., n=7):
    for i in range(n):
        f = (u*.33+i/n) % 1
        d.oval('f4fffb', x+(16*sin(3*f+i*2)+10*f)*s, y-190*f*s, (20+46*f)*s, (17+36*f)*s, a=.26*a*E(f, 0, .18)*(1-E(f, .45, 1)), k=3)


# ── Nồi ──────────────────────────────────────────────────────────────────────
def _vo_sau(d):
    d.oval('1b0c05', 10, 236, 330, 26, a=.55, k=3)
    d.shape('5b4a34', *rrect(-306, -346, 612, 566, 56))
    d.shape(KEM, *rrect(-302, -342, 604, 558, 54))
    d.shape('241a16/3a2a22', *rrect(-284, -336, 568, 534, 42))
    for x in (-210, 210):
        d.shape('3b2a20', *rrect(x-44, 212, 88, 22, 8))
    d.rect('fffaf0', -298, -290, 5, 440, a=.6)


def _nap(d):
    q = arc(0, -346, 262, -pi+.02, -.02, 40, 74)
    d.shape('4d5a5e', *[(x*1.012, y+(-3 if y < -350 else 3)) for x, y in q])
    d.shape('eef6f5/aebdbf/738286', *q)
    d.shape('ffffff', *arc(-10, -350, 210, -pi+.35, -pi/2, 20, 54), *arc(-10, -350, 210, -pi/2, -pi+.35, 20, 45), a=.45)
    d.shape(KEM, *rrect(-276, -354, 552, 18, 9))
    d.shape('6b3512', *rrect(-37, -442, 74, 30, 13))
    d.shape(CAM, *rrect(-34, -440, 68, 25, 12))


def _mam(d):
    for s in (-1, 1):
        with d.group(0, 0, s=s, sy=1):
            d.shape('0f0d0d', *rrect(60, 3, 168, 46, 10))
            d.shape('8d979c/59646a/2e373c', *rrect(62, 4, 164, 42, 9))
            d.line('dfe8ea', 2.5, (70, 6), (218, 6), a=.8)
            for x in (94, 144, 194):
                d.oval('241c19', x, 27, 12)


def _xoong(d):
    w = RONG
    ngoai = [(-w-24, -334), (-w-24, -322), (-w-12, -322), (-w-12, -44, -w-12, 0, -w+30, 0), (w-30, 0, w+12, 0, w+12, -44), (w+12, -322), (w+24, -322), (w+24, -334), (w, -334), (w, -44, w, -12, w-34, -12), (-w+34, -12, -w, -12, -w, -44), (-w, -334)]
    d.shape('39464a', *[p for p in path(ngoai)], a=.0)
    d.shape(NHOM, *path(ngoai))
    d.line('ffffff', 2.4, (-w-10, -318), (-w-10, -60), a=.8)
    d.line('5f6c70', 2.4, (w+10, -318), (w+10, -60), a=.8)


def _long(d):
    w = RONG
    d.shape('5f6d70/7d8b8d/99a5a4', *path([(-w, -334), (-w, -44, -w, -10, -w+34, -10), (w-34, -10, w, -10, w, -44), (w, -334)]))


def lo_xo(d, x, y0, y1, r, n, truoc, c='eef6f8'):
    """Nửa vòng trước hoặc sau của lò xo đứng."""
    h = (y1-y0)/n
    for i in range(n):
        y = y0+h*i
        if truoc:
            pts = [(x-r, y+h*.25), (x-r*.2, y+h*.62), (x+r, y+h*.75)]
        else:
            pts = [(x+r, y-h*.25), (x, y), (x-r, y+h*.25)]
        d.line('1f2a30', 9, *pts)
        d.line(c if truoc else '7e929b', 5.5, *pts)


def mui(d, x, y0, y1, c, w=14, a=1.):
    if abs(y1-y0) < 8 or a <= 0:
        return
    s = 1 if y1 > y0 else -1
    k = min(26., abs(y1-y0)*.6)
    for cc, g in (('14100e', 4), (c, 0)):
        d.shape(cc, (x-w/2-g, y0), (x+w/2+g, y0), (x+w/2+g, y1-s*k), (x+w*1.15+g*1.6, y1-s*k), (x, y1+s*g*1.6), (x-w*1.15-g*1.6, y1-s*k), (x-w/2-g, y1-s*k), a=a*(.6 if g else 1))


def co_cau(d, g, cam=1., nc=1., lx=1., can=1., luc=0., nong=0., mach=1.):
    """Phần cảm nhiệt cố định, nam châm và lò xo trên cần xoay. cam, nc, lx, can: độ hiện."""
    yn = 150-150*sin(g)                # đầu trong của cần
    ym = yn-88                         # mặt trên nam châm, bằng 44 khi áp vào phần cảm
    # hộp dẫn
    d.shape('0f0d0d', *rrect(-60, 2, 120, 46, 8))
    d.shape(NHOM, (-57, 3), (57, 3), (57, 47), (47, 47), (47, 9), (-47, 9), (-47, 47), (-57, 47))
    if cam > 0:
        d.rect('8fa6b0/55707c/324650', -46, 10, 92, 34, a=cam)
        d.rect('ffb26b/ec6a24/a53a10', -46, 10, 92, 34, a=cam*nong)
        for i in range(7):
            d.oval('dce9ee' if nong < .5 else 'ffe0b8', -38+i*12.6, 20+9*((i*2) % 3)/1.2, 2.2, a=.6*cam)
    if lx > 0:
        y1 = mix(56, yn-9, lx)
        lo_xo(d, 0, 50, y1, 47, 4, False)
    if can > 0:
        with d.group(0, 0):
            d.shape('0f0d0d', *rrect(-14, ym+38, 28, yn-ym-30, 4), a=can)
            d.rect(THEP, -11, ym+38, 22, yn-ym-34, a=can, k=1)
            d.shape(THEP, *rrect(-56, yn-13, 112, 11, 4), a=can)
    if nc > 0:
        d.shape('190808', *rrect(-33, ym-1, 66, 40, 5), a=nc)
        d.rect('ff8d78/d63b30/8b1a18', -31, ym, 62, 37, a=nc)
        d.rect('f4f7f8/b5c2c8', -31, ym+24, 62, 13, a=nc)
        d.line('ffd9cf', 2.4, (-27, ym+3), (27, ym+3), a=.8*nc)
    if lx > 0:
        lo_xo(d, 0, 50, mix(56, yn-9, lx), 47, 4, True)
    if luc > 0:
        for i in range(4):
            for s in (-1, 1):
                r = 26+i*17
                q = arc(s*31, 44, r, -pi/2, pi/2, 16, 22+i*8)
                q = [(s*31+s*(x-s*31), y) for x, y in q]
                d.line(TIM, 3.4, *q, a=.75*luc*(1-.16*i))
    # tiếp điểm
    if mach > 0:
        yt = 150-260*sin(g)
        d.line('0f0d0d', 11, (-162, 46), (-162, 84), (-128, 101), a=mach)
        d.line('e39a5b', 6, (-162, 46), (-162, 84), (-128, 101), a=mach)
        d.shape(THEP, *rrect(-144, 98, 46, 9, 3), a=mach)
        d.oval('ffe9b0/d9a33f/8a5a18', -116, 110, 9, 6, a=mach)
    # cần
    if can > 0:
        d.shape('0f0d0d', (118, 204), (182, 204), (161, 150), (139, 150), a=can)
        d.shape('6f7f87', (122, 201), (178, 201), (158, 150), (142, 150), a=can)
        with d.group(150, 150, r=g):
            L = 262 if mach > 0 else 158
            d.shape('2b1206', *rrect(-L-4, -11, L+214, 22, 9), a=can)
            d.shape(CAM, *rrect(-L, -8, L+206, 16, 7), a=can)
            d.line('ffe2bd', 2.4, (-L+8, -5), (150, -5), a=.8*can)
            if mach > 0:
                d.oval('ffe9b0/d9a33f/8a5a18', -264, -12, 9, 6, a=mach*can)
        d.oval('1b1512', 150, 150, 16, a=can)
        d.oval(THEP, 150, 150, 13, k=2, a=can)


def nut(d, g):
    y = 150+202*sin(g)
    d.shape('1c1310', *rrect(281, 104, 24, 98, 6))
    d.shape('3a1705', *rrect(292, y-19, 86, 40, 13))
    d.shape(CAM, *rrect(295, y-17, 80, 35, 12))
    d.line('ffe7c9', 3, (306, y-11), (364, y-11), a=.85)


def mat_day(d, a):
    """Tấm che chân nồi, đóng khi chưa mở cơ cấu."""
    if a > 0:
        with d.group(0, (1-a)*0):
            d.shape('6b5a42', *rrect(-287, 55, 574, 146, 20), a=a)
            d.shape('fff1d6/e3cda4/bb9f72', *rrect(-284, 58, 568, 140, 18), a=a)
            d.line('fffaf0', 3, (-262, 62), (262, 62), a=.7*a)


def noi(d, u, m, q, g=GIU, dien=1., vo=1., nap=0., nap_a=1., nuoc=None, no=None, suong=0., cc=None, hoi_a=1., mau_lanh=0., seed=0):
    """Cả nồi cắt dọc, gốc ở giữa mặt dưới đáy xoong."""
    n0, w0 = trang_thai(m, q)
    no = n0 if no is None else no
    w = w0 if nuoc is None else nuoc
    sui = E(q, .96, 1.12)*(1-E(q, 1.7, 2.02))*dien
    stamp(d, _vo_sau, 0, 0)
    d.oval('ff8a3a', 0, 40, 270, 90, a=.40*dien, k=3)
    stamp(d, _mam, 0, 0)
    if dien > 0:
        for s in (-1, 1):
            for x in (94, 144, 194):
                d.oval('ff9a3d', s*x, 27, 27, a=.7*dien, k=3)
                d.oval('fff0b8/ffa53a/ef5f1a', s*x, 27, 10.5, a=dien, k=2)
    if vo < 1:
        co_cau(d, g, **(cc or {}))
    mat_day(d, vo)
    nut(d, g)
    stamp(d, _long, 0, 0)
    if w > 3:
        with hop(d, -RONG+3, -CAO_NOI-12, 2*RONG-6, CAO_NOI):
            d.rect(NUOC, -RONG, -12-w, 2*RONG, w+2, a=.80)
    lop_gao(d, m.lop, no, suong)
    if w > 3:
        song = [(-RONG+4+(2*RONG-8)*i/24, -12-w+3*sui*sin(i*1.3+u*9)+1.2*sin(i*.8+u*2)) for i in range(25)]
        d.shape('8bd6ee/3f9dc6/1d6c98', *song, (RONG-4, -40), (RONG-34, -12), (-RONG+34, -12), (-RONG+4, -40), a=.38)
        if mau_lanh > 0:
            d.shape('2f6cff', *song, (RONG-4, -40), (RONG-34, -12), (-RONG+34, -12), (-RONG+4, -40), a=.25*mau_lanh)
        d.line('f2fdff', 3.4, *song, a=.9)
        bot(d, w, u, sui, seed=seed)
    stamp(d, _xoong, 0, 0)
    if nap_a > 0:
        if sui > 0:
            hoi(d, 120, -400+nap, u, sui*hoi_a*nap_a)
        stamp(d, _nap, 0, nap, a=nap_a)


def may_quay(d, x, y, z, X, Y):
    return d.group(X, Y, s=z, anchor=(x, y))


def ngon(d, x, y, a=1., s=1.):
    """Đầu ngón tay ấn từ trên xuống, đầu ngón ở (x, y)."""
    if a <= 0:
        return
    with d.group(x, y, s=s):
        for c, g in (('5b2d1a', 4), ('f2b48c', 0)):
            d.shape(c, *rrect(24-g, -320-g, 172+2*g, 150+2*g, 50), a=a)
            d.line(c, 46+2*g, (0, -24), (30, -130), (62, -240), a=a)
            d.oval(c, 0, -24, 23+g, a=a)
        d.shape('24405a/3a7086', *rrect(60, -462, 176, 190, 26), a=a)
        d.oval('ffe3cf', -3, -22, 11, 14, a=.9*a)
        for i in range(2):
            d.line('c98763', 3, (100+i*44, -182), (98+i*44, -232), a=.7*a)


def dong_ho(d, x, y, s, k, moc_=None, a=1.):
    """Đồng hồ hẹn giờ, k: phần vòng đã đi. moc_: vạch đã ghi."""
    if a <= 0:
        return
    with d.group(x, y, s=s):
        d.oval('06120f', 5, 12, 128, a=.5*a, k=3)
        d.oval('6b3512', 0, 0, 120, a=a)
        d.oval(CAM, 0, 0, 117, a=a)
        d.oval('fffaf0/f3e6cc', 0, 0, 100, a=a)
        if k > 0:
            d.shape('f6b26a', (0, 0), *arc(0, 0, 90, -pi/2, -pi/2+tau*k, 40), a=.65*a)
        for i in range(12):
            t = i*tau/12
            d.line('5b3a22', 6 if i % 3 == 0 else 3.5, (80*sin(t), -80*cos(t)), (93*sin(t), -93*cos(t)), a=a)
        if moc_ is not None:
            t = tau*moc_
            with d.group(r=t):
                d.shape('d7352b', (0, -84), (-13, -112), (13, -112), a=a)
        with d.group(r=tau*k):
            d.line('2a1a12', 9, (0, 14), (0, -78), a=a)
        d.oval('2a1a12', 0, 0, 11, a=a)


def bat(d, x, y, s=1., day=1., a=1.):
    if s <= 0 or a <= 0:
        return
    with d.group(x, y, s=s):
        d.oval('2b1408', 4, 62, 74, 14, a=.5*a, k=3)
        if day > 0:
            d.oval('fffdf5/eadfc6', 0, -2, 60, 34*day, a=a)
        d.shape('7a2e1c', (-76, -4), (76, -4), (70, 46, 34, 58), (-34, 58), (-70, 46, -76, -4), a=a)
        d.shape('f08a63/c4502f/84291a', (-72, -1), (72, -1), (66, 43, 32, 55), (-32, 55), (-66, 43, -72, -1), a=a)
        d.line('ffe1cf', 4, (-68, 2), (68, 2), a=.9*a)
        d.shape('8c3320', *rrect(-28, 54, 56, 11, 4), a=a)


def cua_so(d, x, y, toi, a=1.):
    if a <= 0:
        return
    d.shape('4a2712', *rrect(x-128, y-122, 256, 244, 14), a=a)
    with hop(d, x-112, y-106, 224, 212):
        d.rect('ffe9a8/ffd58e/bfe3c9' if not toi else '4a3a78/c8567a/ffa45c', x-112, y-106, 224, 212, a=a)
        if toi:
            d.oval('fff0b0', x+30, y+66, 120, a=.5*a, k=3)
            d.oval('fff3c0/ff9a4a', x+30, y+66, 34, a=a)
            d.shape('4b2b4e', (x-112, y+80), (x-40, y+50, x+20, y+84), (x+112, y+58), (x+112, y+106), (x-112, y+106), a=a)
        else:
            d.oval('ffffff', x-30, y-30, 130, a=.6*a, k=3)
            d.oval('fffbe0/ffd34e', x-30, y-30, 36, a=a)
            d.shape('5c9c6a', (x-112, y+72), (x-30, y+40, x+30, y+76), (x+112, y+48), (x+112, y+106), (x-112, y+106), a=a)
    for q in (((x, y-112), (x, y+112)), ((x-116, y), (x+116, y))):
        d.line('4a2712', 12, *q, a=a)
        d.line('9a5a30', 7, *q, a=a)


# ── Bảng nhiệt ───────────────────────────────────────────────────────────────
class Bang:
    def __init__(s, x=120, y=1560, w=840, h=270, ymax=1.42):
        s.x, s.y, s.w, s.h, s.m = x, y, w, h, ymax

    def p(s, t, v):
        return s.x+40+(s.w-80)*t, s.y+s.h-26-(s.h-52)*v/s.m

    def khung(s, d, a, nguong=0.):
        if a <= 0:
            return
        d.shape('2b1408', *rrect(s.x-8, s.y-8, s.w+16, s.h+24, 26), a=.6*a)
        d.shape('16302c/0e211f', *rrect(s.x, s.y, s.w, s.h, 22), a=a)
        x0, y0 = s.p(0, 0)
        x1, y1 = s.p(1, s.m)
        for v in (0, .5):
            d.line('4e7a70', 2, s.p(0, v), s.p(1, v), a=.35*a)
        d.line('d9efe6', 4, (x0, y1), (x0, y0), (x1, y0), a=.8*a)
        s.gach(d, 1., '7fd0ea', a)
        if nguong > 0:
            s.gach(d, NG, 'ff9a52', a*nguong)

    def gach(s, d, v, c, a):
        for i in range(30):
            d.line(c, 3, s.p(i/30, v), s.p((i+.5)/30, v), a=.8*a)

    def ve(s, d, f, t0, t1, c, a=1., w=8, cham=True):
        if t1 <= t0+.003 or a <= 0:
            return
        q = [s.p(t0+(t1-t0)*i/70, f(t0+(t1-t0)*i/70)) for i in range(71)]
        d.line('081412', w+6, *q, a=.8*a)
        d.line(c, w, *q, a=a)
        if cham:
            d.oval('fff6dc', *q[-1], 13, a=a)
            d.oval(c, *q[-1], 9, a=a)


HOI2 = [(285, 1252), (775, 1252)]
Z2 = .64


def dat(d, i):
    return d.group(*HOI2[i], s=Z2)


# ── Các khung ────────────────────────────────────────────────────────────────
def shot1(img, u, D):
    k = 1
    tc, t5 = T(k, 'Chiều nay'), T(k, 'thêm năm')
    tg, th = T(k, 'gạt đúng'), T(k, 'hôm nay nấu')
    tb, tl = T(k, 'tự bật'), T(k, 'Thử làm')
    an = E(u, tg+.15, tg+.75)
    g = mix(NHA, GIU, an)
    r = E(u, tc, tc+.9)
    r0 = 1-E(u, tc-.3, tc+.8)
    z = 1+.05*E(u, tl, D)+.30*r0
    with vector_layer(img) as d:
        with may_quay(d, mix(540, 296, r0), 1200, z, 540, mix(1200, 1290, r0)):
            bep(d)
            for i, (m, a) in enumerate(((IT, 1.), (NHIEU, r))):
                if a <= 0:
                    continue
                dx = (1-a)*620*i
                with d.group(dx, 0):
                    cua_so(d, HOI2[i][0]+10, 690, i, 1.)
                    with dat(d, i):
                        noi(d, u, m, .05+.5*E(u, tg, D), g=g, dien=E(u, tg+.7, tg+1.8))
                        if u > tb-.1:
                            f = E(u, tb-.1, tb+.5)*(1-E(u, tl+.6, tl+1.2))
                            y = 150+202*sin(NHA)
                            d.shape('ffe7c9', *rrect(295, y-17, 80, 35, 12), a=.55*f)
                            mui(d, 335, y-40, y-40-82*f*(1+.08*sin(u*7)), VANG, 18, f)
            nb = 1
            bat(d, 285, 1590, 1.12*E(u, .1, .7))
            for i in range(6):
                t0 = tc+.55 if i == 0 else t5+.2*(i-1)
                x, y = 645+(i % 3)*132, 1560+(i//3)*150
                p = 1+.10*sin(pi*lin(u, th+.12*i, th+.12*i+.6))
                bat(d, x, y, .82*E(u, t0, t0+.4)*p)
            f = fade(u, tg-.5, tg+1.7, .45)
            for i in (0, 1):
                x = HOI2[i][0]+335*Z2
                y = 1252+(150+202*sin(g)-19)*Z2
                ngon(d, x, y-120*(1-E(u, tg-.4, tg+.15))-140*E(u, tg+1.0, tg+1.7), f, .62)
        che_tren(d)


def shot2(img, u, D):
    k = 2
    td, tg, tn1 = T(k, 'gắn một'), T(k, 'ghi lại'), T(k, 'Nhưng lần')
    ts, tw = T(k, 'Lần sau'), T(k, 'đổ nhiều nước')
    tl, tm = T(k, 'lạnh hơn'), T(k, 'Vẫn cái')
    ti, tk = T(k, 'riêng chuyện'), T(k, 'Đồng hồ vẫn')
    tnau = T(k, 'Nấu thử')
    MOC = .62
    k1 = MOC*E(u, tnau, tg-.1)
    k2 = MOC*moc(u, (tm, 0), (tk, .72), (D-.75, 1))
    q1 = moc(u, (tnau, 0), (tnau+.9, 1.), (tg-.2, 2.45))
    # Mẻ sau: cùng gạo, nhiều nước và nước lạnh hơn, đun lại từ đầu.
    q2 = moc(u, (tm, 0), (tk, .72), (D-.75, 1.12))
    m2 = Me(5, 112, .2, .46, .12)
    w2 = mix(112, 228, E(u, tw, tw+1.2))
    lai = E(u, tm-.3, tm+.1)
    q1b = moc(u, (tm, 0), (ti+1.0, 1.), (D-.75, 1.95))
    with vector_layer(img) as d:
        bep(d)
        for i in (0, 1):
            a = E(u, td-.1, td+.7) if i == 0 else E(u, ts, ts+.7)
            x = HOI2[i][0]+10
            if i == 0:
                cua_so(d, x, 690, 0, 1-a)
                if a < 1:
                    cua_so(d, HOI2[1][0]+10, 690, 1, 1-E(u, .5, 1.3))
            kk = k1 if i == 0 and lai < .5 else (k2 if u > tm else 0.)
            y = 690-40*(1-a)
            d.line('0b211e', 9, (x+70, y+80), (x+170, y+170, x+230, y+330, HOI2[i][0]+335*Z2, 1340), a=.8*a)
            d.line('ffb566', 5, (x+70, y+80), (x+170, y+170, x+230, y+330, HOI2[i][0]+335*Z2, 1340), a=a)
            dong_ho(d, x, y, 1.12, kk, MOC if (u > tg if i == 0 else u > ts+.4) else None, a)
        # nồi trái: mẻ thử, rồi đun lại cùng lúc với mẻ sau
        g1 = nay(u-tg+.1) if u < tm-.4 else mix(NHA, GIU, E(u, tm-.4, tm-.1))
        het = D-.7
        with dat(d, 0):
            q = q1 if u < tm-.2 else q1b
            g = nay(u-het) if u > het else g1
            dn = (E(u, tnau-.2, tnau+.3)*(1-E(u, tg-.1, tg+.3))) if u < tm-.4 else E(u, tm-.1, tm+.5)*(1-E(u, het, het+.3))
            noi(d, u, IT, q, g=g, dien=dn)
        with dat(d, 1):
            a = E(u, .4, 1.2)
            g = mix(NHA, GIU, E(u, tm-.4, tm-.1)) if u < het else nay(u-het)
            m = NHIEU if u < ts-.2 else m2
            if u < ts-.2:
                noi(d, u, NHIEU, .55*0, g=GIU if u < .6 else nay(u-.6), dien=1-E(u, .6, 1.))
            else:
                mo = E(u, tn1, tn1+.5)*(1-E(u, tw+1.5, tw+2.0))
                noi(d, u, m2, q2, g=g, dien=E(u, tm-.1, tm+.5)*(1-E(u, het, het+.3)), nuoc=w2, nap=-150*mo, nap_a=1-.75*mo, mau_lanh=E(u, tl-.3, tl+.4)*(1-E(u, tk-1, tk+1)), no=0.)
                if tw-.2 < u < tw+1.5:
                    f = fade(u, tw-.2, tw+1.45, .25)
                    d.line('8fdcf4', 17, (-40, -470), (-36, -330), (-34, -12-w2), a=.85*f)
                    d.line('effcff', 5, (-43, -470), (-39, -330), (-37, -12-w2), a=.9*f)
        # cùng một mức nhiệt
        f = fade(u, tm, ti+.4)
        for i in (0, 1):
            for s in (-1, 1):
                x, y, w, h = HOI2[i][0]+s*144*Z2, 1252+26*Z2, 57+2*sin(u*6), 20+2*sin(u*6)
                q = rrect(x-w, y-h, 2*w, 2*h, 10)
                d.line(VANG, 5, *q, q[0], a=f)
        f = E(u, ti+1.0, ti+1.6)
        bat(d, 285, 1610, 1.0)
        bat(d, 775, 1610, 1.0)
        che_tren(d)


ZN, XN, YN = 1.38, 20, 1180        # góc máy một nồi


def shot3(img, u, D):
    k = 3
    tp, ts = T(k, 'áp một'), T(k, 'vừa sôi')
    tb, tm = T(k, 'nút nhảy'), T(k, 'Thử mở')
    to, tn_ = T(k, 'gạo vẫn'), T(k, 'Nếu phải')
    tl, tx = T(k, 'Nhìn cái'), T(k, 'Có một đoạn')
    q = moc(u, (0, .25), (ts-.1, .98), (tb, 1.06), (tm, 1.12), (tn_, 1.15), (tl, 1.3), (D, 1.72))
    g = nay(u-tb) if u < tn_+.2 else mix(NHA, GIU, E(u, tn_+.2, tn_+.6))
    dien = (1-E(u, tb, tb+.35)) if u < tn_+.4 else E(u, tn_+.4, tn_+1)
    mo = E(u, tm, tm+.8)*(1-E(u, tn_, tn_+.5))
    can_ = E(u, to-.3, to+.8)*(1-E(u, tl-.7, tl+.4))
    z = mix(ZN, 2.35, can_)
    cx, cy = mix(XN, 0, can_), mix(-60, -118, can_)
    Y = mix(1040, 1130, can_)
    b = Bang(y=1500, h=320)
    with vector_layer(img) as d:
        stamp(d, _tuong, 0, 0)
        with may_quay(d, cx, cy, z, 540, Y):
            with d.group(0, 234):
                stamp(d, _ban, -540, 0)
            noi(d, u, Me(8, 176, .3, .8, .2), q, g=g, dien=dien, nap=-230*mo, nap_a=1-E(mo, .3, .8), no=.12, hoi_a=1-can_)
            if mo > .2:
                hoi(d, -60, -200, u, .8*mo)
                hoi(d, 90, -210, u+1.4, .7*mo)
            a = E(u, tp, tp+.7)
            # đầu đo tì vào mặt dưới đáy, dây ra bảng nhiệt
            y = 40*(1-a)
            d.line('0f0d0d', 11, (0, 30+y), (0, 230, -40, 250), (-120, 330), a=a)
            d.line('8fe0c8', 6, (0, 30+y), (0, 230, -40, 250), (-120, 330), a=a)
            d.shape('0f0d0d', *rrect(-24, y-1, 48, 40, 9), a=a)
            d.shape('d9fff2/5fc7a6/22705c', *rrect(-21, y+1, 42, 36, 8), a=a)
        if u < 1.4:
            f = E(u, .15, 1.2)
            dong_ho(d, 540+680*f, 1690, 1.15, .62, .62)
        a = E(u, tp+.2, tp+.9)
        # trục giờ của bảng: pha đun 0–.35, sôi tiếp theo
        t = moc(u, (tp+.6, .02), (ts-.1, .33), (tb, .37), (tl, .47), (D, .92))
        m = Me(8, 176, .34, 1.4, .2)
        b.khung(d, a)
        b.ve(d, lambda s: nhiet(pha(m, s)), 0, t, 'ffb347', a)
        f = fade(u, tx, D+2, .5)
        if f > 0:
            x0, y0 = b.p(.40, 1.)
            x1, _ = b.p(t, 1.)
            d.line('ffe7b8', 26, (x0, y0), (max(x1, x0+20), y0), a=.20*f)
        che_tren(d)


# ── Cận trong nồi ────────────────────────────────────────────────────────────
@lru_cache(None)
def _hat_lon():
    r = np.random.default_rng(5)
    out = []
    for j in range(6):
        n = 5 if j % 2 else 6
        for i in range(n):
            out.append((540+(i-(n-1)/2)*196+(0 if j == 0 else r.uniform(-16, 16)), j, r.uniform(-.55, .55) if j else (-.16, .14, -.10, .12, -.15, .1)[i], r.uniform(.95, 1.07)))
    return out


def _mot_hat(d):
    d.oval('4a5a58', 4, 7, 93, 52, a=.45, k=3)
    d.oval('9c8a63', 0, 0, 91, 49)
    d.oval('fffef8/f6ecd6/dccba6', 0, 0, 88, 46)
    d.oval('ffffff', -20, -20, 44, 11, a=.7, k=3)


def can_canh(d, u, no, muc, mang, nong, sui, chui=0., hut=0., loe=0.):
    """muc: mặt nước tự do. mang: lượng nước còn bám ở khe đáy. nong: đáy nóng đỏ."""
    d.rect('45625f/58777a/6c8b8c', -400, 300, 1880, 1202)
    day = 1500
    if muc < day:
        d.rect('a5e2f3/4aa6cc/1f6f9c', -400, muc, 1880, day-muc, a=.85)
    pitch = mix(74, 116, no)
    for x, j, r, s in sorted(_hat_lon(), key=lambda v: -v[1]):
        y = day-46*s*mix(.82, 1.08, no)-j*pitch
        S = s*mix(.82, 1.08, no)
        if j == 0 and mang > 0:
            # màng nước cong, bám vào hai hạt cạnh nhau
            q = [(x+196*i/24, day-26*mang-70*mang**.6*abs(i/12-1)**2.2) for i in range(25)]
            d.shape('c9f2fc/4fb2da/1f78a6', (x, day), *q, (x+196, day))
            d.line('f4feff', 3, *q)
        stamp(d, _mot_hat, x, y, S, r)
        if hut > 0:
            # nước thấm dần từ vỏ vào lõi
            with d.group(x, y, r=r, s=S):
                d.oval('8fd3ea', 0, 0, 86, 44, a=.20*hut)
                f = 1-.85*E(no, 0, 1)
                d.oval('fffdf4', 0, 0, 74*f, 34*f, a=.85*hut*(1-E(no, .8, 1)))
    if muc < day:
        song = [(-400+1880*i/50, muc+5*sui*sin(i*1.1+u*8)+2*sin(i*.7+u*2)) for i in range(51)]
        d.shape('8fd9f0/3d9cc6/1b6893', *song, (1480, day), (-400, day), a=.30)
        d.line('effcff', 6, *song, a=.9)
    if chui > 0:
        for i, (x, j, r, s) in enumerate(_hat_lon()):
            y = day-46*s*mix(.82, 1.08, no)-j*pitch
            if y < muc-10:
                continue
            for m in range(3):
                f = (u*.75+.33*m+i*.21) % 1
                t = r+m*2.1+i
                rr = mix(128, 34, f)
                d.oval('d9f8ff', x+rr*cos(t), y+rr*.62*sin(t), 9*(1-.4*f), a=chui*E(f, 0, .2)*(1-E(f, .75, 1)))
                d.oval('3e9fcb', x+rr*cos(t), y+rr*.62*sin(t), 5.5*(1-.4*f), a=chui*E(f, 0, .2)*(1-E(f, .75, 1)))
    if sui > 0 and muc < day-40:
        for i in range(26):
            f = (u*(.42+.2*((i*.37) % 1))+i*.618) % 1
            x = -60+1200*((i*.7548) % 1)+26*sin(7*f+i)
            y = day-8-(day-muc-14)*f
            R = (9+15*((i*.29) % 1))*(.35+.75*f)
            al = sui*E(f, 0, .08)*(1-E(f, .95, 1))
            d.oval('f1fdff', x, y, R, a=.85*al)
            d.oval('66bfe0', x, y, R*.76, a=.75*al)
            d.oval('ffffff', x-R*.3, y-R*.35, R*.2, a=al)
    # đáy nồi và mâm nhiệt
    d.rect(NHOM, -400, day, 1880, 62)
    d.rect('ffb05a/f06a26/b63a12', -400, day, 1880, 62, a=.85*nong)
    d.line('ffffff', 4, (-400, day+2), (1480, day+2), a=.8)
    d.rect('8d979c/59646a/2e373c', -400, day+68, 1880, 150)
    d.rect('241a16', -400, day+218, 1880, 600)
    for i in range(-3, 13):
        d.oval('ff8a2e', i*130, day+140, 78, a=.6, k=3)
        d.oval('fff0b8/ffa53a/ef5f1a', i*130, day+140, 34, k=2)
    if loe > 0:
        for i in range(9):
            f = (u*.6+i*.29) % 1
            x = 20+i*130
            q = [(x+11*sin(j*.9+u*5), day+80-(150*f+70*j/8)) for j in range(9)]
            d.line('ffb14a', 9, *q, a=.85*loe*sin(pi*f))


def nhiet_ke(d, x, y, h, v, a=1.):
    """Cột đo, v tính theo mức sôi. Vạch lam là mức sôi."""
    if a <= 0:
        return
    with d.group(x, y):
        d.shape('0f2a27', *rrect(-58, -h-46, 116, h+150, 58), a=.88*a)
        d.shape('eafff8', *rrect(-21, -h-14, 42, h+30, 21), a=a)
        d.oval('eafff8', 0, 44, 43, a=a)
        d.oval('ff9a5a/e4402a/a01c18', 0, 44, 35, a=a, k=2)
        t = h*min(1.3, v)/1.3
        d.rect('ff7a4a/d9301f', -12, -t, 24, t+30, a=a)
        y1 = -h/1.3
        d.line('62c8ea', 7, (-46, y1), (46, y1), a=a)


def shot4(img, u, D):
    k = 4
    tc, tn_ = T(k, 'chui vào'), T(k, 'nở ra')
    th, tb = T(k, 'Một phần khác'), T(k, 'Để biến')
    tq, tk = T(k, 'Chừng nào'), T(k, 'nhiệt độ ở')
    tg = T(k, 'Giờ nhìn')
    no = E(u, tc, tn_+1.3)
    muc = moc(u, (0, 640), (th, 720), (tq, 960), (tg, 1190), (D, 1300))
    z = 1+1.0*E(u, tg, D-.3)
    with vector_layer(img) as d:
        with may_quay(d, 540, mix(1200, 1490, E(u, tg, D-.3)), z, 540, mix(1200, 1040, E(u, tg, D-.3))):
            can_canh(d, u, no, muc, 1., 0., 1-.45*E(u, tg, D), chui=fade(u, tc-.3, th+.3, .5), hut=1-E(u, th+.5, th+1.6), loe=fade(u, tb, tq+.6, .5))
            if u > th:
                f = E(u, th, th+.8)*(1-E(u, tg, tg+.6))
                for i in range(5):
                    hoi(d, 120+210*i, muc-10, u+i*.7, 1.5*f, 1.7, 5)
        nhiet_ke(d, 948, 1240, 420, 1.0+.004*sin(u*3), E(u, tq, tq+.6)*(1-E(u, D-.9, D-.3)))
        f = fade(u, tq+.2, tg+.3, .4)
        if f > 0:
            d.line('eafcff', 8, (60, 1484), (840, 1484), a=.55*f)
        che_tren(d)


B5 = Bang(y=1500, h=330)
MB = Me(8, 176, .18, .56, .24)


def shot5(img, u, D):
    k = 5
    tc, tn_ = T(k, 'gần cạn'), T(k, 'nóng lên nhanh')
    tk, tv = T(k, 'Đúng cái'), T(k, 'Chỉ còn')
    tm, td = T(k, 'một miếng'), T(k, 'đẩy được')
    mang = moc(u, (0, 1.), (tc, 1.), (tc+1.4, .55), (tn_-.4, .12), (tn_+.5, 0))
    nong = E(u, tn_-.5, tk+1.2)
    lat = E(u, tv-.1, tv+.8)
    t = moc(u, (0, .40), (tc+1, .56), (tn_, .585), (tk, .635), (tk+1.4, .67))
    bien = 1920-1440*lat
    with vector_layer(img) as d:
        if lat < 1:
            with may_quay(d, 540, 1490, 2+.12*E(u, 0, tv), 540, 1010):
                can_canh(d, u, 1., mix(1300, 1512, E(u, 0, tc)) if u < tc else 1512, mang, nong, .4*(1-E(u, 0, 1.2)), loe=E(u, 2.6, 3.2)*(1-E(u, tk, tk+1)))
            b = B5
            a = E(u, .1, .7)
            b.khung(d, a, E(u, tk+.4, tk+1.))
            b.ve(d, lambda s: nhiet(pha(MB, s)), 0, t, 'ffb347', a)
            f = fade(u, tk, tv+.4, .35)
            if f > 0:
                x, y = b.p(.565, 1.02)
                R = 44+8*sin(u*6)
                d.shape(VANG, *ring(x, y, R-4, R+4), a=f)
        if lat > 0:
            with hop(d, 0, bien, 1080, 1920-bien+2):
                stamp(d, _tuong, 0, 0)
                with may_quay(d, *CC, 540, 1330):
                    with d.group(0, 234):
                        stamp(d, _ban, -540, 0)
                    p = .55+.45*sin(u*5)
                    noi(d, u, NHIEU, 2.3, g=NHA, vo=0., cc=dict(nc=0, lx=0, can=0, mach=0, nong=E(u, tm, tm+.8)))
                    # đường còn thiếu giữa đáy nồi và nút
                    f = E(u, td-.4, td+.2)
                    for i in range(11):
                        s = i/10
                        x, y = 14+262*s, 76+58*s+34*sin(pi*s)
                        on = E(u, td-.4+.09*i, td-.1+.09*i)
                        w = max(0., 1-abs(((u*1.1) % 1.3)-s)*5)
                        d.oval('2b1408', x, y, 10, a=.8*on)
                        d.oval(VANG, x, y, 6.5+2.5*w, a=on*(.65+.35*w))
                    f = E(u, T(k, 'cái nút'), T(k, 'cái nút')+.4)
                    y = 150+202*sin(NHA)
                    d.shape(VANG, *(rrect(287, y-26, 96, 53, 18)+[(383-18, y-26)]+rrect(290, y-23, 90, 47, 16)[::-1]), a=0)
                    d.oval(VANG, 335, y, 84, 62, a=.35*f*p, k=3)
            d.line('ffe7b8', 6, (0, bien), (1080, bien), a=.8*sin(pi*lat))
        che_tren(d)


CC = (92, 96, 1.72)                # góc máy cơ cấu: tâm nhìn và độ phóng


def shot6(img, u, D):
    k = 6
    tl, tt = T(k, 'Gắn lò xo'), T(k, 'thả tay')
    tb, tm = T(k, 'nút bật'), T(k, 'Muốn giữ')
    tnc, ta = T(k, 'một viên'), T(k, 'Khi bạn')
    ts, tv = T(k, 'áp sát'), T(k, 'một miếng')
    tg, th = T(k, 'Lúc còn'), T(k, 'hút nhau')
    can = E(u, .1, 1.0)
    lx = E(u, tl, tl+.8)
    if u < tl:
        g = .03*sin(u*2.2)*can
    elif u < tt-.6:
        g = mix(.03*sin(u*2.2), NHA, E(u, tl+.2, tl+.8))
    elif u < tb:
        g = mix(NHA, GIU*.9, E(u, tt-.6, tt-.1))
    elif u < tm+.2:
        g = NHA+(GIU*.9-NHA)*exp(-13*(u-tb))*cos(42*(u-tb))
    else:
        g = mix(NHA, GIU, E(u, ta+.2, ts+.25))
        # còn cách một chút thì nam châm tự hút dính
        if u > ts:
            g = mix(g, GIU, E(u, ts, ts+.12))
    nc = E(u, tnc-.1, tnc+.5)
    fe = E(u, tm, tm+.7)
    luc = E(u, ts, ts+.4)*(.8+.2*sin(u*4))
    p = E(u, tm, tnc)*(1-E(u, tg+1.6, D))
    z = mix(CC[2], 1.88, p)
    cx, cy = mix(CC[0], 98, p), mix(CC[1], 92, p)
    with vector_layer(img) as d:
        stamp(d, _tuong, 0, 0)
        with may_quay(d, cx, cy, z, 540, 1330):
            with d.group(0, 234):
                stamp(d, _ban, -540, 0)
            noi(d, u, NHIEU, .1, g=g, dien=0., vo=0., cc=dict(cam=fe, nc=nc, lx=lx, can=can, luc=luc, nong=0., mach=0))
            f = fade(u, tv, tg+.2, .3)
            if f > 0:
                y = .5+.5*sin(u*6)
                d.shape(VANG, *ring(0, 27, 1, 1.01), a=0)
                for a0, b0 in (((-52, 5), (52, 5)), ((52, 5), (52, 47)), ((52, 47), (-52, 47)), ((-52, 47), (-52, 5))):
                    d.line(VANG, 4+1.5*y, a0, b0, a=f)
            f = E(u, th, th+.5)
            if f > 0:
                mui(d, -92, 150, 150-92*f, TIM, 20, f)
                mui(d, 92, 66, 66+52*E(u, T(k, 'lò xo', 2), T(k, 'lò xo', 2)+.4), 'eef6f8', 14, f)
            y = 150+202*sin(g)-19
            f = fade(u, tt-1.1, tb+.55, .3)
            ngon(d, 337, y-90*(1-E(u, tt-1.1, tt-.6))-150*E(u, tb-.02, tb+.5), f, .8)
            f = fade(u, ta-.5, tg+.9, .35)
            ngon(d, 337, y-90*(1-E(u, ta-.4, ta+.2))-150*E(u, tg+.1, tg+.9), f, .8)
        che_tren(d)


def shot7(img, u, D):
    k = 7
    ts, tc = T(k, 'Nước sôi'), T(k, 'Đợi')
    td, tv = T(k, 'gần cạn'), T(k, 'vượt qua')
    tn_, ty = T(k, 'chính miếng'), T(k, 'hút yếu')
    tt, tk = T(k, 'Tạch'), T(k, 'ngắt đường')
    tl = T(k, 'Lò xo thắng')
    q = moc(u, (0, .2), (ts, .97), (tc, 1.25), (td+.3, 1.97), (tv, 2.12), (tv+1.4, QN-.05), (tn_+.4, QN-.012), (tt, QN-.004))
    nong = E(q, 1.95, QN)
    luc = (1-.82*E(u, tn_-.2, ty+.9))*(1-E(u, tt, tt+.12))
    g = nay(u-tt) if u > tt else GIU-.006*E(u, tl, tt)*(1+sin(u*50))
    dien = 1-E(u, tt+.05, tt+.7)
    xa = E(u, tk-.3, D-.4)
    z = mix(mix(1.72, 1.9, E(u, tn_-.8, tn_+.2)), 1.38, xa)
    cx, cy = mix(92, 40, xa), mix(92, -10, xa)
    b = Bang(y=1530, h=300)
    m = MB
    t = m.tb*q if q < 1 else (m.tb+(m.td-m.tb)*(q-1) if q < 2 else m.td+m.rr*(q-2))
    if u > tt:
        t = tn(m)+.30*lin(u, tt, D)
    with vector_layer(img) as d:
        stamp(d, _tuong, 0, 0)
        with may_quay(d, cx, cy, z, 540, 1130):
            with d.group(0, 234):
                stamp(d, _ban, -540, 0)
            noi(d, u, NHIEU, q, g=g, dien=dien, vo=0., cc=dict(luc=max(0., luc)*(.85+.15*sin(u*4)), nong=nong*(1-.3*E(u, tt+.5, D))))
            # nhiệt đi xuống phần cảm
            f = fade(u, tv-.3, ty+.3, .4)
            for i in range(3):
                s = (u*.9+i/3) % 1
                d.oval('ff8b3a', -30+30*i, -6+34*s, 13, a=.8*f*sin(pi*s), k=3)
            f = fade(u, ts+.6, tt+.35, .4)
            mui(d, -88, 152, 152-92*max(.12, luc), TIM, 20, f*(1 if u < tt else 0))
            mui(d, 88, 64, 64+58*(1+.10*E(u, tl, tt)), 'eef6f8', 16, f)
            f = E(u, tk-.1, tk+.4)*(1-E(u, tk+1.6, tk+2.1))
            if f > 0:
                R = 34+4*sin(u*7)
                d.shape(VANG, *ring(-116, 142, R-3, R+3, n=40), a=f)
        b.khung(d, E(u, .1, .7), E(u, tv-.2, tv+.5))
        b.ve(d, lambda s: nhiet_t(m, s), 0, max(.01, t), 'ffb347', E(u, .1, .7))
        che_tren(d)


def ca_dong(d, x, y, r, muc, a=1.):
    """Ca đong nước, miệng rót ở góc trái."""
    with d.group(x, y, r=r):
        d.shape('eafcff', (-70, -90), (70, -90), (58, 80), (-58, 80), a=.28*a)
        with cat(d, (-68, -88), (68, -88), (57, 78), (-57, 78)):
            with d.group(r=-r):
                d.rect(NUOC, -200, 60-120*muc, 400, 300, a=.85*a)
        d.line('f4ffff', 5, (-84, -94), (-70, -88), (-58, 80), (58, 80), (70, -90), a=.95*a)
        for i in range(4):
            d.line('f4ffff', 4, (22, 50-34*i), (52, 50-34*i), a=.8*a)
        d.line('f4ffff', 11, (70, -56), (118, -50, 114, 44), (60, 44), a=.8*a)


def shot8(img, u, D):
    k = 8
    ti, tn_ = T(k, 'Nồi ít'), T(k, 'nồi nhiều')
    tb, tg = T(k, 'bật nút'), T(k, 'Giờ bạn')
    tl, tv = T(k, 'cho quá ít'), T(k, 'nồi vẫn nhảy')
    ts, tc = T(k, 'cơm còn'), T(k, 'Cái nồi cơ')
    td, tw = T(k, 'đang xảy ra'), T(k, 'Còn cho')
    te = T(k, 'vẫn trông')
    t = moc(u, (0, .30), (ti, .40), (tn_+.4, tn(IT)), (tb+.5, .74), (T(k, 'thời điểm')+.3, tn(NHIEU)), (tg, .97))
    b = Bang(y=1500, h=330)
    gan = E(u, tg, tg+.9)*(1-E(u, tw-.5, tw+.3))
    day = E(u, tc, tc+1.0)*(1-E(u, tw-.5, tw+.3))
    z = mix(1., 1.85, gan)
    z = mix(z, 2.9, day)
    X, Y = mix(540, 300, gan), mix(1200, 1190, gan)
    X, Y = mix(X, 297, day), mix(Y, 1262, day)
    t3 = moc(u, (tg+.8, 0.), (tl, .15), (tv+.05, tn(THIEU)), (tc, .55))
    with vector_layer(img) as d:
        with may_quay(d, X, Y, z, 540, mix(mix(1200, 1130, gan), 1090, day)):
            bep(d)
            for i, m in enumerate((IT, NHIEU)):
                x = HOI2[i][0]+10
                cua_so(d, x, 690, i, 1-min(1., 6*gan))
                mo = i == 0
                with dat(d, i):
                    if mo and u > tg+.35 and u < tw-.1:
                        q = pha(THIEU, t3)
                        s = t3-tn(THIEU)
                        g = nay(u-tv-.05) if s >= 0 else GIU
                        noi(d, u, THIEU, min(q, 3), g=g, dien=E(u, tg+.8, tg+1.2)*(1-E(u, tv, tv+.4)), no=.42*E(q, .7, 2), suong=E(u, ts-.2, ts+.4),
                            vo=1-E(u, tc-.2, tc+.8), cc=dict(luc=0., nong=E(q, 1.9, QN)*(.8+.2*sin(u*3))))
                    elif mo and u >= tw-.1:
                        f = E(u, tw+.7, te+.5)
                        noi(d, u, IT, 0, g=NHA, dien=0., nuoc=114*f, no=0., nap=-160, nap_a=0.)
                    else:
                        w = tn(m)
                        t0 = tn_+.4 if mo else T(k, 'thời điểm')+.3
                        noi(d, u, m, min(3, pha(m, t)), g=nay(u-t0), dien=1-E(u, t0, t0+.4), seed=.3*i, vo=1.)
                        f = fade(u, t0, t0+1.5, .2)
                        d.oval(VANG, 335, 134, 90, 66, a=.6*f, k=3)
            if u > tw-.2:
                f = E(u, tw-.1, tw+.6)
                nga = E(u, tw+.4, tw+.9)*(1-E(u, te+.4, te+1.))
                w = 114*E(u, tw+.7, te+.5)
                x, y = 400+(1-f)*60, 930-(1-f)*60
                if u > tw+.7:
                    c = 1-E(u, te+.35, te+.55)
                    d.line('8fdcf4', 12, (x-74, y-22), (x-96, y+30, x-98, y+90), (x-98, 1252-(12+w)*Z2), a=.9*c)
                    d.line('effcff', 4, (x-76, y-20), (x-98, y+30, x-100, y+90), (x-100, 1252-(12+w)*Z2), a=.9*c)
                ca_dong(d, x, y, -.95*nga, 1-.75*E(u, tw+.7, te+.5), f)
                # vạch nước do người đong chọn
                f = E(u, te-.2, te+.3)
                yv = 1252-(12+114)*Z2
                d.line(VANG, 5, (285-RONG*Z2-4, yv), (285+RONG*Z2+4, yv), a=.9*f)
            if gan < 1:
                a = (1-E(u, tg-.1, tg+.5)) if u < tw else 0.
                b.khung(d, a, 1.)
                b.ve(d, lambda s: nhiet_t(IT, s), 0, t, 'ffd166', a)
                b.ve(d, lambda s: nhiet_t(NHIEU, s), 0, t, 'ff8a5c', a)
                for m, c in ((IT, 'ffd166'), (NHIEU, 'ff8a5c')):
                    if t > tn(m):
                        x, y = b.p(tn(m), NG)
                        _, y0 = b.p(0, 0)
                        d.line(c, 4, (x, y), (x, y0), a=.9*a)
                        d.oval('fff6dc', x, y, 13, a=a)
                if u > tw:
                    bat(d, 285, 1610, 1.05*E(u, tw+.1, tw+.7))
                    for i in range(6):
                        bat(d, 645+(i % 3)*132, 1560+(i//3)*150, .82*E(u, tw+.2+.06*i, tw+.7+.06*i))
        che_tren(d)
