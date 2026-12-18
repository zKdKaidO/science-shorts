"""Video: NỔ KHÍ GAS LIÊN TIẾP — VÌ SAO MỘT BÌNH GAS LÀM SẬP NHÀ, MÁY BÁO GAS HOẠT ĐỘNG RA SAO?
Móc: 3 vụ nổ khí gas ở Hà Nội và TP.HCM (13/11, 24/11, 5/12/2026). Gas nặng hơn không khí, nổ trong
khoảng 2–10 %, tia lửa công tắc; thời tiết; thói quen; sang chiết trái phép; cảm biến SnO₂; lắp đặt, giá.
Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + căn bếp 3D; phụ đề tiếng Việt. Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from .scenes.scene_08 import khung8
from .scenes.scene_09 import khung9
from pathlib import Path

from .scenes import helpers_a as canh_a
from .scenes import helpers_b as canh_b

TEN = "Gas Explosions: Why a Kitchen Can Bring Down a House"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Ba vụ nổ trong ba tuần", khung1, 16.5, True, False),
    (2, "Vũng nước vô hình", khung2, 16.8, XF, False),
    (3, "Từ 2 đến 10 phần trăm", khung3, 16.5, XF, False),
    (4, "Vì sao sập cả căn nhà", khung4, 13.4, False, False),
    (5, "Thời tiết cũng góp tay", khung5, 16.5, XF, False),
    (6, "Thói quen nhỏ, hậu quả lớn", khung6, 11.9, XF, False),
    (7, "Tiết kiệm từ phía người bán", khung7, 18.8, XF, False),
    (8, "Bên trong máy báo gas", khung8, 19.6, XF, False),
    (9, "Lắp ở đâu, giá bao nhiêu", khung9, 20.5, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "drone", 14.0), (1.4, "impact"), (1.4, "sub_drop"), (4.6, "whoosh"), (7.4, "whoosh"),
        (_t(A.PD1, 1), "blip"), (_t(A.PD1, 1) + 0.55, "blip"), (_t(A.PD1, 1) + 1.1, "blip"),
        (_t(A.PD1, 5), "thud"), (_t(A.PD1, 7), "question")],
    2: [(0.3, "swish"), (_t(A.PD2, 2), "whoosh"), (_t(A.PD2, 3), "pop"), (_t(A.PD2, 4), "swoop"),
        (_t(A.PD2, 7), "bubble")],
    3: [(_t(A.PD3, 1), "count_up"), (_t(A.PD3, 2), "riser"), (_t(A.PD3, 6) + 0.6, "click"),
        (_t(A.PD3, 6) + 0.6, "zap")],
    4: [(0.25, "impact"), (0.3, "sub_drop"), (0.6, "crackle"), (_t(A.PD4, 4), "punch"), (_t(A.PD4, 5), "thud"),
        (_t(A.PD4, 5), "impact")],
    5: [(0.3, "drone", 6.0), (_t(B.PD5, 4), "whoosh"), (_t(B.PD5, 5), "count_up"), (_t(B.PD5, 6), "tick"),
        (_t(B.PD5, 7), "whoosh")],
    6: [(_t(B.PD6, i), "error_buzz") for i in (1, 2, 4)] + [(_t(B.PD6, 5) + 0.3, "click"),
                                                           (_t(B.PD6, 5) + 0.35, "stamp")],
    7: [(_t(B.PD7, 1), "whoosh"), (_t(B.PD7, 3), "swish"), (_t(B.PD7, 5), "count_up"), (_t(B.PD7, 6), "stamp"),
        (_t(B.PD7, 7), "error_buzz")],
    8: [(0.3, "whoosh"), (_t(B.PD8, 2), "electric_hum", 3.0), (_t(B.PD8, 3), "swoop"), (_t(B.PD8, 7), "sparkle"),
        (_t(B.PD8, 10), "downlifter"), (_t(B.PD8, 11), "monitor_beep"), (_t(B.PD8, 11) + 0.5, "monitor_beep")],
    9: [(_t(B.PD9, 1), "ding"), (_t(B.PD9, 2), "ding"), (_t(B.PD9, 3), "pop"), (_t(B.PD9, 5), "monitor_beep"),
        (_t(B.PD9, 5) + 0.6, "click"), (_t(B.PD9, 8), "click"), (_t(B.PD9, 10), "success")],
}

# phụ đề khớp lời đọc thật (tools/moc_phu_de.py → voice/moc_chu.json); chưa có voice thì để trống
_ROOT = Path(__file__).resolve().parent
try:
    from tools.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7,
                                         8: B.PD8, 9: B.PD9})
except FileNotFoundError:
    CUES = {}
