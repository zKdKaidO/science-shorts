"""Video: THỨ ĂN ĐƯỢC MÀ GIẾT CẢ DÒNG KÊNH — nước thải giặt jean và rửa nhựa.
Móc: TP.HCM cắt điện 5 cơ sở ô nhiễm ở xã Tân Vĩnh Lộc (14/12/2026). Tinh bột hồ vải → vi khuẩn giành ô-xi →
cá chết ngạt; khí trứng thối + sắt → kênh đen; màu chàm chắn nắng; chất "đã no" và nhựa trơ → vi nhựa;
vi khuẩn đúng chỗ (bể sục khí) là thuốc chữa. Toàn cảnh 3D + doodle (chưa có ảnh thật). Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from pathlib import Path

from .scenes import helpers_a as canh_a
from .scenes import helpers_b as canh_b

TEN = "Edible, Yet It Kills a Whole Canal: Denim and Plastic Wastewater"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Thứ ăn được", khung1, 15.4, True, False),
    (2, "Nồi cháo khổng lồ", khung2, 15.1, XF, False),
    (3, "Cá ngạt thở", khung3, 15.9, XF, False),
    (4, "Nước đen không hẳn vì thuốc nhuộm", khung4, 18.5, XF, False),
    (5, "Màu nhuộm che mất nắng", khung5, 15.9, XF, False),
    (6, "Chất đã no thì hiền?", khung6, 19.9, XF, False),
    (7, "Trơ nên không chịu biến mất", khung7, 17.4, XF, False),
    (8, "Thủ phạm cũng là thuốc chữa", khung8, 19.4, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
_cut1 = _t(A.PD1, 1) + 0.9
SFX = {
    1: [(0.0, "drone", 6.0)] + [(_cut1 + 0.32 * i, "click") for i in range(5)] +
       [(_t(A.PD1, 4), "whoosh"), (_t(A.PD1, 4) + 0.3, "bubble"), (_t(A.PD1, 6), "downlifter"),
        (_t(A.PD1, 6) + 0.3, "bubble"), (_t(A.PD1, 8), "question")],
    2: [(_t(A.PD2, 0), "shimmer"), (_t(A.PD2, 2), "swish"), (_t(A.PD2, 3), "warp"), (_t(A.PD2, 5), "whoosh"),
        (_t(A.PD2, 6), "bubble"), (_t(A.PD2, 7), "swoop"), (_t(A.PD2, 8), "bubble")],
    3: [(0.3, "bubble")] + [(_t(A.PD3, 1) - 0.3 + 0.7 * (k + 1) - 0.1, "pop") for k in range(3)] +
       [(_t(A.PD3, 3), "whoosh"), (_t(A.PD3, 5), "blip"), (_t(A.PD3, 7), "whoosh"),
        (_t(A.PD3, 7), "beats", _t(A.PD3, 9) + 1.5, 80, 40)],
    4: [(0.3, "drone", 5.0), (_t(A.PD4, 3), "bubble"), (_t(A.PD4, 4), "whoosh"), (_t(A.PD4, 5), "downlifter"),
        (_t(A.PD4, 7), "swoop"), (_t(A.PD4, 9), "scribble"), (_t(A.PD4, 10), "error_buzz")],
    5: [(0.3, "bubble"), (_t(B.PD5, 1), "stamp"), (_t(B.PD5, 2), "shimmer"), (_t(B.PD5, 4), "swoop"),
        (_t(B.PD5, 6), "whoosh"), (_t(B.PD5, 8), "scribble"), (_t(B.PD5, 9) + 1.0, "thud")],
    6: [(0.2, "whoosh"), (_t(B.PD6, 1), "swish"), (_t(B.PD6, 3), "pop"), (_t(B.PD6, 5), "scribble"),
        (_t(B.PD6, 6), "whoosh"), (_t(B.PD6, 8), "zap"), (_t(B.PD6, 9), "stamp"), (_t(B.PD6, 10), "whoosh"),
        (_t(B.PD6, 11), "glass_ping"), (_t(B.PD6, 11) + 0.6, "glass_ping")],
    7: [(0.3, "bubble"), (_t(B.PD7, 2), "crackle"), (_t(B.PD7, 3), "pop"), (_t(B.PD7, 5), "whoosh"),
        (_t(B.PD7, 5) + 0.1, "ticks", _t(B.PD7, 5) + 1.3, 20), (_t(B.PD7, 7), "scribble"),
        (_t(B.PD7, 9), "count_up")],
    8: [(_t(B.PD8, 0), "shimmer"), (_t(B.PD8, 3), "bubble"), (_t(B.PD8, 4), "pop"), (_t(B.PD8, 6), "whoosh"),
        (_t(B.PD8, 8), "swoop"), (_t(B.PD8, 11), "success")],
}

_ROOT = Path(__file__).resolve().parent
try:
    from tools.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4,
                                         5: B.PD5, 6: B.PD6, 7: B.PD7, 8: B.PD8})
except FileNotFoundError:
    CUES = {}
