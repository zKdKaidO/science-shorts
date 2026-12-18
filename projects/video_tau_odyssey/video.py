"""Video: TÀU ODYSSEY NGỪNG HOẠT ĐỘNG — VÌ SAO MỘT BÁNH XE NHỎ KẾT THÚC 25 NĂM?
Móc: NASA gửi lệnh kết thúc cho Mars Odyssey ngày 7/12/2026 (hơn 100.000 vòng, 25 năm).
Băng nước dưới đất, trạm chuyển tiếp; bánh đà và bảo toàn mômen động lượng; cần ≥ 3 bánh, còn 2;
động cơ đẩy hydrazine, không đo được mức nhiên liệu khi không trọng lượng; kết thúc.
Xen cảnh thật NASA (assets/CREDIT.txt) với cảnh 3D; phụ đề tiếng Việt. Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from pathlib import Path

from .scenes import helpers_a as canh_a
from .scenes import helpers_b as canh_b

TEN = "Mars Odyssey: Why One Small Wheel Ended 25 Years"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.4

KHUNG = [
    (1, "Lệnh cuối cùng", khung1, 16.5, True, False),
    (2, "25 năm làm gì", khung2, 18.5, XF, False),
    (3, "Xoay mình giữa hư không", khung3, 17.4, XF, False),
    (4, "Cần ba, còn hai", khung4, 17.6, XF, False),
    (5, "Bình nhiên liệu không có kim", khung5, 23.1, XF, False),
    (6, "Im lặng trên quỹ đạo", khung6, 15.9, XF, True),
]

SFX = {
    1: [(0.0, "drone", 12.0), (2.0, "sonar"), (4.5, "whoosh"), (6.7, "count_up"), (8.4, "ding"), (8.4, "swish"),
        (12.0, "whoosh_rev"), (13.6, "tape_stop"), (13.6, "thud"), (15.2, "question")],
    2: [(0.4, "sonar"), (5.0, "whoosh"), (5.6, "reveal"), (6.0, "sparkle"), (8.9, "swish"), (11.7, "swish"),
        (12.2, "blip"), (13.4, "blip"), (14.6, "sonar")],
    3: [(0.2, "whoosh"), (2.4, "swoop"), (5.2, "shimmer"), (8.0, "electric_hum", 6.0), (9.6, "riser"),
        (12.0, "whoosh"), (14.0, "ding")],
    4: [(0.8, "pop"), (2.6, "pop"), (4.4, "pop"), (7.0, "whoosh"), (8.2, "tick"), (8.5, "tick"), (8.8, "tick"),
        (9.1, "tick"), (11.0, "error_buzz"), (11.0, "tape_stop"), (13.3, "error_buzz"), (13.3, "thud"),
        (13.6, "monitor_beep"), (15.0, "monitor_beep")],
    5: [(1.2, "whoosh"), (2.4, "whoosh"), (3.6, "whoosh"), (4.8, "whoosh"), (6.6, "shimmer"), (7.6, "downlifter"),
        (9.6, "swish"), (10.4, "bubble"), (12.0, "bubble"), (15.4, "pop"), (18.8, "swish"), (19.6, "downlifter"),
        (21.2, "monitor_beep"), (22.0, "monitor_beep")],
    6: [(0.3, "sonar"), (3.6, "swish"), (6.6, "swish"), (7.4, "pop"), (8.2, "pop"), (9.6, "count_up"),
        (11.2, "ding"), (12.5, "shimmer"), (13.4, "gong")],
}
# phụ đề khớp lời đọc thật: mốc từng chữ do tools/moc_phu_de.py ghi vào voice/moc_chu.json
_ROOT = Path(__file__).resolve().parent
from tools.moc_phu_de import cues_tu_moc  # noqa: E402

CUES = cues_tu_moc(_ROOT / "voice", {1: canh_a.PD1, 2: canh_a.PD2, 3: canh_a.PD3,
                                     4: canh_b.PD4, 5: canh_b.PD5, 6: canh_b.PD6})
