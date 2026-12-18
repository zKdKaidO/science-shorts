"""Video: VÌ SAO XE TẢI, XE KHÁCH "MẤT PHANH" KHI ĐỔ ĐÈO?
Móc: xe khách nghi mất phanh ở Lào Cai (1/11/2026), xe tải nghi mất phanh trên đèo Đá Trắng, Phú Thọ (1/2/2026).
Năng lượng đổ đèo thành nhiệt ở phanh, phanh mỏi vì nóng, số thấp + phanh dứt khoát, thói quen nguy hiểm,
đường cứu nạn, người đi đường nên làm gì. Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + 3D. Kịch bản: script.txt."""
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

TEN = "Why Trucks Lose Their Brakes Going Downhill"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Lao xuống đèo", khung1, 16.8, True, False),
    (2, "Núi năng lượng phải đổ vào đâu", khung2, 17.4, XF, False),
    (3, "Phanh mỏi vì nóng", khung3, 16.5, XF, False),
    (4, "Để động cơ phanh giúp", khung4, 17.4, XF, False),
    (5, "Những cách tiết kiệm nguy hiểm", khung5, 14.8, XF, False),
    (6, "Đường cứu nạn", khung6, 17.4, XF, False),
    (7, "Người đi đường nên làm gì", khung7, 16.8, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "drone", 16.0), (_t(A.PD1, 2), "whoosh"), (_t(A.PD1, 3), "impact"), (_t(A.PD1, 4), "whoosh"),
        (_t(A.PD1, 7) + 0.3, "impact"), (_t(A.PD1, 8), "whoosh"), (_t(A.PD1, 9), "question")],
    2: [(0.2, "whoosh"), (_t(A.PD2, 1), "pop"), (_t(A.PD2, 3), "count_up"), (_t(A.PD2, 3) + 0.5, "bubble"),
        (_t(A.PD2, 4), "riser"), (_t(A.PD2, 7), "swoop"), (_t(A.PD2, 9), "crackle")],
    3: [(0.2, "crackle"), (_t(A.PD3, 1), "card_flip"), (_t(A.PD3, 5), "drone", 3.0), (_t(A.PD3, 7), "error_buzz"),
        (_t(A.PD3, 8), "suck")],
    4: [(0.3, "click"), (_t(A.PD4, 2), "downlifter"), (_t(A.PD4, 4), "swoop"), (_t(A.PD4, 7), "error_buzz"),
        (_t(A.PD4, 8), "whoosh")],
    5: [(_t(B.PD5, 2), "error_buzz"), (_t(B.PD5, 3), "count_up"), (_t(B.PD5, 4), "error_buzz"),
        (_t(B.PD5, 6), "downlifter"), (_t(B.PD5, 7), "error_buzz"), (_t(B.PD5, 9), "suck")],
    6: [(0.2, "whoosh"), (_t(B.PD6, 3), "whoosh"), (_t(B.PD6, 5), "whoosh"), (_t(B.PD6, 6), "swoop"),
        (_t(B.PD6, 6) + 1.0, "crackle"), (_t(B.PD6, 10), "thud"), (_t(B.PD6, 10) + 0.4, "success")],
    7: [(_t(B.PD7, 1), "swish"), (_t(B.PD7, 4), "error_buzz"), (_t(B.PD7, 5), "monitor_beep"),
        (_t(B.PD7, 5) + 0.3, "monitor_beep"), (_t(B.PD7, 5) + 0.6, "monitor_beep"), (_t(B.PD7, 8), "click"),
        (_t(B.PD7, 9), "success")],
}

_ROOT = Path(__file__).resolve().parent
try:
    from tools.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7})
except FileNotFoundError:
    CUES = {}
