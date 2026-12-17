"""Nét vẽ tay: polyline có thứ tự + bán kính + màu; lịch thời gian theo độ dài (px/s), easing đầu/cuối nét,
nhấc bút giữa các nét; bản ghi con nhộng (LINE) dạng mảng numpy cho GPU (Layer.ghi / Layer.mat_na).

Toạ độ "bảng" = pixel khung 1080×1920 trước máy quay 2D (BangVe đổi sang màn hình)."""
import math
import zlib

import numpy as np

from ..engine import LINE

BUOC = 2.5            # px giữa hai điểm mẫu trên nét
TANG_TOC = 0.15       # phần nét dùng để tăng/giảm tốc (hồ sơ vận tốc hình thang)


def hat(*a):
    """Hạt giống cố định từ tham số (cùng lời gọi -> cùng rung tay)."""
    return zlib.crc32(repr(a).encode("utf-8")) & 0x7FFFFFFF


def lay_mau_deu(P, buoc=BUOC):
    P = np.asarray(P, float).reshape(-1, 2)
    if len(P) < 2:
        return P.copy()
    d = np.hypot(*np.diff(P, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(d)])
    if s[-1] < 1e-6:
        return P[:1].copy()
    n = max(2, int(math.ceil(s[-1] / buoc)) + 1)
    t = np.linspace(0.0, s[-1], n)
    return np.stack([np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])], 1)


def rung_tay(P, seed, bien=0.7, buoc_song=80.0):
    """Lệch vuông góc tần số thấp (tổng 2 sóng sin pha ngẫu nhiên) — tay người không kẻ thẳng tuyệt đối."""
    if len(P) < 3 or bien <= 0:
        return P
    rng = np.random.RandomState(seed)
    d = np.hypot(*np.diff(P, axis=0).T)
    s = np.concatenate([[0.0], np.cumsum(d)])
    f1, f2 = rng.uniform(0.7, 1.3, 2) * 2 * math.pi / buoc_song
    p1, p2 = rng.uniform(0, 2 * math.pi, 2)
    lech = bien * (0.65 * np.sin(f1 * s + p1) + 0.35 * np.sin(2.3 * f2 * s + p2))
    lech *= np.minimum(1.0, np.minimum(s, s[-1] - s) / 6.0)          # đầu/cuối nét không lệch (khớp nét nối)
    t = np.gradient(P, axis=0)
    t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]
    return P + np.stack([-t[:, 1], t[:, 0]], 1) * lech[:, None]


def dong_toc(x):
    """0..1 -> 0..1, vận tốc hình thang: tăng tốc TANG_TOC đầu, giảm tốc TANG_TOC cuối."""
    a = TANG_TOC
    v = 1.0 / (1.0 - a)
    x = min(max(x, 0.0), 1.0)
    if x < a:
        return v * x * x / (2 * a)
    if x > 1 - a:
        y = 1 - x
        return 1 - v * y * y / (2 * a)
    return v * (x - a / 2)


