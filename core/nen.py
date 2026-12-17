"""NỀN CÓ CHIỀU SÂU cho video mới (thay mảng tối phẳng). Vẽ trên GPU trong post.frag (pass 0).

    from core.nen import nen
    def khung1(img, add, u, D):
        nen(img, None, "luoi", u)          # None = chủ đề của video (CHU_DE); hoặc tên chủ đề cụ thể

Kiểu: "gradient" (radial 2 tâm trôi chậm), "luoi" (giấy kẻ / bản vẽ kỹ thuật), "hat" (đốm bokeh rất mờ),
"giay" (vân giấy, cho chủ đề sáng). Mọi kiểu có vignette.
Video có CHU_DE + NEN = "<kiểu>" trong video.py thì mọi khung tự có nền này (khung gọi nen() để đổi riêng).
Ràng buộc: tương phản độ chói trong nền <= 1,15:1 (WCAG) để không rối nội dung; cường độ biến thiên `k`
được tính sẵn cho từng chủ đề sao cho trường hợp xấu nhất (sáng nhất / tối nhất kể cả vignette) <= NGUONG.
"""
from functools import lru_cache

from . import bang_mau

KIEU = {"gradient": 1, "luoi": 2, "hat": 3, "giay": 4}
NGUONG = 1.12          # chừa khoảng cho hạt phim + dither so với giới hạn 1,15


def _lin(c):
    return tuple(bang_mau.tuyen_tinh_tu_srgb(v / 255) for v in c)


def _Y(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


@lru_cache(maxsize=None)
def thong_so(chu_de):
    """-> (n0, n1, n2 tuyến tính, k, vignette, tương phản xấu nhất ước tính)."""
    d = bang_mau.chu_de(chu_de)
    n0, n1, n2 = (_lin(d[k]) for k in ("nen_0", "nen_1", "nen_2"))
    vig = 0.07 if d["sang"] else 0.35

    def xau_nhat(k):
        mau = [n0] + [tuple(a + k * (b - a) for a, b in zip(n0, n)) for n in (n1, n2)]
        ys = [_Y(m) for m in mau]
        return (max(ys) + 0.05) / (min(ys) * (1 - vig) + 0.05)

    lo, hi = 0.0, 1.0
    if xau_nhat(1.0) <= NGUONG:
        lo = 1.0
    else:
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if xau_nhat(mid) <= NGUONG else (lo, mid)
    return n0, n1, n2, lo, vig, xau_nhat(lo)


def nen(img, chu_de=None, kieu="gradient", u=0.0):
    """Gắn nền chủ đề cho lớp `img` của khung (GPU vẽ). chu_de None = chủ đề đang dùng."""
    ten = chu_de or bang_mau.dang_dung()
    if ten is None:
        raise RuntimeError("nen(): video chưa đặt CHU_DE và không truyền chu_de.")
    if kieu not in KIEU:
        raise ValueError("kiểu nền '{}' không có; chọn: {}".format(kieu, ", ".join(KIEU)))
    n0, n1, n2, k, vig, _ = thong_so(ten)
    img.nen = (KIEU[kieu], n0, n1, n2, float(u), k, vig)
