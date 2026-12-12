"""Video: NGỘ ĐỘC THỰC PHẨM TĂNG 182% — VI KHUẨN SINH SÔI NHANH CỠ NÀO, VÌ SAO ĐUN LẠI VẪN NGỘ ĐỘC?
Móc: Cục ATTP (họp báo 9/12/2026): 10 tháng 2026 có 3.956 người ngộ độc thực phẩm, tăng 182%, 14 người tử vong.
Phân đôi 20 phút → vùng nhiệt 5–60 °C → độc tố bền nhiệt → bữa ăn đông người → lây chéo → 5 chìa khoá WHO.
Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + 3D. Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4
from canh_b import khung5, khung6, khung7
import sys
from pathlib import Path

import canh_a
import canh_b

TEN = "Food Poisoning: How Fast Bacteria Grow and Why Reheating Is Not Enough"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Tăng 182%", khung1, 17.9, True, False),
    (2, "Cứ 20 phút gấp đôi", khung2, 16.2, XF, False),
    (3, "Vùng nhiệt nguy hiểm", khung3, 17.1, XF, False),
    (4, "Vì sao đun lại vẫn ngộ độc", khung4, 17.1, XF, False),
    (5, "Bữa ăn đông người", khung5, 15.9, XF, False),
    (6, "Lây chéo từ thớt và dao", khung6, 14.2, XF, False),
    (7, "Năm chìa khoá", khung7, 20.2, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "drone", 16.0), (_t(A.PD1, 1), "count_up"), (_t(A.PD1, 3), "sub_drop"), (_t(A.PD1, 5), "whoosh"),
        (_t(A.PD1, 7), "whoosh"), (_t(A.PD1, 8), "question")],
    2: [(0.2, "swoop"), (_t(A.PD2, 2), "ticks", _t(A.PD2, 7), 2.0), (_t(A.PD2, 3), "pop"), (_t(A.PD2, 4), "pop"),
        (_t(A.PD2, 5), "pop"), (_t(A.PD2, 7), "count_up"), (_t(A.PD2, 7) + 1.7, "whoosh")],
    3: [(0.3, "swish"), (_t(A.PD3, 1), "riser"), (_t(A.PD3, 4), "ticks", _t(A.PD3, 6), 2.0), (_t(A.PD3, 6), "whoosh_rev"),
        (_t(A.PD3, 7), "ding")],
    4: [(0.2, "bubble"), (_t(A.PD4, 3), "pop"), (_t(A.PD4, 5), "sparkle"), (_t(A.PD4, 6), "bubble"),
        (_t(A.PD4, 7), "error_buzz")],
    5: [(0.3, "swish"), (_t(B.PD5, 3), "ticks", _t(B.PD5, 5), 4.0), (_t(B.PD5, 5), "whoosh"), (_t(B.PD5, 6), "count_up"),
        (_t(B.PD5, 6) + 0.4, "sub_drop")],
    6: [(0.4, "stamp"), (_t(B.PD6, 3), "thud"), (_t(B.PD6, 3) + 0.45, "thud"), (_t(B.PD6, 4) + 0.3, "thud"),
        (_t(B.PD6, 5), "pop"), (_t(B.PD6, 5) + 1.0, "error_buzz"), (_t(B.PD6, 8) + 1.3, "ding")],
    7: [(_t(B.PD7, i), "ding") for i in range(2, 7)] + [(_t(B.PD7, 7), "bubble"), (_t(B.PD7, 8), "whoosh"),
                                                       (_t(B.PD7, 10), "success")],
}

_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(_ROOT.parent))
try:
    from cong_cu.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7})
except FileNotFoundError:
    CUES = {}
