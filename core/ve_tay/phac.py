"""Hình phác tay — chuyển thể thuật toán của Rough.js (MIT, © Preet Shihn; xem
assets/giay_phep/roughjs_MIT.txt): đường cong Bézier lệch ngẫu nhiên có độ cong (bowing), nét đôi,
ellipse có điểm đầu/cuối chồng lên nhau (khoanh tròn), mũi tên, khung, gạch chân, gạch chéo tô (hachure).
Mọi hàm nhận `rng` (np.random.RandomState có seed) để tất định theo thời gian."""
import math

import numpy as np

DO_NHAM = 1.0      # roughness
CONG = 1.0         # bowing
LECH_MAX = 2.0     # maxRandomnessOffset (px)


def _lech(rng, x, nham=DO_NHAM, he_so=1.0):
    return rng.uniform(-x, x) * nham * he_so


def _bezier(p0, p1, p2, p3, n):
    t = np.linspace(0, 1, n)[:, None]
    return ((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * p1 + 3 * (1 - t) * t * t * p2 + (t ** 3) * p3


def duong_tho(rng, a, b, lop_phu=False, nham=DO_NHAM, cong=CONG):
    """Một lượt đường phác từ a tới b (Rough.js _line)."""
    (x1, y1), (x2, y2) = a, b
    L2 = (x1 - x2) ** 2 + (y1 - y2) ** 2
    L = math.sqrt(L2)
    gain = 1.0 if L < 200 else (0.4 if L > 500 else -0.0016668 * L + 1.233334)
    off = LECH_MAX
    if off * off * 100 > L2:
        off = L / 10
    half = off / 2
    diverge = 0.2 + rng.random_sample() * 0.2
    mdx = cong * LECH_MAX * (y2 - y1) / 200
    mdy = cong * LECH_MAX * (x1 - x2) / 200
    mdx = _lech(rng, mdx, nham, gain)
    mdy = _lech(rng, mdy, nham, gain)
    o = half if lop_phu else off
    p0 = np.array([x1 + _lech(rng, o, nham, gain), y1 + _lech(rng, o, nham, gain)])
    p1 = np.array([mdx + x1 + (x2 - x1) * diverge + _lech(rng, o, nham, gain),
                   mdy + y1 + (y2 - y1) * diverge + _lech(rng, o, nham, gain)])
    p2 = np.array([mdx + x1 + 2 * (x2 - x1) * diverge + _lech(rng, o, nham, gain),
                   mdy + y1 + 2 * (y2 - y1) * diverge + _lech(rng, o, nham, gain)])
    p3 = np.array([x2 + _lech(rng, o, nham, gain), y2 + _lech(rng, o, nham, gain)])
    return _bezier(p0, p1, p2, p3, max(8, int(L / 4)))


def duong(rng, a, b, doi=True, **kw):
    """Đường phác (mặc định nét đôi như Rough.js) -> list polyline."""
    ra = [duong_tho(rng, a, b, False, **kw)]
    if doi:
        ra.append(duong_tho(rng, a, b, True, **kw))
    return ra


def _catmull(P, n=8):
    """Đường cong qua các điểm (Rough.js dùng curve Catmull–Rom cho ellipse)."""
    P = np.asarray(P, float)
    out = [P[1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        b1 = p1 + (p2 - p0) / 6
        b2 = p2 - (p3 - p1) / 6
        out.append(_bezier(p1, b1, b2, p2, n)[1:])
    return np.vstack([np.atleast_2d(o) for o in out])


def ellipse(rng, c, rx, ry, chong=None, nham=DO_NHAM, buoc=9):
    """Khoanh ellipse một nét, điểm đầu và cuối CHỒNG lên nhau (như bút khoanh tay)."""
    cx, cy = c
    chong = (math.pi / 4 + rng.random_sample() * 0.35) if chong is None else chong
    n = int(math.ceil(max(buoc, buoc / math.sqrt(200) * math.sqrt(2 * math.pi * math.sqrt((rx * rx + ry * ry) / 2)))))
    inc = 2 * math.pi / n
    rx2 = rx + _lech(rng, rx * 0.05, nham)
    ry2 = ry + _lech(rng, ry * 0.05, nham)
    goc0 = rng.uniform(0, 2 * math.pi)
    lech = 1.0 * nham
    P = [[cx + 0.9 * rx2 * math.cos(goc0 - inc), cy + 0.9 * ry2 * math.sin(goc0 - inc)]]
    g = goc0
    while g < goc0 + 2 * math.pi + chong:
        k = 1 + _lech(rng, 0.04, nham)
        P.append([cx + rx2 * k * math.cos(g) + _lech(rng, lech), cy + ry2 * k * math.sin(g) + _lech(rng, lech)])
        g += inc
    P.append([cx + rx2 * 1.02 * math.cos(g), cy + ry2 * 1.02 * math.sin(g)])
    P.append([cx + rx2 * 1.04 * math.cos(g + inc * 0.6), cy + ry2 * 1.04 * math.sin(g + inc * 0.6)])
    return [_catmull(P)]


def khung(rng, x0, y0, x1, y1, doi=False):
    """Khung chữ nhật phác: 4 cạnh, góc hơi lố."""
    ra = []
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        ra += duong(rng, a, b, doi)
    return ra


def gach_chan(rng, x0, x1, y, song=False):
    """Gạch chân: một nét hơi cong (song=True -> lượn 2 nhịp như bút dạ)."""
    if not song:
        return duong(rng, (x0, y), (x1, y), doi=False)
    t = np.linspace(0, 1, 60)
    P = np.column_stack([x0 + (x1 - x0) * t, y + 6 * np.sin(t * 2 * math.pi * 2 + rng.uniform(0, 1))])
    return [P]


def mui_ten(rng, a, b, dau=None, cong_than=0.18):
    """Mũi tên phác: thân cong nhẹ (một nét) rồi 2 nét đầu mũi tên."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    L = math.hypot(*d)
    n = np.array([-d[1], d[0]]) / max(L, 1e-9)
    giua = (a + b) / 2 + n * L * cong_than * (0.7 + 0.6 * rng.random_sample())
    than = _bezier(a, a + (giua - a) * 1.2, b + (giua - b) * 0.6, b, max(12, int(L / 4)))
    than += rng.normal(0, 0.4, than.shape)
    than[0], than[-1] = a, b
    huong = than[-1] - than[-4]
    huong /= max(np.hypot(*huong), 1e-9)
    dau = dau or min(max(0.14 * L, 18.0), 42.0)
    ra = [than]
    for s in (1, -1):
        g = math.radians(27 + rng.uniform(-4, 4)) * s
        c, si = math.cos(g), math.sin(g)
        v = -np.array([huong[0] * c - huong[1] * si, huong[0] * si + huong[1] * c])
        ra.append(duong_tho(rng, b, b + v * dau * rng.uniform(0.9, 1.1), nham=0.4))
    return ra


def hachure(mask, x0, y0, goc_do=-41.0, khoang=12.0, gop=True):
    """Gạch chéo tô vùng: các đường song song góc `goc_do`, cắt theo mặt nạ (toạ độ bảng, gốc x0,y0).
    gop=True: nối các đoạn kề thành một nét zíc-zắc liền (bút dạ quét qua lại)."""
    h, w = mask.shape
    g = math.radians(goc_do)
    u = np.array([math.cos(g), math.sin(g)])                # hướng đường
    v = np.array([-u[1], u[0]])                             # hướng xếp đường
    goc = np.array([[0, 0], [w, 0], [0, h], [w, h]], float)
    pv, pu = goc @ v, goc @ u
    doan = []
    for j, o in enumerate(np.arange(pv.min() + khoang / 2, pv.max(), khoang)):
        t = np.arange(pu.min(), pu.max(), 1.0)
        P = o * v + t[:, None] * u
        xi, yi = np.round(P[:, 0]).astype(int), np.round(P[:, 1]).astype(int)
        ok = (xi >= 0) & (xi < w) & (yi >= 0) & (yi < h)
        trong = np.zeros(len(t), bool)
        trong[ok] = mask[yi[ok], xi[ok]]
        d = np.diff(np.concatenate([[0], trong.astype(int), [0]]))
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            if e - s >= 2:
                seg = P[[s, e - 1]] + [x0, y0]
                doan.append((j, seg if j % 2 == 0 else seg[::-1]))
    if not gop:
        return [s for _, s in doan]
    ra, cur, j_cu = [], None, None
    for j, s in doan:
        if cur is not None and j == j_cu + 1 and np.hypot(*(s[0] - cur[-1])) < 2.6 * khoang:
            cur = np.vstack([cur, s])
        else:
            if cur is not None:
                ra.append(cur)
            cur = s.copy()
        j_cu = j
    if cur is not None:
        ra.append(cur)
    return ra
