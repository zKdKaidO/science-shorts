"""BỘ ĐÈN cho Mesh3D: đèn có màu (chính, phụ, viền) + trời/đất + sương theo nền, thay đèn trắng cố định.

    ANH_SANG = "duoi_nuoc"                     # video.py: bộ đèn mặc định cho mọi Mesh3D của video
    m.anh_sang("duoi_nuoc", t=u)               # trong khung: chọn bộ đèn (t = thời gian cho vân nước)
    m.anh_sang(pha("nang_trua", "duoi_nuoc", k), nang=1 - duc)   # chuyển dần giữa hai bộ, giảm cường độ

Có bộ đèn thì mọi lệnh draw của Mesh3D đó dùng nhánh vật liệu (color= cũ tự đổi sang VatLieu).
Không có bộ đèn và không có vat_lieu= -> công thức cũ (video cũ giống hệt từng bit).
Màu đèn: tên nhiệt độ màu `K(3200)` (ấm) … `K(9000)` (lạnh) hoặc (r, g, b) giá trị hiển thị.
Hướng đèn: vector TỚI đèn trong toạ độ thế giới (x phải, y lên, z về phía máy quay).
"""
import math
from dataclasses import dataclass, field, replace
from functools import lru_cache


@lru_cache(maxsize=256)
def K(kelvin, cuong_do=1.0):
    """Màu nguồn sáng theo nhiệt độ màu (xấp xỉ Tanner Helland), chuẩn hoá độ chói ~1, nhân cường độ."""
    t = kelvin / 100.0
    if t <= 66:
        r = 255.0
        g = 99.4708025861 * math.log(t) - 161.1195681661
        b = 0.0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307
    else:
        r = 329.698727446 * (t - 60) ** -0.1332047592
        g = 288.1221695283 * (t - 60) ** -0.0755148492
        b = 255.0
    c = [min(255.0, max(0.0, v)) / 255.0 for v in (r, g, b)]
    y = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    return tuple(v / y * cuong_do for v in c)


def _nhan(c, k):
    return tuple(v * k for v in c)


@dataclass(frozen=True)
class Den:
    huong: tuple = (-0.4, 0.8, 0.5)   # hướng TỚI đèn (đèn hướng) hoặc vị trí (đèn điểm)
    mau: tuple = (1.0, 1.0, 1.0)
    diem: bool = False
    tam: float = 4.0                   # đèn điểm: bán kính tắt dần


@dataclass(frozen=True)
class BoDen:
    den: tuple = ()
    troi: tuple = (0.30, 0.32, 0.38)
    dat: tuple = (0.10, 0.09, 0.09)
    suong: tuple = None                # None = màu nền của chủ đề (hoặc nền cũ)
    suong_k: float = 0.6
    van_nuoc: float = 0.0
    t: float = 0.0

    def chinh(self, **kw):
        return replace(self, **kw)

    def uniform(self):
        den = list(self.den)[:4]
        vt = [(*d.huong, 1.0 if d.diem else 0.0) for d in den] + [(0.0, 1.0, 0.0, 0.0)] * (4 - len(den))
        mau = [tuple(d.mau) for d in den] + [(0.0, 0.0, 0.0)] * (4 - len(den))
        tam = [float(d.tam) for d in den] + [1.0] * (4 - len(den))
        return dict(so_den=len(den), den_vt=vt, den_mau=mau, den_tam=tam, troi=tuple(self.troi), dat=tuple(self.dat),
                    mau_suong=tuple(self.suong if self.suong is not None else _suong_nen()),
                    suong_k=float(self.suong_k), van_nuoc=float(self.van_nuoc), t_anh=float(self.t))


def _suong_nen():
    """Sương ngả về màu nền: chủ đề đang dùng (nen_0) hoặc nền tối cũ."""
    from . import bang_mau
    if bang_mau.dang_dung():
        return tuple(v / 255.0 for v in bang_mau.mau("nen_0"))
    return (0.03, 0.04, 0.09)


