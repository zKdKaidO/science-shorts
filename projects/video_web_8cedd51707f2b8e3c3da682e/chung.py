"""Chủ thể dùng qua nhiều cảnh của bài."""
from .kit import *

PAC = "Ảnh: Carlos Pacheco, CC BY 2.0"
KHOA = "8CF0C8"
NHOM = "C8D0D8"


def nen(d, u, san=0):
    d.rect("6A2E42/4A2034/24101E", 0, 0, 1080, 1920)
    glow(d, "E89A9A", 540, 1100, 720, .20)
    if san:
        d.rect("8A5A46/4E3028", 0, san, 1080, 1920-san)
        d.rect("C08A6A", 0, san, 1080, 8, a=.8)


def que(d, p, q, c="F2D8A8", w=44, cong=0., a=1.):
    n = (-(q[1]-p[1]), q[0]-p[0])
    L = hypot(*n) or 1
    P = [(mix(p[0], q[0], t)+n[0]/L*cong*sin(pi*t), mix(p[1], q[1], t)+n[1]/L*cong*sin(pi*t)) for t in [i/16 for i in range(17)]]
    for cc, ww in ((tone(c, -.6), w+12), (c, w)):
        d.line(cc, ww, *P, a=a)
        d.oval(cc, *P[0], ww/2, a=a)
        d.oval(cc, *P[-1], ww/2, a=a)
    d.line(tone(c, .5), 6, *[(x, y-w*.22) for x, y in P], a=.7*a)


def chot(d, x, y, r=17, a=1.):
    d.oval("2A141C", x, y, r+5, a=a)
    d.oval("E8ECF0", x, y, r, a=a)
    d.line("6A7480", 5, (x-r*.5, y-r*.4), (x+r*.5, y+r*.4), a=a)


def khung4_(nghieng, L=520, C=(540, 1560)):
    """Bốn góc của khung khi nghiêng một góc (rad)."""
    x0, y0 = C[0]-L/2, C[1]
    dx, dy = L*sin(nghieng), L*cos(nghieng)
    return (x0, y0), (x0+L, y0), (x0+L+dx, y0-dy), (x0+dx, y0-dy)


def ve_khung(d, G, cheo=None, cong=0., a=1.):
    A, B, C, D_ = G
    for p, q in ((A, B), (B, C), (C, D_), (D_, A)):
        que(d, p, q, cong=cong if (p, q) in ((B, C), (D_, A)) else 0, a=a)
    if cheo:
        que(d, *cheo, c=KHOA, w=38, a=a)
    for p in G:
        chot(d, *p, a=a)


def ngon_tay(d, x, y, r=0., s=1., a=1.):
    """Ngón trỏ chỉ sang phải, đầu ngón ở (x, y)."""
    c = "F2B48C"
    with d.group(x, y, r, s):
        for cc, e in ((tone(c, -.55), 12), (c, 0)):
            than(d, cc, [(-34, 0), (-120, 4), (-220, 14)], (56+e, 62+e, 74+e), a, 5)
            rrect(d, cc, -470-e/2, -46-e/2, 290+e, 190+e, 70, a=a)
            rrect(d, cc, -700, -20-e/2, 330, 150+e, 40, a=a)
        for i in range(3):
            d.line(tone(c, -.35), 6, (-236, 58+30*i), (-330, 60+30*i), a=.7*a)
        d.oval("FFDCC4", -28, -8, 20, 15, a=a)


def chieu3(p, xoay=0., nghieng=.42):
    """Chiếu điểm 3D (y lên trên) xuống khung hình."""
    x, y, z = p
    X = x*cos(xoay)+z*sin(xoay)
    Z = -x*sin(xoay)+z*cos(xoay)
    return X, -(y*cos(nghieng))+Z*sin(nghieng), Z*cos(nghieng)+y*sin(nghieng)


