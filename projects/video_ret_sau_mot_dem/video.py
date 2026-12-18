"""Video: NÓNG 34 °C GIỮA ĐÔNG, RỒI RÉT SAU MỘT ĐÊM.
Móc: đợt nóng kỷ lục tháng 12/2026 ở miền Bắc (chỉ nêu sự kiện). Giằng co khối khí, khí chìm xuống bị nén nóng lên
(~9,8 °C/km), trời quang đêm vẫn ấm, frông lạnh (khí lạnh luồn dưới như cái nêm), đổi cả khối khí, El Niño chỉ góp phần.
7 khung, nhịp đọc 3,5 tiếng/giây. Kịch bản: script.txt."""
from .scenes.scene_01 import khung1
from .scenes.scene_02 import khung2
from .scenes.scene_03 import khung3
from .scenes.scene_04 import khung4
from .scenes.scene_05 import khung5
from .scenes.scene_06 import khung6
from .scenes.scene_07 import khung7

TEN = "34 °C in December, Then Cold Overnight"
CORE_MIN = (1, 0, 1)
BANG_AM = "dien_anh"
TU_DONG_AM = True
MB_CHU = False
XF = 0.5

KHUNG = [
    (1, "Móc: 34 °C giữa tháng 12", khung1, 12.2, True, False),
    (2, "Giằng co hai khối khí", khung2, 15.1, XF, False),
    (3, "Khí chìm xuống thì nóng lên", khung3, 13.6, XF, False),
    (4, "Trời quang, đêm vẫn ấm", khung4, 12.5, XF, False),
    (5, "Khí lạnh luồn xuống như cái nêm", khung5, 13.6, XF, False),
    (6, "Đổi cả khối khí", khung6, 12.2, XF, False),
    (7, "El Niño góp phần, đừng cất áo ấm", khung7, 17.4, XF, True),
]

SFX = {
    1: [(0.6, "count_up"), (4.8, "pop"), (5.4, "pop", 1.1), (6.0, "pop", 1.2), (8.0, "whoosh_rev"),
        (10.8, "question")],
    2: [(0.0, "drone", 14.0), (0.4, "swoop"), (1.0, "swoop", 0.9), (3.6, "whoosh"), (10.0, "suck"),
        (11.6, "swish")],
    3: [(0.8, "downlifter"), (2.6, "tick"), (5.4, "tick"), (8.0, "tick"), (7.6, "ding"), (10.8, "shimmer")],
    4: [(1.2, "sparkle"), (5.0, "clock_tick"), (5.5, "clock_tick"), (6.0, "clock_tick"), (6.4, "whoosh"),
        (8.0, "count_up"), (10.9, "pop")],
    5: [(0.4, "whoosh"), (3.4, "pop"), (6.0, "riser", 1.6), (9.6, "crackle"), (12.0, "impact")],
    6: [(3.0, "swish"), (6.6, "whoosh"), (8.8, "countdown_beep"), (9.8, "thud")],
    7: [(0.4, "warp"), (3.0, "pop"), (6.4, "whoosh"), (10.4, "glass_ping"), (11.2, "sparkle"), (15.3, "reveal")],
}
CUES = {}