D = Den
BO_DEN = {
    # đèn chính ấm + phụ lạnh + viền trắng: hợp vật thể, phân tử, sản phẩm
    "studio": BoDen((D((-0.55, 0.75, 0.6), K(5200, 0.85)), D((0.75, 0.15, 0.5), K(9000, 0.28)),
                     D((0.25, 0.45, -1.0), K(6500, 0.75))), troi=(0.26, 0.28, 0.34), dat=(0.09, 0.08, 0.08)),
    "nang_trua": BoDen((D((-0.3, 1.0, 0.35), K(5600, 1.0)), D((0.4, 0.3, -0.8), K(7000, 0.3))),
                       troi=(0.28, 0.38, 0.55), dat=(0.20, 0.16, 0.10), suong_k=0.45),
    "hoang_hon": BoDen((D((-1.0, 0.22, 0.25), K(2400, 1.05)), D((0.8, 0.4, 0.4), (0.22, 0.20, 0.45)),
                        D((0.6, 0.3, -1.0), (0.95, 0.45, 0.55))), troi=(0.20, 0.17, 0.32), dat=(0.14, 0.08, 0.07)),
    "duoi_nuoc": BoDen((D((0.15, 1.0, 0.2), (0.55, 0.98, 0.92)), D((-0.4, -0.3, 0.6), (0.06, 0.20, 0.24)),
                        D((0.3, 0.5, -1.0), (0.35, 0.85, 0.9))), troi=(0.10, 0.27, 0.32), dat=(0.03, 0.07, 0.08),
                       suong=(0.04, 0.16, 0.19), suong_k=0.75, van_nuoc=0.9),
    "nuoc_duc": BoDen((D((0.1, 1.0, 0.2), (0.45, 0.50, 0.30)), D((0.3, 0.5, -1.0), (0.25, 0.28, 0.15))),
                      troi=(0.10, 0.11, 0.07), dat=(0.04, 0.04, 0.03), suong=(0.05, 0.06, 0.04), suong_k=0.85,
                      van_nuoc=0.3),
    "dem_thanh_pho": BoDen((D((0.45, 0.8, 0.3), K(9500, 0.45)), D((-0.6, 0.2, 0.8), K(2700, 0.6)),
                            D((0.3, 0.3, -1.0), (0.55, 0.30, 0.85))), troi=(0.06, 0.07, 0.14), dat=(0.06, 0.05, 0.04)),
    "phong_thi_nghiem": BoDen((D((-0.2, 1.0, 0.6), K(6500, 0.85)), D((0.8, 0.3, 0.4), K(7500, 0.3)),
                               D((0.0, 0.4, -1.0), (0.45, 0.85, 1.0))), troi=(0.30, 0.33, 0.37), dat=(0.12, 0.12, 0.13)),
    "toi_bi_an": BoDen((D((-1.0, 0.45, 0.25), K(3800, 0.75)), D((0.6, 0.35, -1.0), K(10000, 0.8))),
                       troi=(0.05, 0.05, 0.08), dat=(0.02, 0.02, 0.03), suong_k=0.8),
    "trong_co_the": BoDen((D((-0.3, 0.8, 0.6), (1.0, 0.62, 0.52)), D((0.4, 0.3, -1.0), (1.0, 0.42, 0.38)),
                           D((0.7, -0.2, 0.5), (0.35, 0.12, 0.20))), troi=(0.24, 0.07, 0.08), dat=(0.10, 0.03, 0.04),
                          suong=(0.12, 0.02, 0.04), suong_k=0.7),
    "vu_tru": BoDen((D((-1.0, 0.3, 0.4), K(5800, 1.1)), D((0.6, 0.2, -1.0), (0.35, 0.45, 0.9))),
                    troi=(0.02, 0.02, 0.04), dat=(0.01, 0.01, 0.02), suong_k=0.3),
}


def bo_den(ten_hoac_bo, nang=1.0, t=None, **chinh):
    """Lấy bộ đèn (tên | BoDen), nhân cường độ đèn trực tiếp `nang` (0 = tắt nắng, chỉ còn ánh trời), đặt thời gian."""
    b = BO_DEN[ten_hoac_bo] if isinstance(ten_hoac_bo, str) else ten_hoac_bo
    if nang != 1.0:
        b = replace(b, den=tuple(replace(d, mau=_nhan(d.mau, nang)) for d in b.den))
    if t is not None:
        b = replace(b, t=float(t))
    return replace(b, **chinh) if chinh else b


def _tron(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def pha(a, b, k):
    """Chuyển dần từ bộ đèn a sang b (k 0..1): pha màu, hướng, trời/đất, sương, vân nước."""
    a, b = bo_den(a), bo_den(b)
    k = min(1.0, max(0.0, k))
    n = max(len(a.den), len(b.den))
    tat = Den(mau=(0.0, 0.0, 0.0))
    da = list(a.den) + [tat] * (n - len(a.den))
    db = list(b.den) + [tat] * (n - len(b.den))
    den = tuple(Den(_tron(x.huong, y.huong, k), _tron(x.mau, y.mau, k), y.diem if k > 0.5 else x.diem,
                    x.tam + (y.tam - x.tam) * k) for x, y in zip(da, db))
    sa = a.suong if a.suong is not None else _suong_nen()
    sb = b.suong if b.suong is not None else _suong_nen()
    return BoDen(den, _tron(a.troi, b.troi, k), _tron(a.dat, b.dat, k), _tron(sa, sb, k),
                 a.suong_k + (b.suong_k - a.suong_k) * k, a.van_nuoc + (b.van_nuoc - a.van_nuoc) * k, b.t)