def kieng(d, x, y, s, mo=1., xoay=0., lat=False, c=NHOM, a=1., khoa=0., ho=0., le=(1., 1., 1.)):
    """Khối ba chân gấp từ một miếng nhôm: ba cánh hình thoi chung một đỉnh. mo 0 là khép, 1 là chuẩn, 1.6 là gần phẳng."""
    R = .98*min(1.55, .45+.55*mo)
    h = sqrt(max(.01, 1.9-R*R*.62))
    g = -1 if lat else 1
    dinh = (0, g*h*.62, 0)
    ngoai, canh = [], []
    for i in range(3):
        q = tau*i/3
        ngoai.append((R*le[i]*cos(q), -g*h*.38, R*le[i]*sin(q)))
        q2 = q+tau/6
        r2 = R*.80
        canh.append((r2*cos(q2), g*h*.16, r2*sin(q2)))
    F = []
    for i in range(3):
        k = canh[i-1]
        m = canh[i]
        if ho and i == 2:
            m = (m[0]*(1-ho), m[1]+g*ho*.7, m[2]*(1-ho))
        F.append((dinh, k, ngoai[i], m, i))
    def sau(f):
        return sum(chieu3(p, xoay)[2] for p in f[:4])
    for f in sorted(F, key=sau):
        for tam_ in ((f[0], f[1], f[2]), (f[0], f[2], f[3])):
            u1 = np.subtract(tam_[1], tam_[0])
            u2 = np.subtract(tam_[2], tam_[0])
            n = np.cross(u1, u2)
            n = n/(np.linalg.norm(n)+1e-6)
            X = chieu3(tuple(n), xoay)
            sg = .5+.5*abs(X[0]*.5+(-X[1])*.62+X[2]*.35)
            cc = blend(tone(c, -.52), tone(c, .45), (sg-.5)*1.7)
            P = [(x+s*chieu3(p, xoay)[0], y+s*chieu3(p, xoay)[1]) for p in tam_]
            d.shape(cc, *P, a=a)
        V = [(x+s*chieu3(p, xoay)[0], y+s*chieu3(p, xoay)[1]) for p in (f[0], f[1], f[2], f[3], f[0])]
        d.line("2A1A26", max(3, s*.022), *V, a=.8*a)
        d.line(tone(c, .5), max(2, s*.016), V[0], V[2], a=.7*a)
    if khoa > 0:
        for i in range(3):
            for p in (ngoai[i], canh[i]):
                X = chieu3(p, xoay)
                d.oval("1A3A30", x+s*X[0], y+s*X[1], max(8, s*.085), a=khoa*a)
                d.oval(KHOA, x+s*X[0], y+s*X[1], max(6, s*.062), a=khoa*a)


def cap_goc(d, xoay, khoa):
    cap_kieng(d, 0, 0, 100., xoay, 1., khoa, truc=True)


def cap_kieng(d, x, y, s, xoay=0., a=1., khoa=0., c=NHOM, truc=False):
    """Hai khối ba chân úp vào nhau."""
    if not truc and (khoa <= .001 or khoa >= 1):
        stamp(d, cap_goc, x, y, s/100, 0, a=a, args=(round(xoay, 2), float(khoa >= 1)))
        return
    kieng(d, x, y+s*.10, s, 1., xoay+.5, True, tone(c, -.12), a)
    kieng(d, x, y-s*.10, s, 1., xoay, False, c, a, khoa)


def dai(d, u, n=9, y0=1080, s=104, f=1., khoa=0., a=1., lac_=0., day=True):
    """Dải khối nhôm uốn lượn treo dưới trần."""
    for i in range(n):
        k = ease(f, i/n, (i+1)/n)
        if k <= 0:
            continue
        x = 540+(i-(n-1)/2)*112
        y = y0+92*sin(i*.85+.4)+lac_*sin(u*3+i)
        ss = s*(.82+.30*sin(i*1.3+1)**2)
        if day:
            d.line("D8C8CC", 4, (x, 640), (x, y-ss*.5), a=.45*a*k)
        kk = ease(khoa, i/n*.7, i/n*.7+.3) if khoa < 1 else 1
        cap_kieng(d, x, y, ss*k, .35*i+.2, a, kk if khoa > 0 else 0)


def hoi(d, x, y, s, a=1., c="FFFFFF"):
    if s <= .01 or a <= .01:
        return
    with d.group(x, y, 0, s):
        P = smooth([(-34, -46), (-26, -78), (4, -90), (34, -72), (36, -40), (10, -16), (0, 8), (0, 24)], 6)
        d.line("24101E", 27, *P, a=.6*a)
        d.oval("24101E", 0, 56, 17, a=.6*a)
        d.line(c, 16, *P, a=a)
        d.oval(c, 0, 56, 12, a=a)
