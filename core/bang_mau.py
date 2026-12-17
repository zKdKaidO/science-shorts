"""BẢNG MÀU OKLCH — chủ đề màu cho video mới (CHU_DE = "tin_tuc" trong video.py).

Không đặt CHU_DE thì mọi thứ giữ màu cũ (design_tokens / the_chu), video cũ không đổi.

    from core.bang_mau import mau, mau3d, chu_de
    mau("nhan_chinh")          -> (r, g, b) 0..255 của chủ đề đang dùng
    mau3d("nhan_phu")          -> (r, g, b) 0..1 cho Mesh3D / Scene3 (như C_ENERGY cũ)
    chu_de("vu_tru")           -> dict mọi màu của một chủ đề (đã kẹp gam, đã kiểm tương phản)

Không gian màu: OKLCH (Björn Ottosson 2020), L 0..1, C >= 0, H độ.
Mỗi chủ đề khai bằng OKLCH; màu ngoài gam sRGB được kẹp bằng cách giảm C (giữ L, H).
Màu chữ (chu, chu_phu, mo, tot, xau, canh_bao) tự dời L tới khi tương phản WCAG >= 4,5:1 trên cả 3 tầng nền.
"""
import math
from functools import lru_cache

# ======================================================================  chuyển đổi
def srgb_tu_tuyen_tinh(x):
    return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055


