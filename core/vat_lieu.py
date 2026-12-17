"""VẬT LIỆU cho Mesh3D: mỗi vật có DẢI MÀU (tối → giữa → sáng, đã lệch sắc kiểu hoạ sĩ) thay cho một màu phẳng.

    m.draw(ca_than(), xform=X, vat_lieu="vay_ca")                       # vật liệu có sẵn
    m.draw(manh, xform=X, vat_lieu=VatLieu("cam", bong=0.6, lech=0.15, seed=i))
    m.draw(rong, vat_lieu=vat_lieu("rong", lech=0.1, seed=i))           # có sẵn + chỉnh

Quy tắc dải màu (OKLCH, xem core/bang_mau.py):
- vùng tối: L giảm, sắc ngả về LẠNH (xanh tím, H≈265°), độ đậm tăng nhẹ — bóng không phải "đen đi" mà "lạnh đi";
- vùng sáng: L tăng, sắc ngả về ẤM (vàng, H≈80°), độ đậm giảm — chỗ đèn chiếu vào "hửng" lên;
- `tuong_phan` (0..1.5) điều khiển độ giãn của dải; 1 = mặc định.
Chuyển màu trên cùng một vật: `b` = màu ở đầu kia, `truc` = trục trong toạ độ vật, `doan` = (tu, den) trên trục.
Vân bề mặt: van = "dom" | "det" (vải) | "xuoc" | "vay"; van_k cường độ, van_tan tần số (lần/mét).
Lệch theo cá thể: lech 0..1 + seed → mỗi bản sao khác màu nhẹ, vẫn tất định (render lại ra y hệt).
"""
import math
from dataclasses import dataclass, replace
from functools import lru_cache

from . import bang_mau as bm

# ---------------------------------------------------------------- màu gốc có tên (OKLCH: L, C, H)
GOC = {
    "trang": (0.96, 0.005, 250), "trang_kem": (0.94, 0.045, 92), "kem": (0.90, 0.06, 85),
    "xam": (0.62, 0.012, 250), "xam_dam": (0.42, 0.015, 255), "den": (0.24, 0.012, 260),
    "bac": (0.80, 0.012, 240), "vang_kim": (0.80, 0.13, 85),
    "do": (0.58, 0.21, 27), "hong": (0.74, 0.13, 5), "cam": (0.72, 0.18, 50), "nau": (0.45, 0.07, 55),
    "go": (0.55, 0.08, 62), "vang": (0.87, 0.16, 95), "vang_luc": (0.86, 0.18, 118),
    "xanh_la": (0.74, 0.19, 145), "la_dam": (0.48, 0.12, 150), "xanh_ngoc": (0.76, 0.11, 192),
    "xanh_lam": (0.70, 0.14, 238), "xanh_troi": (0.82, 0.08, 230), "cham": (0.40, 0.13, 266),
    "tim": (0.56, 0.17, 302), "be_tong": (0.66, 0.012, 85), "bun": (0.36, 0.045, 60),
}
LANH, AM = 265.0, 80.0


def _goc_lch(c):
    """Chuỗi tên | (L, C, H) gắn cờ qua lch() | (r, g, b) 0..1 (kiểu color= cũ, > 1 = phát sáng)."""
    if isinstance(c, str):
        return GOC[c], 0.0
    if isinstance(c, LCH):
        return (c.L, c.C, c.H), 0.0
    r, g, b = (float(v) for v in c[:3])
    m = max(r, g, b, 1e-6)
    phat = max(0.0, m - 1.0)
    if m > 1.0:
        r, g, b = r / m, g / m, b / m
    return bm.tuyen_tinh_sang_oklch(*(bm.tuyen_tinh_tu_srgb(min(1.0, max(0.0, v))) for v in (r, g, b))), phat


@dataclass(frozen=True)
class LCH:
    L: float
    C: float
    H: float


def lch(L, C, H):
    """Màu gốc khai bằng OKLCH (L 0..1, C ~0..0.3, H độ)."""
    return LCH(float(L), float(C), float(H))


def _xoay(H, dich, toi_da):
    d = ((dich - H + 540.0) % 360.0) - 180.0
    return (H + max(-toi_da, min(toi_da, d))) % 360.0


