"""Video: CHÁY NHÀ KHI SẠC XE ĐIỆN QUA ĐÊM — BÊN TRONG CỤC PIN XẢY RA CHUYỆN GÌ?
Móc: các vụ cháy nghi liên quan sạc xe điện (TP.HCM 9/10/2026, Hải Phòng cuối 10/2026). Cấu tạo viên pin
lithium-ion, chập trong khi màng ngăn thủng, thoát nhiệt lan từng viên, khói lên cầu thang nhà ống,
thói quen nguy hiểm, ổ cắm hẹn giờ + đầu báo khói. Cảnh thật Wikimedia Commons (assets/CREDIT.txt) + 3D.
Kịch bản: script.txt."""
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

TEN = "E-Bike Battery Fires: What Happens Inside the Cell"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.35

KHUNG = [
    (1, "Cháy lúc nửa đêm", khung1, 18.8, True, False),
    (2, "Bên trong một viên pin", khung2, 16.8, XF, False),
    (3, "Khi màng ngăn bị thủng", khung3, 16.5, XF, False),
    (4, "Thoát nhiệt dây chuyền", khung4, 17.9, XF, False),
    (5, "Vì sao chết người", khung5, 16.2, XF, False),
    (6, "Những thói quen nguy hiểm", khung6, 13.9, XF, False),
    (7, "Sạc sao cho an toàn", khung7, 21.4, XF, True),
]


def _t(ds, i):
    return ds[i][1]


A, B = canh_a, canh_b
SFX = {
    1: [(0.0, "crackle"), (0.0, "drone", 17.0), (_t(A.PD1, 2) + 0.4, "impact"), (_t(A.PD1, 3), "whoosh"),
        (_t(A.PD1, 5), "whoosh"), (_t(A.PD1, 6), "sub_drop"), (_t(A.PD1, 9), "whoosh"), (_t(A.PD1, 10), "question")],
    2: [(0.2, "whoosh"), (_t(A.PD2, 2), "swoop"), (_t(A.PD2, 3), "whoosh"), (_t(A.PD2, 4), "click"),
        (_t(A.PD2, 6), "bubble"), (_t(A.PD2, 7), "electric_hum", 4.0), (_t(A.PD2, 7), "count_up")],
    3: [(0.4, "glitch"), (_t(A.PD3, 1), "zap"), (_t(A.PD3, 3) + 0.6, "thud"), (_t(A.PD3, 4), "bubble"),
        (_t(A.PD3, 5), "zap"), (_t(A.PD3, 7), "error_buzz"), (_t(A.PD3, 8), "riser")],
    4: [(0.2, "riser"), (_t(A.PD4, 2), "drone", 5.0), (_t(A.PD4, 6), "crackle"), (_t(A.PD4, 7), "whoosh"),
        (_t(A.PD4, 7), "impact"), (_t(A.PD4, 8), "thud"), (_t(A.PD4, 9), "thud"), (_t(A.PD4, 10), "thud")],
    5: [(0.0, "crackle"), (0.4, "bubble"), (_t(B.PD5, 1) + 0.25, "impact"), (_t(B.PD5, 2), "swoop"),
        (_t(B.PD5, 5), "drone", 6.0), (_t(B.PD5, 5) + 0.6, "crackle"), (_t(B.PD5, 7), "error_buzz")],
    6: [(_t(B.PD6, 1), "error_buzz"), (_t(B.PD6, 2) + 0.3, "error_buzz"), (_t(B.PD6, 4) + 0.3, "error_buzz"),
        (_t(B.PD6, 6), "error_buzz"), (_t(B.PD6, 7) + 0.3, "error_buzz")],
    7: [(0.3, "ticks", _t(B.PD7, 2), 3), (_t(B.PD7, 2), "click"), (_t(B.PD7, 1), "pop"), (_t(B.PD7, 4), "pop"),
        (_t(B.PD7, 6), "monitor_beep"), (_t(B.PD7, 6) + 0.5, "monitor_beep"), (_t(B.PD7, 6) + 1.0, "monitor_beep"),
        (_t(B.PD7, 10), "whoosh"), (_t(B.PD7, 12), "success")],
}

_ROOT = Path(__file__).resolve().parent
try:
    from tools.moc_phu_de import cues_tu_moc  # noqa: E402
    CUES = cues_tu_moc(_ROOT / "voice", {1: A.PD1, 2: A.PD2, 3: A.PD3, 4: A.PD4, 5: B.PD5, 6: B.PD6, 7: B.PD7})
except FileNotFoundError:
    CUES = {}