def tuyen_tinh_tu_srgb(x):
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def oklab_sang_tuyen_tinh(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def tuyen_tinh_sang_oklab(r, g, b):
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    return (0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
            1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
            0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_)


def oklch_sang_tuyen_tinh(L, C, H):
    h = math.radians(H)
    return oklab_sang_tuyen_tinh(L, C * math.cos(h), C * math.sin(h))


def tuyen_tinh_sang_oklch(r, g, b):
    L, a, bb = tuyen_tinh_sang_oklab(r, g, b)
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def trong_gam(rgb, eps=1e-6):
    return all(-eps <= v <= 1 + eps for v in rgb)


def kep_gam(L, C, H):
    """Giảm C (giữ L, H) tới khi màu nằm trong sRGB. Trả về (L, C, H) đã kẹp."""
    L = min(max(L, 0.0), 1.0)
    if trong_gam(oklch_sang_tuyen_tinh(L, C, H)):
        return L, C, H
    lo, hi = 0.0, C
    for _ in range(40):
        mid = (lo + hi) / 2
        if trong_gam(oklch_sang_tuyen_tinh(L, mid, H)):
            lo = mid
        else:
            hi = mid
    return L, lo, H


def oklch_sang_srgb8(L, C, H):
    """OKLCH -> (r, g, b) 0..255 sRGB, có kẹp gam."""
    rgb = oklch_sang_tuyen_tinh(*kep_gam(L, C, H))
    return tuple(int(round(255 * srgb_tu_tuyen_tinh(min(max(v, 0.0), 1.0)))) for v in rgb)


def srgb8_sang_oklch(c):
    return tuyen_tinh_sang_oklch(*(tuyen_tinh_tu_srgb(v / 255) for v in c[:3]))


# ======================================================================  tương phản WCAG 2.x
def do_choi(c):
    r, g, b = (tuyen_tinh_tu_srgb(v / 255) for v in c[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def tuong_phan(c1, c2):
    a, b = sorted((do_choi(c1), do_choi(c2)))
    return (b + 0.05) / (a + 0.05)


def chinh_cho_du_tuong_phan(lch, nens, muc=4.5):
    """Dời L của màu chữ (xa dần khỏi nền) tới khi tương phản với MỌI nền >= muc. -> (lch mới, số bước)."""
    L, C, H = lch
    sang = sum(do_choi(n) for n in nens) / len(nens) < 0.18          # nền tối -> chữ sáng lên
    buoc = 0
    while min(tuong_phan(oklch_sang_srgb8(L, C, H), n) for n in nens) < muc and 0.0 < L < 1.0:
        L = min(1.0, L + 0.005) if sang else max(0.0, L - 0.005)
        buoc += 1
    return (L, C, H), buoc


# ======================================================================  8 chủ đề (OKLCH)
# nen_*: 3 tầng nền (0 = nền khung, 1 = tầng giữa / quầng, 2 = bề mặt thẻ, panel).
# Nhấn L 0,65-0,80, C <= 0,17. Chữ tự chỉnh tương phản. du_lieu: 5 sắc độ cách đều 72°, cùng L.
CHU_DE = {
    "dem_khoa_hoc": dict(mo_ta="xanh đêm + cyan / hổ phách", nen=((0.17, 0.035, 262), (0.22, 0.045, 258), (0.28, 0.050, 255)),
                         nhan_chinh=(0.80, 0.13, 210), nhan_phu=(0.79, 0.15, 70), chu=(0.96, 0.010, 255),
                         chu_phu=(0.80, 0.030, 255), mo=(0.68, 0.030, 255)),
    "vu_tru": dict(mo_ta="tím than + hồng / xanh lơ", nen=((0.16, 0.045, 295), (0.21, 0.060, 298), (0.27, 0.065, 300)),
                   nhan_chinh=(0.76, 0.15, 350), nhan_phu=(0.79, 0.12, 225), chu=(0.96, 0.012, 300),
                   chu_phu=(0.81, 0.035, 300), mo=(0.69, 0.035, 300)),
    "tin_tuc": dict(mo_ta="than chì + đỏ son nhạt / kem", nen=((0.20, 0.006, 260), (0.25, 0.008, 260), (0.31, 0.010, 260)),
                    nhan_chinh=(0.67, 0.17, 25), nhan_phu=(0.80, 0.060, 80), chu=(0.97, 0.004, 90),
                    chu_phu=(0.82, 0.008, 90), mo=(0.70, 0.008, 260)),
    "kinh_te": dict(mo_ta="xanh rêu đậm + vàng đồng / xanh lá", nen=((0.20, 0.030, 165), (0.25, 0.038, 163), (0.31, 0.042, 160)),
                    nhan_chinh=(0.78, 0.12, 80), nhan_phu=(0.76, 0.15, 150), chu=(0.96, 0.010, 120),
                    chu_phu=(0.81, 0.025, 140), mo=(0.69, 0.025, 150)),
    "moi_truong": dict(mo_ta="xanh ngọc đậm + cam đất", nen=((0.21, 0.040, 190), (0.26, 0.048, 188), (0.32, 0.052, 186)),
                       nhan_chinh=(0.72, 0.13, 50), nhan_phu=(0.80, 0.10, 175), chu=(0.96, 0.010, 180),
                       chu_phu=(0.81, 0.028, 180), mo=(0.69, 0.028, 185)),
    "xa_hoi_am": dict(mo_ta="nâu ấm + san hô / kem", nen=((0.21, 0.025, 50), (0.26, 0.032, 50), (0.32, 0.036, 52)),
                      nhan_chinh=(0.74, 0.14, 30), nhan_phu=(0.80, 0.065, 75), chu=(0.97, 0.010, 80),
                      chu_phu=(0.82, 0.025, 70), mo=(0.70, 0.025, 60)),
    "cong_nghe": dict(mo_ta="đen xanh + lime / tím điện", nen=((0.15, 0.025, 240), (0.20, 0.032, 240), (0.26, 0.038, 245)),
                      nhan_chinh=(0.80, 0.17, 130), nhan_phu=(0.67, 0.17, 290), chu=(0.96, 0.008, 240),
                      chu_phu=(0.80, 0.025, 240), mo=(0.68, 0.028, 240)),
    "sang_toi_gian": dict(mo_ta="giấy sáng + mực đen + 1 nhấn", nen=((0.97, 0.008, 85), (0.94, 0.012, 85), (0.99, 0.004, 85)),
                          nhan_chinh=(0.66, 0.16, 35), nhan_phu=(0.66, 0.16, 35), chu=(0.22, 0.010, 260),
                          chu_phu=(0.42, 0.010, 260), mo=(0.50, 0.010, 260)),
}
# đúng / sai / cảnh báo: cùng sắc độ cho mọi chủ đề để người xem học một lần; L tự chỉnh theo nền
TRANG_THAI = {"tot": (0.80, 0.14, 150), "xau": (0.72, 0.15, 25), "canh_bao": (0.83, 0.14, 85)}
TEN_CHU = ("chu", "chu_phu", "mo", "tot", "xau", "canh_bao")


def _du_lieu(nhan_lch, L=0.74, C=0.13):
    H0 = nhan_lch[2]
    return [oklch_sang_srgb8(L, C, (H0 + 72 * i) % 360) for i in range(5)]


@lru_cache(maxsize=None)
def chu_de(ten):
    """Dict màu (r, g, b) 0..255 của một chủ đề + báo cáo tương phản ('_kiem')."""
    d = CHU_DE[ten]
    nens = [oklch_sang_srgb8(*n) for n in d["nen"]]
    ra = dict(ten=ten, mo_ta=d["mo_ta"], nen_0=nens[0], nen_1=nens[1], nen_2=nens[2],
              sang=do_choi(nens[0]) > 0.4)
    for k in ("nhan_chinh", "nhan_phu"):
        L, C, H = kep_gam(*d[k])
        assert 0.65 <= L <= 0.80 + 1e-9 and C <= 0.17 + 1e-9, (ten, k)
        ra[k] = oklch_sang_srgb8(L, C, H)
    kiem = {}
    for k in TEN_CHU:
        lch = d.get(k) or TRANG_THAI[k]
        if k in TRANG_THAI and ra["sang"]:
            lch = (0.50, lch[1], lch[2])                                  # nền sáng: trạng thái đậm
        lch2, buoc = chinh_cho_du_tuong_phan(kep_gam(*lch), nens)
        ra[k] = oklch_sang_srgb8(*lch2)
        kiem[k] = dict(tuong_phan_min=round(min(tuong_phan(ra[k], n) for n in nens), 2),
                       L_khai=round(lch[0], 3), L_dung=round(lch2[0], 3), chinh=buoc > 0)
    ra["du_lieu"] = _du_lieu(d["nhan_chinh"])
    # màu phái sinh cho thẻ: nhấn đậm (chữ nhấn trên thẻ sáng), mặt thẻ sáng + mực, chữ trên băng nhấn
    the_nen = oklch_sang_srgb8(0.975, 0.008, d["nen"][0][2])
    the_chu = oklch_sang_srgb8(0.24, 0.015, d["nen"][0][2])
    (Ld, Cd, Hd), _ = chinh_cho_du_tuong_phan(kep_gam(0.62, d["nhan_chinh"][1], d["nhan_chinh"][2]), [the_nen])
    ra.update(the_nen=the_nen, the_chu=the_chu, nhan_dam=oklch_sang_srgb8(Ld, Cd, Hd))
    ra["chu_tren_nhan"] = max((ra["nen_0"], ra["chu"], (255, 255, 255), (20, 20, 24)),
                              key=lambda c: tuong_phan(c, ra["nhan_chinh"]))
    kiem["chu_tren_nhan"] = dict(tuong_phan_min=round(tuong_phan(ra["chu_tren_nhan"], ra["nhan_chinh"]), 2))
    kiem["nhan_dam_tren_the"] = dict(tuong_phan_min=round(tuong_phan(ra["nhan_dam"], the_nen), 2))
    kiem["the_chu_tren_the"] = dict(tuong_phan_min=round(tuong_phan(the_chu, the_nen), 2))
    ra["_kiem"] = kiem
    return ra


# ======================================================================  chủ đề đang dùng
_DANG_DUNG = [None]


def dang_dung():
    """Tên chủ đề đang dùng (None = bảng cũ)."""
    return _DANG_DUNG[0]


def dat(ten):
    if ten is not None and ten not in CHU_DE:
        raise ValueError("CHU_DE '{}' không có; chọn: {}".format(ten, ", ".join(CHU_DE)))
    _DANG_DUNG[0] = ten


def mau(khoa, mac_dinh=None):
    """Màu (r, g, b) 0..255 của chủ đề đang dùng; chưa đặt chủ đề -> mac_dinh."""
    if _DANG_DUNG[0] is None:
        if mac_dinh is None:
            raise RuntimeError("Chưa đặt CHU_DE trong video.py nên không có màu '{}'.".format(khoa))
        return mac_dinh
    return chu_de(_DANG_DUNG[0])[khoa]


def mau3d(khoa, sang=1.0):
    """Màu 0..1 (giá trị hiển thị, shader tự đổi sang tuyến tính) cho Mesh3D/Scene3; sang > 1 để phát sáng qua bloom."""
    return tuple(v / 255 * sang for v in mau(khoa))


def mau_du_lieu(i):
    return chu_de(_DANG_DUNG[0])["du_lieu"][i % 5]