def _srgb(L, C, H):
    return tuple(v / 255.0 for v in bm.oklch_sang_srgb8(L, C, H))


@lru_cache(maxsize=4096)
def day_mau(L, C, H, tuong_phan=1.0):
    """(tối, giữa, sáng) giá trị hiển thị 0..1 từ màu gốc OKLCH."""
    s = tuong_phan
    xam = C < 0.02                                       # màu xám: lệch sắc ít, chỉ nhuốm nhẹ
    toi = (L * (1 - 0.48 * s), C * (1.05 if not xam else 1.0) + (0.0 if not xam else 0.012 * s),
           _xoay(H, LANH, (26.0 if not xam else 180.0) * s))
    sang = (L + (1 - L) * 0.5 * s, C * 0.78 + (0.0 if not xam else 0.01 * s), _xoay(H, AM, (14.0 if not xam else 180.0) * s))
    return _srgb(*toi), _srgb(L, C, H), _srgb(*sang)


def _bam(seed, k):
    v = math.sin(seed * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


@dataclass(frozen=True)
class VatLieu:
    goc: object = "xam"
    b: object = None
    truc: tuple = (0.0, 1.0, 0.0)
    doan: tuple = (-0.5, 0.5)
    bong: float = 0.4          # độ nhẵn
    kim: float = 0.0           # kim loại
    thau: float = 0.0          # ánh sáng thấm (vật mềm, sinh học)
    vien: float = 0.3          # ánh viền
    phat: float = 0.0          # tự phát sáng
    van: str = ""              # "", "dom", "det", "xuoc", "vay"
    van_k: float = 0.0
    van_tan: float = 4.0
    tuong_phan: float = 1.0
    lech: float = 0.0
    seed: int = 0

    def chinh(self, **kw):
        return replace(self, **kw)

    def uniform(self):
        """Giá trị gửi shader (tính một lần, có cache)."""
        return _uniform(self)


VAN = {"": 0, "dom": 1, "det": 2, "xuoc": 3, "vay": 4}


def _lech(lch_, vl, k0):
    if vl.lech <= 0:
        return lch_
    L, C, H = lch_
    s = vl.seed
    return (L + 0.07 * vl.lech * (2 * _bam(s, k0) - 1), max(0.0, C * (1 + 0.35 * vl.lech * (2 * _bam(s, k0 + 1) - 1))),
            (H + 22.0 * vl.lech * (2 * _bam(s, k0 + 2) - 1)) % 360)


@lru_cache(maxsize=4096)
def _uniform(vl):
    (a, phat_a) = _goc_lch(vl.goc)
    a = _lech(a, vl, 1)
    A = day_mau(*(round(v, 4) for v in a), vl.tuong_phan)
    if vl.b is not None:
        b, _ = _goc_lch(vl.b)
        B = day_mau(*(round(v, 4) for v in _lech(b, vl, 1)), vl.tuong_phan)
        truc = (*vl.truc, 1.0)
    else:
        B, truc = A, (0.0, 1.0, 0.0, 0.0)
    return dict(a_toi=A[0], a_giua=A[1], a_sang=A[2], b_toi=B[0], b_giua=B[1], b_sang=B[2],
                vl_truc=tuple(float(v) for v in truc), vl_doan=tuple(float(v) for v in vl.doan),
                vl_bong=float(vl.bong), vl_kim=float(vl.kim), vl_thau=float(vl.thau), vl_vien=float(vl.vien),
                vl_phat=float(vl.phat + phat_a), vl_van=VAN[vl.van], vl_van_k=float(vl.van_k),
                vl_van_tan=float(vl.van_tan))


# ---------------------------------------------------------------- thư viện vật liệu
V = VatLieu
VAT_LIEU = {
    # sinh học, mềm: thấm sáng + viền
    "vay_ca": V(lch(0.52, 0.045, 232), b=lch(0.90, 0.02, 90), truc=(0, -1, 0), doan=(-0.14, 0.12), bong=0.75,
                kim=0.35, vien=0.55, thau=0.2, van="vay", van_k=0.18, van_tan=14),
    "te_bao_xanh": V("xanh_la", bong=0.55, thau=0.85, vien=0.7, van="dom", van_k=0.18, van_tan=6),
    "te_bao_vang": V("vang_luc", bong=0.55, thau=0.85, vien=0.7, van="dom", van_k=0.18, van_tan=6),
    "hong_cau": V(lch(0.50, 0.19, 25), b=lch(0.66, 0.17, 18), truc=(0, 1, 0), doan=(0.0, 0.25), bong=0.5,
                  thau=0.6, vien=0.5),
    "rong": V("la_dam", b=lch(0.80, 0.17, 128), truc=(0, 1, 0), doan=(0.0, 1.8), bong=0.35, thau=0.75, vien=0.45),
    "la_cay": V("xanh_la", b=lch(0.80, 0.16, 120), bong=0.5, thau=0.7, vien=0.4, van="dom", van_k=0.1),
    "da": V(lch(0.76, 0.07, 52), bong=0.35, thau=0.8, vien=0.35),
    "tinh_bot": V("trang_kem", bong=0.35, thau=0.55, vien=0.35, van="dom", van_k=0.12, van_tan=9),
    "com": V("trang_kem", bong=0.45, thau=0.6, vien=0.3),
    # nhân tạo
    "nhua_cam": V("cam", bong=0.62, vien=0.3, van="xuoc", van_k=0.12, van_tan=3),
    "nhua_trang": V(lch(0.92, 0.01, 240), bong=0.65, vien=0.3, van="xuoc", van_k=0.1, van_tan=3),
    "nhua_xanh": V("xanh_lam", bong=0.62, vien=0.3),
    "vai_jean": V(lch(0.46, 0.10, 258), bong=0.12, vien=0.25, van="det", van_k=0.55, van_tan=7),
    "kim_loai": V("bac", bong=0.85, kim=0.9, vien=0.4),
    "kim_loai_xuoc": V("bac", bong=0.6, kim=0.85, vien=0.35, van="xuoc", van_k=0.25, van_tan=4),
    "thep_toi": V("xam_dam", bong=0.7, kim=0.8, vien=0.35),
    "dong": V(lch(0.70, 0.11, 55), bong=0.8, kim=0.9, vien=0.4),
    "su_trang": V(lch(0.93, 0.012, 240), bong=0.9, vien=0.3),
    "thuy_tinh": V("xanh_troi", bong=0.95, vien=0.9, tuong_phan=0.6),
    "go": V("go", bong=0.25, vien=0.2, van="xuoc", van_k=0.3, van_tan=2),
    # xây dựng, tự nhiên
    "be_tong": V("be_tong", bong=0.08, vien=0.15, van="dom", van_k=0.35, van_tan=3),
    "tuong_xuong": V(lch(0.60, 0.018, 245), bong=0.15, vien=0.2, van="dom", van_k=0.18, van_tan=2),
    "mai_ton": V(lch(0.44, 0.02, 250), bong=0.5, kim=0.4, vien=0.3, van="xuoc", van_k=0.2, van_tan=6),
    "bun": V("bun", b=lch(0.28, 0.035, 60), truc=(0, -1, 0), doan=(-0.3, 0.4), bong=0.05, vien=0.1,
             van="dom", van_k=0.5, van_tan=2.5),
    "mat_nuoc": V(lch(0.45, 0.06, 200), bong=0.95, kim=0.3, vien=0.6),
    "nuoc_ban": V(lch(0.22, 0.02, 120), bong=0.9, kim=0.2, vien=0.4),
    "phat_sang": V("vang", phat=1.0, vien=0.0),
}


def vat_lieu(ten_hoac_vl, **chinh):
    """Lấy vật liệu (tên trong VAT_LIEU | tên màu gốc GOC | VatLieu) rồi chỉnh tham số."""
    v = ten_hoac_vl
    if isinstance(v, str):
        v = VAT_LIEU[v] if v in VAT_LIEU else VatLieu(v)
    if not isinstance(v, VatLieu):
        v = VatLieu(v)
    return v.chinh(**chinh) if chinh else v


def tu_mau(color, metal=0.0):
    """color= cũ (r, g, b 0..1) -> vật liệu tương đương (dùng khi cảnh có bộ đèn nhưng gọi draw kiểu cũ)."""
    return VatLieu(tuple(float(c) for c in color), bong=0.35 + 0.5 * metal, kim=0.8 * metal)