def in_out_cubic(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


class Net:
    """Một nét liền (bút chạm giấy từ đầu tới cuối). mau None = nét mặt nạ (lộ ảnh), có mau = nét mực."""
    __slots__ = ("P", "s", "dai", "r", "mau")

    def __init__(self, P, r, mau=None, buoc=BUOC):
        self.P = lay_mau_deu(P, buoc)
        d = np.hypot(*np.diff(self.P, axis=0).T) if len(self.P) > 1 else np.zeros(0)
        self.s = np.concatenate([[0.0], np.cumsum(d)])
        self.dai = float(self.s[-1])
        self.r = float(r)
        self.mau = mau

    def diem(self, k):
        if len(self.P) == 1 or self.dai <= 0:
            return self.P[0]
        L = k * self.dai
        return np.array([np.interp(L, self.s, self.P[:, 0]), np.interp(L, self.s, self.P[:, 1])])

    def phan(self, k):
        """Các điểm từ đầu nét tới tiến độ k (0..1), điểm cuối nội suy đúng đầu bút."""
        if k >= 1.0 or len(self.P) == 1:
            return self.P
        L = k * self.dai
        i = int(np.searchsorted(self.s, L, side="right"))
        return np.vstack([self.P[:max(i, 1)], self.diem(k)[None]])


def ban_ghi(P, r, mau, a=1.0):
    """Polyline màn hình -> mảng N×12 con nhộng (cùng định dạng Layer.put(LINE...))."""
    P = np.asarray(P, np.float32)
    if len(P) == 1:
        P = np.vstack([P, P])
    p0, p1 = P[:-1], P[1:]
    d = p1 - p0
    half = np.hypot(d[:, 0], d[:, 1]) / 2
    rec = np.empty((len(p0), 12), np.float32)
    rec[:, 0:2] = (p0 + p1) / 2
    rec[:, 2] = half + r + 1
    rec[:, 3] = r + 1
    rec[:, 4:7] = mau
    rec[:, 7] = a
    rec[:, 8] = LINE
    rec[:, 9] = np.arctan2(d[:, 1], d[:, 0])
    rec[:, 10] = half
    rec[:, 11] = r
    return rec


class Lich:
    """Lịch vẽ một mục: nét i bắt đầu lúc bat[i], kéo dài dai_t[i]; nhấc bút giữa các nét (cung, nhanh).
    toc_do: px/s theo toạ độ bảng; dur: ép tổng thời gian (tua nhanh / chậm) nếu có."""

    def __init__(self, nets, t0, toc_do=900.0, dur=None):
        self.nets = nets
        n = len(nets)
        dai = np.array([max(nt.dai, 1.0) for nt in nets], float)
        ve = np.maximum(dai / toc_do, 0.035)
        nhac = np.zeros(n)
        for i in range(1, n):
            d = float(np.hypot(*(nets[i].P[0] - nets[i - 1].P[-1])))
            nhac[i] = 0.0 if d < 2.5 else min(max(0.05 + d / 2600.0, 0.07), 0.3)
        tong = float(ve.sum() + nhac.sum())
        k = (dur / tong) if (dur and tong > 0) else 1.0
        self.ve, self.nhac = ve * k, nhac * k
        self.bat = t0 + np.cumsum(self.nhac) + np.concatenate([[0.0], np.cumsum(self.ve)[:-1]])
        self.t0 = float(t0)
        self.t1 = float(self.bat[-1] + self.ve[-1]) if n else float(t0)

    def tien_do(self, u):
        """-> mảng tiến độ 0..1 của từng nét tại u."""
        x = (u - self.bat) / self.ve
        return np.array([dong_toc(v) if 0 < v < 1 else float(v >= 1) for v in x])

    def but(self, u):
        """Đầu bút tại u -> (điểm bảng, độ nhấc 0..1) hoặc None ngoài [t0, t1]."""
        if u < self.t0 or u > self.t1 or not self.nets:
            return None
        i = int(np.searchsorted(self.bat, u, side="right")) - 1
        if i < 0:
            return self.nets[0].P[0], 0.0
        x = (u - self.bat[i]) / self.ve[i]
        if x <= 1.0:
            return self.nets[i].diem(dong_toc(x)), 0.0
        if i + 1 >= len(self.nets):
            return self.nets[i].P[-1], 0.0
        # đang nhấc bút sang nét i+1
        a, b = self.nets[i].P[-1], self.nets[i + 1].P[0]
        x = (u - self.bat[i] - self.ve[i]) / max(self.nhac[i + 1], 1e-6)
        return cung(a, b, x), math.sin(math.pi * min(max(x, 0), 1))


def cung(a, b, x, cao=0.12):
    """Điểm trên cung từ a tới b (tay nhấc lên đi theo cung, vồng lên phía trên)."""
    e = in_out_cubic(x)
    a, b = np.asarray(a, float), np.asarray(b, float)
    p = a + (b - a) * e
    d = b - a
    L = math.hypot(*d)
    if L < 1e-6:
        return p
    nrm = np.array([d[1], -d[0]]) / L
    if nrm[1] > 0:
        nrm = -nrm
    return p + nrm * L * cao * math.sin(math.pi * e)


# ------------------------------------------------------------------ xương ảnh nhị phân -> polyline
_N8 = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))


