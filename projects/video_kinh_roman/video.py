"""Video: KÍNH ROMAN CHỤP 10 TRIỆU NGÔI SAO — SAO NHẤP NHÁY ĐO VŨ TRỤ THẾ NÀO?
Móc: ảnh đầu tiên của kính Nancy Grace Roman (NASA, 7/12/2026) về Đám Mây Magellan Lớn.
Nhấp nháy giả và thật; bình phương nghịch đảo; quy luật Leavitt 1912; mốc của thang khoảng cách vũ trụ.
Xen cảnh thật NASA (assets/CREDIT.txt) với cảnh 3D; phụ đề tiếng Việt. Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7
from pathlib import Path

from .scenes import helpers_a as canh_a
from .scenes import helpers_b as canh_b

TEN = "Roman: Blinking Stars Measure the Universe"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.4

KHUNG = [
    (1, "Mười triệu đốm sáng", khung1, 15.6, True, False),
    (2, "Thiên hà hàng xóm", khung2, 13.9, XF, False),
    (3, "Nhấp nháy giả, nhấp nháy thật", khung3, 15.1, XF, False),
    (4, "Mờ vì yếu hay mờ vì xa", khung4, 16.5, XF, False),
    (5, "Quy luật của bà Leavitt", khung5, 17.9, XF, False),
    (6, "Cái mốc của vũ trụ", khung6, 17.6, XF, False),
    (7, "Con mắt rộng", khung7, 16.5, XF, True),
]

A = {i: [c[1] for c in ds] for i, ds in {1: canh_a.PD1, 2: canh_a.PD2, 3: canh_a.PD3, 4: canh_a.PD4,
                                         5: canh_b.PD5, 6: canh_b.PD6, 7: canh_b.PD7}.items()}
SFX = {
    1: [(0.0, "drone", 12.0), (0.4, "riser"), (A[1][3], "count_up"), (A[1][3] + 2.0, "ding"), (A[1][5], "whoosh"),
        (A[1][5] + 0.7, "sonar"), (A[1][6], "question")],
    2: [(A[2][1], "whoosh"), (A[2][1] + 1.2, "pop"), (A[2][2], "shimmer"), (A[2][3], "swoop"), (12.9, "ding")],
    3: [(0.3, "sparkle"), (2.0, "sparkle"), (A[3][2], "whoosh"), (A[3][2] + 0.4, "shimmer"), (A[3][3], "swish"),
        (A[3][4], "whoosh"), (A[3][5] + 0.8, "downlifter"), (A[3][6] + 0.9, "pop")],
    4: [(A[4][1], "whoosh"), (A[4][1] + 0.7, "pop"), (A[4][2] + 0.2, "pop"), (A[4][3], "click"),
        (A[4][3] + 0.1, "electric_hum", 5.0), (A[4][3] + 0.8, "pop"), (A[4][4] + 0.3, "tick"), (A[4][4] + 0.5, "tick"),
        (A[4][4] + 0.7, "tick"), (A[4][4] + 0.9, "tick"), (A[4][6] + 0.3, "shimmer")],
    5: [(0.1, "paper"), (A[5][2], "whoosh"), (A[5][3], "beats", A[5][5], 42, 42), (A[5][5], "swish"),
        (A[5][7], "whoosh"), (A[5][7] + 0.3, "ticks", A[5][7] + 1.5, 16), (A[5][7] + 2.3, "ding")],
    6: [(0.2, "shimmer"), (A[6][2], "reveal"), (A[6][3], "whoosh"), (A[6][4] + 0.5, "ding"), (A[6][5] + 0.3, "pop"),
        (A[6][5] + 1.05, "pop"), (A[6][5] + 1.8, "pop"), (A[6][5] + 2.5, "pop"), (A[6][6], "whoosh")],
    7: [(0.2, "whoosh"), (A[7][3], "swish"), (A[7][3] + 0.4, "reveal"), (A[7][4] + 0.2, "pop"), (A[7][5], "sonar"),
        (A[7][6], "whoosh_rev"), (A[7][6] + 1.0, "shimmer"), (15.2, "gong")],
}
# phụ đề khớp lời đọc thật: mốc từng chữ do tools/moc_phu_de.py ghi vào voice/moc_chu.json
_ROOT = Path(__file__).resolve().parent
from tools.moc_phu_de import cues_tu_moc  # noqa: E402

CUES = cues_tu_moc(_ROOT / "voice", {1: canh_a.PD1, 2: canh_a.PD2, 3: canh_a.PD3, 4: canh_a.PD4,
                                     5: canh_b.PD5, 6: canh_b.PD6, 7: canh_b.PD7})
