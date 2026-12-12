"""Video: ĐIỆN GIẬT KHI TẮM — ĐIỆN TỪ BÌNH NƯỚC NÓNG ĐI VÀO NGƯỜI THẾ NÀO, APTOMAT CHỐNG GIẬT CỨU BẠN RA SAO?
Móc: hai vợ chồng tử vong ở Hải Phòng (21/8/2026), nghi rò điện từ bình nước nóng có thanh đốt điện.
Thanh đốt thủng → điện rò ra nước → người ướt thành dây dẫn → ngưỡng dòng điện → dây tiếp địa → RCD → việc cần làm.
Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + 3D. Kịch bản: kich_ban.txt."""
from canh_a import khung1, khung2, khung3, khung4
from canh_b import khung5, khung6, khung7
import sys
from pathlib import Path

import canh_a
import canh_b

TEN = "Electric Shock in the Shower: Leaking Water Heaters and RCDs"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Nhà tắm thành bẫy điện", khung1, 16.4, True, False),
    (2, "Thanh đốt bị thủng", khung2, 15.9, XF, False),
    (3, "Nước và người ướt dẫn điện", khung3, 15.9, XF, False),
    (4, "Vài chục mA là đủ", khung4, 19.1, XF, False),
    (5, "Dây tiếp địa", khung5, 16.5, XF, False),
    (6, "Bên trong aptomat chống giật", khung6, 17.1, XF, False),
    (7, "Lắp gì, làm gì", khung7, 21.9, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "drone", 15.0), (_t(A.PD1, 2), "zap"), (_t(A.PD1, 2), "sub_drop"), (_t(A.PD1, 5), "whoosh"),
        (_t(A.PD1, 7), "whoosh"), (_t(A.PD1, 8), "question")],
    2: [(0.2, "bubble"), (_t(A.PD2, 1), "swoop"), (_t(A.PD2, 5), "crackle"), (_t(A.PD2, 6), "bubble"),
        (_t(A.PD2, 7), "electric_hum", 4.0), (_t(A.PD2, 8), "whoosh")],
    3: [(0.2, "bubble"), (_t(A.PD3, 1), "sparkle"), (_t(A.PD3, 3), "whoosh"), (_t(A.PD3, 4), "downlifter"),
        (_t(A.PD3, 7), "zap"), (_t(A.PD3, 7), "electric_hum", 3.0)],
    4: [(0.3, "beats", _t(A.PD4, 7), 72, 90), (0.3, "blip"), (_t(A.PD4, 2), "blip"), (_t(A.PD4, 5), "blip"),
        (_t(A.PD4, 7), "error_buzz"), (_t(A.PD4, 9), "pop")],
    5: [(0.3, "click"), (_t(B.PD5, 3), "electric_hum", 3.0), (_t(B.PD5, 7), "whoosh"), (_t(B.PD5, 9) + 0.3, "error_buzz"),
        (_t(B.PD5, 9) + 0.3, "zap")],
    6: [(0.2, "swish"), (_t(B.PD6, 2), "whoosh"), (_t(B.PD6, 3), "electric_hum", 3.0), (_t(B.PD6, 5), "glitch"),
        (_t(B.PD6, 7), "riser"), (_t(B.PD6, 8) + 0.2, "stamp"), (_t(B.PD6, 9), "success")],
    7: [(_t(B.PD7, 1), "pop"), (_t(B.PD7, 3) + 0.6, "click"), (_t(B.PD7, 3) + 0.9, "stamp"), (_t(B.PD7, 5) + 0.4, "click"),
        (_t(B.PD7, 7), "zap"), (_t(B.PD7, 9), "whoosh"), (_t(B.PD7, 12), "success")],
}

_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(_ROOT.parent))
try:
    from cong_cu.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7})
except FileNotFoundError:
    CUES = {}