def lan_xuong(sk, cat_gai=0.0):
    """Ảnh xương (bool, 1 px) -> danh sách polyline (k×2, toạ độ x,y pixel). Gom điểm giao thành 1 nút,
    mỗi nhánh nối tới tâm nút; bỏ gai cụt ngắn hơn `cat_gai` px."""
    from scipy import ndimage
    sk = np.asarray(sk, bool)
    if not sk.any():
        return []
    k = np.ones((3, 3), int)
    k[1, 1] = 0
    bac = ndimage.convolve(sk.astype(int), k, mode="constant") * sk
    giao = sk & (bac >= 3)
    nhan_giao, so_giao = ndimage.label(giao, structure=np.ones((3, 3)))
    tam = ndimage.center_of_mass(giao, nhan_giao, range(1, so_giao + 1)) if so_giao else []
    canh = sk & ~giao
    nhan, so = ndimage.label(canh, structure=np.ones((3, 3)))
    H, Wd = sk.shape
    duong = []
    if so == 0:
        return [np.array([[c[1], c[0]]]) for c in tam]
    vung = ndimage.find_objects(nhan)
    for idx in range(1, so + 1):
        sl = vung[idx - 1]
        ys, xs = np.nonzero(nhan[sl] == idx)
        ys, xs = ys + sl[0].start, xs + sl[1].start
        diem = set(zip(ys.tolist(), xs.tolist()))

        def ke(p):
            return [(p[0] + dy, p[1] + dx) for dy, dx in _N8 if (p[0] + dy, p[1] + dx) in diem]

        dau = [p for p in diem if len(ke(p)) <= 1]
        p = min(dau) if dau else min(diem)
        thu_tu, da = [p], {p}
        while True:
            nb = [q for q in ke(p) if q not in da]
            if not nb:
                break
            nb.sort(key=lambda q: abs(q[0] - p[0]) + abs(q[1] - p[1]))       # ưu tiên láng giềng 4 hướng
            p = nb[0]
            thu_tu.append(p)
            da.add(p)
        P = [[x, y] for y, x in thu_tu]
        # nối hai đầu nhánh vào tâm nút giao kề bên
        hai_dau = []
        for j, q in ((0, thu_tu[0]), (-1, thu_tu[-1])):
            lab = 0
            for dy, dx in _N8:
                y, x = q[0] + dy, q[1] + dx
                if 0 <= y < H and 0 <= x < Wd and nhan_giao[y, x]:
                    lab = nhan_giao[y, x]
                    break
            hai_dau.append(lab)
        if hai_dau[0]:
            c = tam[hai_dau[0] - 1]
            P.insert(0, [c[1], c[0]])
        if hai_dau[1]:
            c = tam[hai_dau[1] - 1]
            P.append([c[1], c[0]])
        P = np.asarray(P, float)
        dai = float(np.hypot(*np.diff(P, axis=0).T).sum()) if len(P) > 1 else 0.0
        cut = (not hai_dau[0]) != (not hai_dau[1])          # một đầu cụt, một đầu nối nút: có thể là gai
        if cut and dai < cat_gai:
            continue
        if len(thu_tu) == 1 and not any(hai_dau) and cat_gai > 0:
            continue
        duong.append(P)
    da_noi = {i + 1 for i in range(so_giao)}
    for i in range(so_giao):                                  # nút giao không có nhánh nào (chấm nhỏ)
        if not any(len(d) and np.allclose(d[0], [tam[i][1], tam[i][0]]) for d in duong) and \
                not any(np.allclose(d[-1], [tam[i][1], tam[i][0]]) for d in duong):
            da_noi.discard(i + 1)
            duong.append(np.array([[tam[i][1], tam[i][0]]]))
    return duong


def don_gian(P, eps=0.6):
    """Ramer–Douglas–Peucker."""
    P = np.asarray(P, float)
    if len(P) < 3:
        return P
    a, b = P[0], P[-1]
    d = b - a
    L = math.hypot(*d)
    if L < 1e-9:
        dist = np.hypot(*(P - a).T)
    else:
        dist = np.abs(d[0] * (P[:, 1] - a[1]) - d[1] * (P[:, 0] - a[0])) / L
    i = int(np.argmax(dist))
    if dist[i] <= eps:
        return np.vstack([a, b])
    return np.vstack([don_gian(P[:i + 1], eps)[:-1], don_gian(P[i:], eps)])


def lam_muot(P, lan=2):
    """Chaikin, giữ hai đầu."""
    P = np.asarray(P, float)
    for _ in range(lan):
        if len(P) < 3:
            return P
        q = 0.75 * P[:-1] + 0.25 * P[1:]
        r = 0.25 * P[:-1] + 0.75 * P[1:]
        P = np.vstack([P[:1], np.stack([q, r], 1).reshape(-1, 2), P[-1:]])
    return P


def sap_gan_nhat(duong, bat_dau, uu_tien=None):
    """Thứ tự tham lam: nét kế là nét có một đầu gần bút nhất; đảo chiều để bắt đầu ở đầu gần.
    uu_tien(P0) -> điểm số cho nét đầu tiên (nhỏ = vẽ trước)."""
    con = [np.asarray(d, float) for d in duong if len(d)]
    ra = []
    p = np.asarray(bat_dau, float)
    if uu_tien is not None and con:
        best = min(range(len(con)), key=lambda i: min(uu_tien(con[i][0]), uu_tien(con[i][-1])))
        d = con.pop(best)
        if uu_tien(d[-1]) < uu_tien(d[0]):
            d = d[::-1]
        ra.append(d)
        p = d[-1]
    while con:
        dist = [min(np.hypot(*(d[0] - p)), np.hypot(*(d[-1] - p))) for d in con]
        i = int(np.argmin(dist))
        d = con.pop(i)
        if np.hypot(*(d[-1] - p)) < np.hypot(*(d[0] - p)):
            d = d[::-1]
        ra.append(d)
        p = d[-1]
    return ra
